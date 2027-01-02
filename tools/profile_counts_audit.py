"""Crash-resumable, owner-scoped oldest-first Windows Profile Counts audits.

No Instagram login, scraping, or relationship mutation occurs here. A cycle is
created only by an explicit user action, then journaled after every attempted
profile. Unmeasured profiles precede oldest successful measurements.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import re
import secrets
import tempfile
from pathlib import Path

try:
    from .robot_interlock import profile_counts_file_lease
except ImportError:
    from robot_interlock import profile_counts_file_lease

COLUMNS = ("username", "followers", "following", "checked_at", "source", "status", "approximate")
USERNAME = re.compile(r"[A-Za-z0-9._]{1,30}")
INTEGER_COUNT = re.compile(r"[0-9]+")


def _valid_reading(row: dict) -> bool:
    """Only fully evidenced success rows can enter dated history or count as measured.

    Historical CSVs can have malformed 'ok' records. Never fabricate a zero,
    reinterpret a compact count or overwrite older valid readings with them.
    """
    if not isinstance(row, dict) or row.get("status") != "ok":
        return False
    name = str(row.get("username") or "")
    if not USERNAME.fullmatch(name):
        return False
    for key in ("followers", "following"):
        value = str(row.get(key) if row.get(key) is not None else "")
        if not INTEGER_COUNT.fullmatch(value):
            return False
    try:
        checked = dt.datetime.fromisoformat(str(row.get("checked_at") or "").replace("Z", "+00:00"))
        if checked.tzinfo is None or checked.utcoffset() is None:
            return False
        return checked.astimezone(dt.timezone.utc) <= dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=60)
    except (TypeError, ValueError, OverflowError):
        return False


def audit_cycle_path(results_path: Path) -> Path:
    return results_path.with_suffix(".reaudit.json")


def dated_history_path(results_path: Path) -> Path:
    return results_path.with_suffix(".dated.csv")


def _stamp(row: dict) -> dt.datetime:
    try:
        date = dt.datetime.fromisoformat(str(row.get("checked_at", "")).replace("Z", "+00:00"))
        return date.astimezone(dt.timezone.utc) if date.tzinfo else date.replace(tzinfo=dt.timezone.utc)
    except (ValueError, TypeError, AttributeError, OverflowError):
        return dt.datetime.min.replace(tzinfo=dt.timezone.utc)


def count_target_priority(row: dict | None) -> int:
    """Unresolved work: initial/invalid evidence, transient error, unavailable."""
    status = (row or {}).get("status")
    return 2 if status == "unavailable" else 1 if status == "error" else 0


def ordered_audit_targets(usernames: list[str], saved: dict) -> list[str]:
    """Whole imported queue, prioritizing never-successful; oldest successful last."""
    unique = list(dict.fromkeys(usernames))
    original = {u: i for i, u in enumerate(unique)}
    return sorted(unique, key=lambda u: (
        count_target_priority(saved.get(u)) if not _valid_reading(saved.get(u, {})) else 3,
        _stamp(saved.get(u, {})), original[u]
    ))


def _atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Never truncate or unlink another writer's staging file.
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                         dir=path.parent, prefix=path.name + ".",
                                         suffix=".new", delete=False) as file:
            temp = Path(file.name)
            json.dump(value, file, ensure_ascii=False, separators=(",", ":"))
            file.flush()
            os.fsync(file.fileno())
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def _done_path(path: Path, cycle: dict) -> Path:
    """Stable cycle-specific append-only completion log, never a per-visit rewrite."""
    identity = cycle.get("cycle_id")
    if not isinstance(identity, str) or not re.fullmatch(r"[0-9a-f]{24}", identity):
        raise ValueError("Corrupted audit cycle identifier; no history was overwritten.")
    return path.with_name(path.name + "." + identity + ".done")


def _stat_token(stat):
    return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)


def _file_token(path):
    try:
        return _stat_token(path.stat())
    except FileNotFoundError:
        return None


_WINDOWS = os.name == "nt"


def _assert_open_file(path, file, expected):
    # Windows fstat may report zero device/inode and different timestamps.
    # Keep full path-to-path fingerprints, not mixed descriptor/path tokens.
    stat = os.fstat(file.fileno())
    if (expected is None or _file_token(path) != expected or
            (stat.st_size != expected[2] if _WINDOWS else _stat_token(stat) != expected)):
        raise ValueError("Saved re-audit evidence changed during read or admission.")


def assert_cycle_current(path: Path, cycle: dict) -> None:
    """Detect stale manifests/receipts without rereading an unbounded journal per visit."""
    if (cycle.get("_manifest_path") != path.resolve() or
            cycle.get("_manifest_token") is None or
            cycle.get("_manifest_token") != _file_token(path) or
            cycle.get("_done_token") != _file_token(_done_path(path, cycle))):
        raise ValueError("Saved re-audit cycle changed on disk. Reload the exact workspace before continuing; history preserved.")


def _runtime(path: Path, cycle: dict, done: list[str], manifest_token, done_token) -> dict:
    cycle["done"] = done
    cycle["_done_lookup"] = set(done)
    cycle["_target_lookup"] = set(cycle["targets"])
    cycle["_manifest_path"] = path.resolve()
    cycle["_manifest_token"] = manifest_token
    cycle["_done_token"] = done_token
    assert_cycle_current(path, cycle)
    return cycle


def new_cycle(path: Path, usernames: list[str], saved: dict) -> dict:
    # Old completion logs are kept unchanged for recovery. The new cycle's
    # random ID ensures it never reuses a prior append-only log.
    if not isinstance(usernames, list) or not usernames or any(
            not isinstance(u, str) or not USERNAME.fullmatch(u) for u in usernames):
        raise ValueError("Invalid audit targets; existing cycle preserved.")
    targets = ordered_audit_targets(usernames, saved)
    if len(targets) != len({u.casefold() for u in targets}):
        raise ValueError("Invalid or duplicate audit targets; existing cycle preserved.")
    manifest = {
        "schema": "igc-profile-reaudit-v1",
        "workspace_file": path.name,
        "mode": "oldest_first",
        "cycle_id": secrets.token_hex(12),
        "targets": targets,
        "started_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    }
    _atomic_json(path, manifest)
    loaded = resume_cycle(path, usernames)
    if loaded["cycle_id"] != manifest["cycle_id"]:
        raise ValueError("Saved re-audit cycle changed during creation.")
    return loaded


def _unique_cycle_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate keys in saved re-audit cycle.")
        result[key] = value
    return result


def resume_cycle(path: Path, usernames: list[str]) -> dict:
    if not path.is_file():
        raise ValueError("The saved re-audit cycle was not found. Start a new cycle explicitly.")
    try:
        manifest_token = _file_token(path)
        with path.open("r", encoding="utf-8") as file:
            _assert_open_file(path, file, manifest_token)
            descriptor_before = _stat_token(os.fstat(file.fileno()))
            cycle = json.load(file, object_pairs_hook=_unique_cycle_object)
            if _stat_token(os.fstat(file.fileno())) != descriptor_before:
                raise ValueError("Saved re-audit manifest changed during read.")
            _assert_open_file(path, file, manifest_token)
    except (ValueError, RecursionError) as exc:
        raise ValueError("The saved re-audit cycle is invalid; no history was overwritten.") from exc
    if not isinstance(cycle, dict):
        raise ValueError("The saved re-audit cycle is invalid; no history was overwritten.")
    if "workspace_file" in cycle and cycle["workspace_file"] != path.name:
        raise ValueError("Saved re-audit cycle belongs to a different workspace; original evidence preserved.")
    allowed = set(usernames)
    targets = cycle.get("targets")
    if (cycle.get("schema") != "igc-profile-reaudit-v1" or cycle.get("mode") != "oldest_first"
        or not isinstance(targets, list) or not targets
        or any(not isinstance(u, str) or not USERNAME.fullmatch(u) or u not in allowed for u in targets)
        or len(targets) != len({u.casefold() for u in targets})):
        raise ValueError("The saved re-audit queue differs from this Instagram workspace; start a new cycle.")
    done_file = _done_path(path, cycle)
    done_token = _file_token(done_file)
    if done_token is not None:
        with done_file.open("r", encoding="utf-8", newline="") as saved:
            _assert_open_file(done_file, saved, done_token)
            descriptor_before = _stat_token(os.fstat(saved.fileno()))
            content = saved.read()
            if _stat_token(os.fstat(saved.fileno())) != descriptor_before:
                raise ValueError("Saved re-audit progress changed during read.")
            _assert_open_file(done_file, saved, done_token)
        if content and not content.endswith("\n"):
            raise ValueError("The saved re-audit progress log is incomplete. No counts were deleted.")
        done = content.splitlines()
    else:
        done = []
    target_set = set(targets)
    if len(done) != len(set(done)) or any(u not in target_set for u in done):
        raise ValueError("The saved re-audit progress log is invalid. No counts were deleted.")
    return _runtime(path, cycle, done, manifest_token, done_token)


def mark_attempt(path: Path, cycle: dict, username: str) -> dict:
    assert_cycle_current(path, cycle)
    if username not in cycle["_target_lookup"]:
        raise ValueError("Cannot record an unselected audit profile.")
    if username in cycle["_done_lookup"]:
        return cycle
    done_file = _done_path(path, cycle)
    done_file.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive create for the first receipt; never recreate a missing old
    # journal or append to a file replaced since the admission read.
    flags = os.O_WRONLY | os.O_APPEND | getattr(os, "O_BINARY", 0)
    if cycle["_done_token"] is None:
        flags |= os.O_CREAT | os.O_EXCL
    fd = os.open(done_file, flags, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8", newline="\n") as output:
        admitted = cycle["_done_token"]
        if admitted is None:
            admitted = _file_token(done_file)
            if admitted is None or admitted[2] != 0:
                raise ValueError("New re-audit receipt changed before append.")
        _assert_open_file(done_file, output, admitted)
        if _file_token(path) != cycle["_manifest_token"]:
            raise ValueError("Saved re-audit manifest changed before append.")
        output.write(username + "\n")
        output.flush()
        os.fsync(output.fileno())
        written = os.fstat(output.fileno())
        expected_size = admitted[2] + len(username.encode("utf-8")) + 1
        if written.st_size != expected_size:
            raise ValueError("Saved re-audit receipt size changed during append.")
    # Windows may finalize last-write timestamps on close.
    token = _file_token(done_file)
    if (token is None or token[:2] != admitted[:2] or token[2] != expected_size or
            (not _WINDOWS and token != _stat_token(written)) or
            _file_token(path) != cycle["_manifest_token"]):
        raise ValueError("Saved re-audit evidence changed during append; reload before continuing.")
    cycle["_done_token"] = token
    cycle["done"].append(username)
    cycle["_done_lookup"].add(username)
    return cycle


def _check_archive_tail(path: Path) -> None:
    if not path.exists():
        return
    with path.open("rb") as source:
        if source.seek(0, os.SEEK_END) == 0:
            raise ValueError("Dated history CSV is empty; original bytes preserved.")
        source.seek(-1, os.SEEK_END)
        if source.read(1) != b"\n":
            raise ValueError("Dated history CSV has an incomplete final record; original bytes preserved.")


def _dated_reader(source):
    reader = csv.DictReader(source, strict=True)
    if tuple(reader.fieldnames or ()) != COLUMNS:
        raise ValueError("Dated history CSV columns differ from the archive schema; original bytes preserved.")
    return reader


def _validated_archive_rows(reader):
    try:
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Dated history CSV contains an incomplete or surplus row; original bytes preserved.")
            yield row
    except csv.Error as exc:
        raise ValueError("Dated history CSV is malformed; original bytes preserved.") from exc


def append_dated_reading(path: Path, row: dict) -> None:
    """Append successes only. Preserve historical data; never wipe old readings."""
    if not _valid_reading(row):
        return
    with profile_counts_file_lease(path):
        _append_dated_reading_locked(path, row)


def _append_dated_reading_locked(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    is_new = not path.exists()
    if not is_new:
        _check_archive_tail(path)
        with path.open("r", encoding="utf-8-sig", newline="") as source:
            _dated_reader(source)
    with path.open("a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS, extrasaction="ignore")
        if is_new:
            writer.writeheader()
        writer.writerow(row)
        file.flush()
        os.fsync(file.fileno())


def seed_latest_readings(path: Path, saved: dict) -> int:
    """Migrate old one-reading-per-profile Windows results without losing dates.

    Safe to repeat after interruptions: append only missing dated successes.
    The old latest-results CSV stays unmodified.
    """
    with profile_counts_file_lease(path):
        return _seed_latest_readings_locked(path, saved)


def _seed_latest_readings_locked(path: Path, saved: dict) -> int:
    seen = set()
    if path.exists():
        _check_archive_tail(path)
        with path.open("r", encoding="utf-8-sig", newline="") as source:
            for row in _validated_archive_rows(_dated_reader(source)):
                seen.add(tuple(str(row.get(k, "")) for k in
                               ("username", "checked_at", "followers", "following")))
    additions = []
    for row in saved.values():
        if not _valid_reading(row):
            continue
        identity = tuple(str(row.get(k, "")) for k in
                         ("username", "checked_at", "followers", "following"))
        if identity not in seen:
            additions.append(row)
            seen.add(identity)
    if not additions:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    is_new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=COLUMNS, extrasaction="ignore")
        if is_new:
            writer.writeheader()
        writer.writerows(additions)
        target.flush()
        os.fsync(target.fileno())
    return len(additions)


def recover_unindexed_successes(path: Path, saved: dict, usernames) -> dict:
    """Recover durable first-pass observations only for the selected cohort.

    The worker appends dated evidence before replacing its latest CSV. A
    failed replacement can therefore leave a valid observation in history
    but not in the index. Do not use history to overwrite a verified index,
    infer an audit-cycle receipt, or resurrect unselected profiles.
    """
    targets = set(usernames)
    if not targets or not path.exists():
        return saved
    token = _file_token(path)
    _check_archive_tail(path)
    recovered = {}
    with path.open("r", encoding="utf-8-sig", newline="") as source:
        for reading in _validated_archive_rows(_dated_reader(source)):
            name = reading.get("username")
            if name not in targets or not _valid_reading(reading):
                continue
            previous = saved.get(name)
            if _valid_reading(previous or {}):
                continue
            stamp = _stamp(reading)
            # A later or equally dated index entry is not this interrupted
            # commit. Preserve it, even if its evidence requires rechecking.
            if previous and stamp <= _stamp(previous):
                continue
            candidate = recovered.get(name)
            if candidate is None or stamp > _stamp(candidate):
                recovered[name] = reading
            elif stamp == _stamp(candidate) and reading != candidate:
                raise ValueError("Conflicting dated Profile Counts evidence; original index preserved.")
    if token != _file_token(path):
        raise ValueError("Dated Profile Counts history changed during recovery; reload the workspace.")
    return {**saved, **recovered} if recovered else saved


def read_dated_page(path: Path, offset: int, size: int) -> dict:
    if type(offset) is not int or type(size) is not int or offset < 0 or not 1 <= size <= 2000:
        raise ValueError("History pagination must use a nonnegative offset and size 1–2,000.")
    if not path.exists():
        return {"rows": [], "next_offset": None}
    _check_archive_tail(path)
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = _validated_archive_rows(_dated_reader(file))
        import itertools
        segment = list(itertools.islice(reader, offset, offset + size + 1))
    more = len(segment) > size
    # Historical CSV may predate strict evidence validation. Never rewrite,
    # delete or silently erase those owner snapshots; expose unverifiable
    # "ok" rows with a distinct status so UI/export cannot present them as
    # confirmed follower measurements.
    page_rows = []
    for row in segment[:size]:
        if row.get("status") == "ok" and not _valid_reading(row):
            page_rows.append({
                **row, "status": "invalid_evidence",
                "evidence_warning": "Historical count/date evidence is incomplete; recheck before using this measurement.",
            })
        else:
            page_rows.append(row)
    return {"rows": page_rows, "next_offset": offset + size if more else None}
