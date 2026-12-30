"""Owner-approved Windows Setup updates for Insta Cleaner Pro.

Read-only anonymous stable GitHub Releases checking is automatic; downloads and
Setup execution are always explicit foreground owner actions. No Instagram,
cookies or relationship state is accessed. Untrusted downloads fail closed.
"""
from __future__ import annotations

from dataclasses import dataclass
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import re
import secrets
import stat
import subprocess
import threading
import tempfile
from urllib.parse import urlparse
from urllib.request import Request, urlopen
import zipfile

RELEASE_API = "https://api.github.com/repos/michels-lab/IG-Cleaner-Pro/releases/latest"
REPO = "michels-lab/IG-Cleaner-Pro"
SETUP_PATTERN = re.compile(r"IG-Cleaner-Pro-Windows-Setup-v(\d+\.\d+)\.exe$")
VERSION = re.compile(r"v(\d+)\.(\d+)$")
SHA = re.compile(r"^[0-9a-fA-F]{64}$")
MAX_SETUP_BYTES = 12 * 1024**3  # Installer artifact safety limit, NOT profile/data limit.


def running_on_windows() -> bool:
    return os.name == "nt"


def numeric_version(value: str) -> tuple[int, int]:
    match = VERSION.fullmatch(str(value or ""))
    if not match:
        raise ValueError("Unknown Windows app version format.")
    return int(match[1]), int(match[2])


def release_setup(release: dict, current: str) -> dict | None:
    if not isinstance(release, dict) or release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("Update feed is not a published stable release.")
    tag = str(release.get("tag_name") or "")
    if numeric_version(tag) <= numeric_version("v" + current):
        return None
    name = f"IG-Cleaner-Pro-Windows-Setup-{tag}.exe"
    assets = release.get("assets", [])
    if not isinstance(assets, list):
        raise ValueError("Invalid GitHub release assets.")
    by_name = {}
    for asset in assets:
        if not isinstance(asset, dict):
            raise ValueError("Invalid GitHub release asset.")
        asset_name = asset.get("name")
        if not isinstance(asset_name, str) or asset_name in by_name:
            raise ValueError("Duplicate or invalid GitHub release asset name.")
        by_name[asset_name] = asset
    setup, sums = by_name.get(name), by_name.get("SHA256SUMS.txt")
    if setup is None or sums is None:
        raise ValueError("The stable release has no verified Windows Setup yet.")
    prefix = f"https://github.com/{REPO}/releases/download/{tag}/"
    for asset in (setup, sums):
        expected = prefix + asset["name"]
        if asset.get("browser_download_url") != expected:
            raise ValueError("Release asset URL is not in the official product channel.")
    expected_bytes = setup.get("size")
    if type(expected_bytes) is not int or not 1_000_000 <= expected_bytes <= MAX_SETUP_BYTES:
        raise ValueError("Unexpected Setup asset size.")
    asset_digest = setup.get("digest")
    if asset_digest is not None:
        if not isinstance(asset_digest, str) or not asset_digest.startswith("sha256:") or not SHA.fullmatch(asset_digest[7:]):
            raise ValueError("Invalid official Setup asset digest.")
        asset_digest = asset_digest[7:].lower()
    return dict(version=tag[1:],tag=tag,name=name,download_url=setup["browser_download_url"],
                sums_url=sums["browser_download_url"],size=expected_bytes,asset_digest=asset_digest,
                notes=str(release.get("body") or "")[:6000],
                release_url=f"https://github.com/{REPO}/releases/tag/{tag}")


def parse_sums(body: str, filename: str) -> str:
    matches = []
    for line in body.splitlines():
        found = re.match(r"^([0-9A-Fa-f]{64})\s+\*?(.+?)\s*$", line)
        if found and found[2] == filename:
            matches.append(found[1].lower())
    if len(matches) != 1 or not SHA.fullmatch(matches[0]):
        raise ValueError("Setup SHA-256 is missing or ambiguous in official release checksums.")
    return matches[0]


def _request(url: str):
    return Request(url, headers={"Accept": "application/vnd.github+json",
                                 "User-Agent": "InstaCleanerPro-Windows-Updater"})


def _allowed_redirect(response) -> bool:
    url = urlparse(response.geturl())
    host = (url.hostname or "").lower()
    return url.scheme == "https" and (
        host == "github.com" or host == "api.github.com"
        or host.endswith(".githubusercontent.com")
    )


def _fetch_text(url: str, limit=1_500_000) -> str:
    with urlopen(_request(url), timeout=25) as response:
        if not _allowed_redirect(response):
            raise ValueError("Update metadata redirected outside GitHub.")
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Update metadata exceeds the maximum safe response size.")
    return data.decode("utf-8-sig")


def _sha256(path: Path) -> str:
    checksum = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(1024 * 1024):
            checksum.update(chunk)
    return checksum.hexdigest()


def _zip_member_sha256(archive: zipfile.ZipFile, name: str) -> str:
    digest = hashlib.sha256()
    with archive.open(name) as member:
        while chunk := member.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _unique_json(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate key in update evidence.")
        result[key] = value
    return result


def _archive_name_key(name: str) -> str:
    """Windows restore paths must not have ambiguous or special components."""
    if not isinstance(name, str):
        raise ValueError("Update backup contains an invalid entry name.")
    parts = name.split("/")
    if (len(parts) < 2 or parts[0] not in ("app", "robot")
            or any(not part or part in (".", "..") or part.endswith((".", " "))
                   or re.search(r'[<>:"\\\\|?*\x00-\x1f]', part)
                   or re.fullmatch(r"(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\..*)?", part, re.I)
                   for part in parts)):
        raise ValueError("Update backup contains an unsafe or invalid entry.")
    return "/".join(part.casefold() for part in parts)


def _allowed_backup_entry(name):
    """The writer and reader share exactly the same local evidence policy."""
    parts = name.split("/")
    if name in ("app/IG-Cleaner-Pro.html", "app/second-window/IG-Cleaner-Pro.html"):
        return True
    if parts[0] == "robot":
        return Path(parts[-1]).suffix.lower() in (".csv", ".json", ".done")
    return (len(parts) == 5 and parts[:2] == ["app", "recovery"]
            and parts[2] in ("primary", "secondary")
            and RECOVERY_SCOPE.fullmatch(parts[3])
            and (parts[4] == "restore-intent.json" or RECOVERY_FILE.fullmatch(parts[4])))


def _validate_archive_names(names):
    keys = set()
    for name in names:
        key = _archive_name_key(name)
        if not _allowed_backup_entry(name):
            raise ValueError("Update backup entry is outside the allowed local evidence policy.")
        if key in keys:
            raise ValueError("Update backup contains ambiguous Windows entry names.")
        keys.add(key)
    for key in keys:
        parts = key.split("/")
        if any("/".join(parts[:i]) in keys for i in range(1, len(parts))):
            raise ValueError("Update backup has conflicting file and directory names.")


def verify_restore_point(backup: Path, *, expected_files=None, expected_info=None) -> None:
    """Fail closed if an update backup is missing, truncated or internally inconsistent.

    When creating a backup, independently observed source digests and metadata
    must match as well. A standalone archive check is not a digital signature.
    """
    try:
        fingerprint = _source_fingerprint(backup)
        with zipfile.ZipFile(backup, "r") as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise ValueError("Update backup contains duplicate archive entries.")
            info = json.loads(archive.read("BACKUP-INFO.json"), object_pairs_hook=_unique_json)
            manifest = json.loads(archive.read("BACKUP-CHECKSUMS.json"), object_pairs_hook=_unique_json)
            if not isinstance(info, dict) or type(info.get("schema")) is not int or info["schema"] != 2:
                raise ValueError("Update backup has an unsupported integrity schema.")
            if not isinstance(manifest, dict) or type(manifest.get("schema")) is not int or manifest["schema"] != 1:
                raise ValueError("Update backup has no valid integrity manifest.")
            files = manifest.get("files")
            if not isinstance(files, dict):
                raise ValueError("Update backup has an invalid file manifest.")
            if ((expected_files is not None and files != expected_files)
                    or (expected_info is not None and info != expected_info)):
                raise ValueError("Update backup integrity manifest differs from admitted source evidence.")
            expected = {"BACKUP-INFO.json", "BACKUP-CHECKSUMS.json"} | set(files)
            if set(names) != expected:
                raise ValueError("Update backup entry list differs from its manifest.")
            _validate_archive_names(files)
            for name, digest in files.items():
                if not isinstance(digest, str) or not SHA.fullmatch(digest):
                    raise ValueError("Update backup contains an unsafe or invalid entry.")
                member = archive.getinfo(name)
                if member.is_dir() or stat.S_ISLNK(member.external_attr >> 16):
                    raise ValueError("Update backup contains an unsafe archive entry.")
                if _zip_member_sha256(archive, name) != digest.lower():
                    raise ValueError("Update backup failed file integrity verification.")
        if _source_fingerprint(backup) != fingerprint:
            raise ValueError("Update backup changed during integrity verification.")
    except (OSError, zipfile.BadZipFile, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError("Update backup could not be verified.") from exc


def _is_linked(info):
    # Python versions without Path.is_junction still expose Windows reparse
    # attributes through lstat. Do not traverse any reparse-point directory.
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) &
        getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))


def _source_fingerprint(path: Path):
    info = path.lstat()
    if _is_linked(info) or not stat.S_ISREG(info.st_mode):
        raise ValueError("Update backup source is not a regular local file.")
    # lstat sees hard links as ordinary files. Enforce exclusive identity
    # before inventory/read and after read at the shared source boundary.
    if info.st_nlink != 1:
        raise ValueError("Update backup source has multiple hard links; preserve original storage.")
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def _directory_available(path: Path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    if _is_linked(info) or not stat.S_ISDIR(info.st_mode):
        raise ValueError("Update backup root is not a regular local directory.")
    return True


def _restore_inventory(local_app_home: Path, robot_results: Path):
    inventory = {}
    if _directory_available(local_app_home):
        for relative in (Path("IG-Cleaner-Pro.html"),
                         Path("second-window") / "IG-Cleaner-Pro.html"):
            # A linked optional secondary directory is not an allowed origin.
            if len(relative.parts) > 1:
                parent = local_app_home / relative.parent
                try:
                    if not _directory_available(parent):
                        continue
                except ValueError:
                    continue
            path = local_app_home / relative
            try:
                info = path.lstat()
            except FileNotFoundError:
                continue
            if not _is_linked(info) and stat.S_ISREG(info.st_mode):
                inventory[(Path("app") / relative).as_posix()] = (path, _source_fingerprint(path))
    recovery = local_app_home / "recovery"
    if _directory_available(recovery):
        for slot in ("primary", "secondary"):
            slot_dir = recovery / slot
            if not _directory_available(slot_dir):
                continue
            for scope_dir in sorted(slot_dir.iterdir()):
                if not RECOVERY_SCOPE.fullmatch(scope_dir.name):
                    continue
                if not _directory_available(scope_dir):
                    continue
                # Enforce the same admission limit as preview/capture/export.
                # A backup must not certify a scope that recovery cannot read.
                for path in _scoped_generation_paths(scope_dir) + [scope_dir / "restore-intent.json"]:
                    if path.name == "restore-intent.json":
                        try:
                            fingerprint = _source_fingerprint(path)
                        except FileNotFoundError:
                            continue
                        state = _read_restore_state(path, slot)
                        if (not state or state["generation"] is not None
                                or hashlib.sha256(_recovery_bytes(state["scope"])).hexdigest() != scope_dir.name):
                            raise ValueError("Finish or abandon pending Windows recovery before updating.")
                        # Bind admission to the same bytes verified by the reader.
                        # A new stat after validation must not bless a replacement.
                        if _source_fingerprint(path) != fingerprint:
                            raise ValueError("Local update backup sources changed; pause active work and retry.")
                        inventory[(Path("app") / path.relative_to(local_app_home)).as_posix()] = (path, fingerprint)
                        continue
                    if not RECOVERY_FILE.fullmatch(path.name):
                        continue
                    fingerprint = _source_fingerprint(path)
                    doc = _read_recovery(path)
                    if hashlib.sha256(_recovery_bytes(doc["scope"])).hexdigest() != scope_dir.name:
                        raise ValueError("Recovery directory scope mismatch.")
                    if _source_fingerprint(path) != fingerprint:
                        raise ValueError("Local update backup sources changed; pause active work and retry.")
                    inventory[(Path("app") / path.relative_to(local_app_home)).as_posix()] = (path, fingerprint)
    if _directory_available(robot_results):
        def traversal_error(error):
            raise error
        for directory, dirs, files in os.walk(robot_results, topdown=True, followlinks=False,
                                                onerror=traversal_error):
            root = Path(directory)
            # Prune Windows junctions/reparse points BEFORE descent.
            dirs[:] = [name for name in sorted(dirs)
                       if not _is_linked((root / name).lstat())]
            for filename in sorted(files):
                path = root / filename
                if path.suffix.lower() not in (".csv", ".json", ".done"):
                    continue
                info = path.lstat()
                if _is_linked(info) or not stat.S_ISREG(info.st_mode):
                    continue
                name = (Path("robot") / path.relative_to(robot_results)).as_posix()
                inventory[name] = (path, _source_fingerprint(path))
    _validate_archive_names(inventory)
    return inventory


def _publish_new_file(staged: Path, target: Path):
    """Atomically publish a new file, never replace an existing generation."""
    if os.name == "nt":
        # Windows rename refuses to overwrite, even if target appeared late.
        os.rename(staged, target)
    else:
        # POSIX rename overwrites. Exclusive link + unlink is same-volume.
        os.link(staged, target)
        staged.unlink()


@dataclass(frozen=True)
class _RestorePointReceipt:
    path: Path
    files: dict
    info: dict
    inventory: dict
    fingerprint: tuple

    def verify(self, local_app_home, robot_results):
        if _source_fingerprint(self.path) != self.fingerprint:
            raise ValueError("Published update backup changed; integrity verification failed.")
        verify_restore_point(self.path, expected_files=self.files, expected_info=self.info)
        if (_restore_inventory(local_app_home, robot_results) != self.inventory
                or _source_fingerprint(self.path) != self.fingerprint):
            raise ValueError("Local update backup sources or archive changed; pause active work and retry.")


def create_restore_point(destination: Path, local_app_home: Path, robot_results: Path, version: str) -> Path:
    return _create_restore_point(destination, local_app_home, robot_results, version).path


def _create_restore_point(destination: Path, local_app_home: Path, robot_results: Path, version: str) -> _RestorePointReceipt:
    """Verify a stable inventory of local UI/robot files before publishing backup.

    Detect ordinary concurrent writes, replacements and new/removed evidence.
    This is not a filesystem snapshot or protection against a hostile local
    process intentionally rewriting the files and metadata.
    """
    numeric_version("v" + version)
    inventory = _restore_inventory(local_app_home, robot_results)
    destination.mkdir(parents=True, exist_ok=True)
    if not _directory_available(destination):
        raise ValueError("Update backup destination is unavailable.")
    timestamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    backup = destination / f"IG-Cleaner-Pro-State-{version}-{timestamp}.zip"
    fd, temp_name = tempfile.mkstemp(prefix=".restore-", suffix=".partial", dir=destination)
    os.close(fd)
    temp = Path(temp_name)
    try:
        source_digests = {}
        with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as zipf:
            meta = {"schema": 2, "app_version": version, "utc_created": timestamp,
                    "contents": "local UI file, robot result CSV/JSON journals and verified normalized recovery generations",
                    "excluded": "Chrome sessions/cookies, raw Instagram uploads, live browser localStorage (only verified recovery generations included)"}
            zipf.writestr("BACKUP-INFO.json", json.dumps(meta))
            for name, (path, fingerprint) in inventory.items():
                if _source_fingerprint(path) != fingerprint:
                    raise ValueError("Local update backup sources changed; pause active work and retry.")
                # The checksum must identify the original admitted source,
                # not whatever bytes the ZIP writer happened to emit.
                source_digests[name] = _sha256(path)
                if _source_fingerprint(path) != fingerprint:
                    raise ValueError("Local update backup sources changed; pause active work and retry.")
                zipf.write(path, arcname=name)
                if _source_fingerprint(path) != fingerprint:
                    raise ValueError("Local update backup sources changed; pause active work and retry.")
        with zipfile.ZipFile(temp, "a") as zipf:
            zipf.writestr("BACKUP-CHECKSUMS.json", json.dumps({"schema": 1, "files": source_digests}, sort_keys=True))
        # Close and flush before checking the actual staged bytes. The
        # embedded manifest is not authoritative for this transaction.
        with temp.open("r+b") as stream:
            os.fsync(stream.fileno())
        fingerprint = _source_fingerprint(temp)
        verify_restore_point(temp, expected_files=source_digests, expected_info=meta)
        if _restore_inventory(local_app_home, robot_results) != inventory:
            raise ValueError("Local update backup sources changed; pause active work and retry.")
        if _source_fingerprint(temp) != fingerprint:
            raise ValueError("Staged update backup changed before integrity publication.")
        _publish_new_file(temp, backup)
        # Read the final published pathname, not just the temporary file.
        # If disk or another writer changed it, retain evidence but block Setup.
        receipt = _RestorePointReceipt(backup, source_digests, meta, inventory, _source_fingerprint(backup))
        receipt.verify(local_app_home, robot_results)
    finally:
        temp.unlink(missing_ok=True)
    return receipt



# Only normalized local ledgers; never browser sessions, config, cookies,
# raw uploads or resumable robot/Focus batches.
RECOVERY_KEYS = {**dict.fromkeys(["ig_v13_protected","ig_v13_done","ig_v39_action_log","ig_v47_pending_requests","ig_v47_pending_opened","igc_pending_double_check_seen_v1","ig_cleaner_v96_double_check_seen","ig_cleaner_v96_recheck_seen","ig_cleaner_v95_recheck_seen"], list),
                 **dict.fromkeys(["ig_v15_review_meta","ig_v43_snooze_map","ig_v50_pending_review_meta","ig_v50_pending_snooze_map","ig_v69_profile_history"], dict)}
# Canonical serialized normalized values, not an unlimited account size.
# The outer import request contains a JSON string of the document: every
# escape may be doubled. Budget that separately from the stored generation.
RECOVERY_LIMIT = 32 * 1024 * 1024
RECOVERY_DOCUMENT_LIMIT = RECOVERY_LIMIT + 64 * 1024
RECOVERY_TRANSPORT_LIMIT = 2 * RECOVERY_DOCUMENT_LIMIT + 64 * 1024
RECOVERY_SMALL_REQUEST_LIMIT = 64 * 1024
RECOVERY_RETAIN = 3
RECOVERY_SCAN_LIMIT = 32
RECOVERY_FILE = re.compile(r"^generation-[0-9]{20}-[0-9a-f]{64}\.json$")
RECOVERY_SCOPE = re.compile(r"^[0-9a-f]{64}$")


def _scoped_generation_paths(directory):
    paths = []
    for path in directory.iterdir():
        if RECOVERY_FILE.fullmatch(path.name):
            paths.append(path)
            if len(paths) > RECOVERY_SCAN_LIMIT:
                raise ValueError("Unexpected recovery inventory size; originals preserved.")
    return sorted(paths, reverse=True)


def _recovery_bytes(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def _recovery_scope(owner, account):
    if not isinstance(owner, str) or not isinstance(account, str):
        raise ValueError("Invalid recovery scope.")
    if owner == "signed_out" and account == "legacy":
        return {"owner": owner, "account": account}
    if not re.fullmatch(r"u_[a-z0-9]+_[0-9]+", owner) or not re.fullmatch(r"ig_[a-z0-9_-]{8,64}", account):
        raise ValueError("Recovery requires a verified named account or signed-out legacy data.")
    return {"owner": owner, "account": account}



HISTORY_FIELDS = ("username", "opened", "reopened", "reviewed", "unconfirmed",
                  "snoozed", "lastOpened", "lastReviewed", "lastDecision", "lastSection", "events")


def _history_records(value):
    """Inspect actual profile identities across the existing plain/v2/v3/v4 codecs.

    Do not use envelope keys as profile identities. Reject unknown formats,
    duplicate users and bad dictionary references without rewriting evidence.
    """
    if not isinstance(value, dict):
        raise ValueError("Invalid profile history.")
    version = value.get("__igcHistoryCompact")
    if "__igcHistorySparse" in value:
        # The released v120.97 reader rejects this legacy-recognized but
        # intentionally non-v3 envelope before touching profile identities.
        if (version != 3 or type(value["__igcHistorySparse"]) is not int or value["__igcHistorySparse"] != 4
                or set(value) != {"__igcHistoryCompact", "__igcHistorySparse", "dictionary", "sparseRows"}
                or not isinstance(value.get("sparseRows"), list)):
            raise ValueError("Invalid guarded v4 profile history.")
        value = {"__igcHistoryCompact": 4, "dictionary": value.get("dictionary"), "rows": value["sparseRows"]}
        version = 4
    elif version == 4:
        raise ValueError("Unguarded v4 profile history.")
    if "__igcHistoryCompact" not in value:
        result = value
    else:
        if type(version) is not int or version not in (2, 3, 4) or not isinstance(value.get("rows"), list):
            raise ValueError("Unknown or malformed profile history codec.")
        dictionary = value.get("dictionary", [])
        if version in (3, 4) and (not isinstance(dictionary, list) or any(not isinstance(pair, list) or len(pair) != 2 for pair in dictionary)):
            raise ValueError("Invalid profile history dictionary.")
        result = {}
        for row in value["rows"]:
            if not isinstance(row, list) or len(row) < 2 or not isinstance(row[0], str) or row[0] in result or type(row[1]) is not int:
                raise ValueError("Duplicate or malformed profile history row.")
            user, mask = row[:2]
            if mask == -1 and len(row) == 3:
                result[user] = row[2]
                continue
            if version == 4:
                if not 0 <= mask < 1 << len(HISTORY_FIELDS) or len(row) < 4 or type(row[2]) is not int:
                    raise ValueError("Invalid v4 history field mask.")
                defaults = row[2]
                if not 0 <= defaults < 1 << len(HISTORY_FIELDS) or defaults & mask != defaults:
                    raise ValueError("Invalid v4 history defaults.")
                pos = 3
                values = []
                for i in range(len(HISTORY_FIELDS)):
                    if not mask & (1 << i):
                        values.append(None)
                    elif defaults & (1 << i):
                        values.append(user if i == 0 else 0 if i <= 7 else "" if i <= 9 else [])
                    else:
                        if pos >= len(row) - 1:
                            raise ValueError("Truncated v4 history row.")
                        values.append(row[pos])
                        pos += 1
                if pos != len(row) - 1:
                    raise ValueError("Invalid v4 history extras.")
                row = [user, mask, *values, row[pos]]
            if not 0 <= mask < 1 << len(HISTORY_FIELDS) or len(row) != len(HISTORY_FIELDS) + 3 or not isinstance(row[-1], dict):
                raise ValueError("Invalid profile history field mask.")
            entry = {}
            for i, name in enumerate(HISTORY_FIELDS):
                if not mask & (1 << i):
                    continue
                data = row[2+i]
                if name == "events" and isinstance(data, list):
                    events = []
                    for ev in data:
                        if not isinstance(ev, list) or not ev or type(ev[0]) is not int:
                            raise ValueError("Invalid compact history event.")
                        if ev[0] == 1 and len(ev) == 2:
                            events.append(ev[1])
                        elif ev[0] == 0 and version == 2 and len(ev) == 4:
                            events.append({"ts": ev[1], "event": ev[2], "details": ev[3]})
                        elif ev[0] == 0 and version in (3, 4) and len(ev) == 3 and type(ev[2]) is int and 0 <= ev[2] < len(dictionary):
                            pair = dictionary[ev[2]]
                            events.append({"ts": ev[1], "event": pair[0], "details": pair[1]})
                        else:
                            raise ValueError("Invalid history event dictionary reference.")
                    data = events
                entry[name] = data
            if set(entry) & set(row[-1]):
                raise ValueError("Conflicting compact history fields.")
            entry.update(row[-1])
            result[user] = entry
    normalized = {}
    for user, entry in result.items():
        if not isinstance(user, str) or not re.fullmatch(r"[A-Za-z0-9._]{1,30}", user) or user.lower() in normalized:
            raise ValueError("Invalid or duplicate profile history identity.")
        normalized[user.lower()] = entry
    return normalized



def _validate_profile_history_ingress(parsed, previous):
    """Validate decoded new evidence, without rewriting readable legacy rows.

    All three history codecs share this admission contract. Existing malformed
    legacy records can remain byte-identical in an otherwise valid generation;
    they cannot be introduced or changed by a new capture or portable import.
    """
    key = "ig_v69_profile_history"
    if key not in parsed:
        return
    old = _history_records(previous[key]) if key in previous else {}
    error = "Invalid recovery profile history."
    def number(value, minimum, maximum):
        return (type(value) in (int, float) and minimum <= value <= maximum
                and int(value) == value)
    for user, entry in _history_records(parsed[key]).items():
        if user in old and _recovery_bytes(old[user]) == _recovery_bytes(entry):
            continue
        if not isinstance(entry, dict):
            raise ValueError(error)
        if "username" in entry and (not isinstance(entry["username"], str)
                                     or entry["username"].lower() != user):
            raise ValueError(error)
        for field in ("opened", "reopened", "reviewed", "unconfirmed", "snoozed"):
            if field in entry and not number(entry[field], 0, 9007199254740991):
                raise ValueError(error)
        for field in ("lastOpened", "lastReviewed"):
            if field in entry and not number(entry[field], 0, 8640000000000000):
                raise ValueError(error)
        for field in ("lastDecision", "lastSection"):
            if field in entry and not isinstance(entry[field], str):
                raise ValueError(error)
        if "events" in entry:
            events = entry["events"]
            if not isinstance(events, list):
                raise ValueError(error)
            for event in events:
                if (not isinstance(event, dict)
                        or not number(event.get("ts"), 1, 8640000000000000)
                        or not isinstance(event.get("event"), str)
                        or not event["event"].strip()
                        or ("details" in event and not isinstance(event["details"], dict))):
                    raise ValueError(error)


def _validate_pending_review_archives(parsed, previous=None):
    """Validate new/changed archives, preserving unchanged legacy evidence."""
    incoming = parsed.get("ig_v50_pending_review_meta", {})
    prior = (previous or {}).get("ig_v50_pending_review_meta", {})
    error = "Invalid Pending review history."
    for user, entry in incoming.items():
        if user in prior and _recovery_bytes(prior[user]) == _recovery_bytes(entry):
            continue
        if not isinstance(entry, dict) or "previousReviews" not in entry:
            continue
        rows = entry["previousReviews"]
        if not isinstance(rows, list) or len(rows) > 25:
            raise ValueError(error)
        if not rows:
            continue
        now = entry.get("reviewedAt")
        if type(now) not in (int, float) or not 0 < now <= 8640000000000000:
            raise ValueError(error)
        stamps = []
        for row in rows:
            stamp = row.get("reviewedAt") if isinstance(row, dict) else None
            if type(stamp) not in (int, float) or not 0 < stamp <= now:
                raise ValueError(error)
            stamps.append(stamp)
        if stamps != sorted(stamps):
            raise ValueError(error)


def _protect_pending_review_history(previous, current):
    """Preserve Pending Double Check evidence across native Vault rotation.

    The workspace appends archived decisions and keeps the last 25. Normal
    reviews may leave the archive unchanged. A newer current review alone
    cannot prove that old archived decisions were intentionally removed.
    """
    before = previous.get("previousReviews", [])
    after = current.get("previousReviews", [])
    if _recovery_bytes(before) == _recovery_bytes(after):
        return
    error = "Recovery would lose or change saved Pending review history."
    if (not isinstance(before, list) or not isinstance(after, list)
            or not after or len(after) > 25):
        raise ValueError(error)

    def stamps(rows):
        result = []
        for row in rows:
            stamp = row.get("reviewedAt") if isinstance(row, dict) else None
            if type(stamp) not in (int, float) or not 0 < stamp <= 8640000000000000:
                raise ValueError(error)
            result.append(stamp)
        if result != sorted(result):
            raise ValueError(error)
        return result

    old_times, new_times = stamps(before), stamps(after)
    now = current.get("reviewedAt")
    if type(now) not in (int, float) or not 0 < now <= 8640000000000000 or new_times[-1] > now:
        raise ValueError(error)
    prior = [_recovery_bytes(row) for row in before]
    incoming = [_recovery_bytes(row) for row in after]
    if len(incoming) > len(prior) and incoming[:len(prior)] == prior:
        return
    if len(incoming) == 25 and prior:
        overlap = next((n for n in range(min(len(prior), len(incoming)), 0, -1)
                        if prior[-n:] == incoming[:n]), 0)
        if overlap and overlap < len(incoming) and min(new_times[overlap:]) >= max(old_times):
            return
        if not overlap and min(new_times) > max(old_times):
            return
    raise ValueError(error)


def _protect_review_metadata(old, new, *, pending=False):
    # Identity alone is insufficient: stale sync can retain every username
    # while replacing a later confirmed review with older metadata.
    for user, previous in old.items():
        if not isinstance(previous, dict):
            if _recovery_bytes(new[user]) != _recovery_bytes(previous):
                raise ValueError("Recovery would change unrecognized review evidence.")
            continue
        current = new[user]
        if pending:
            if isinstance(current, dict):
                _protect_pending_review_history(previous, current)
            elif previous.get("previousReviews"):
                raise ValueError("Recovery would lose saved Pending review history.")
        stamp = previous.get("reviewedAt")
        if type(stamp) not in (int, float) or stamp <= 0:
            continue
        now = current.get("reviewedAt") if isinstance(current, dict) else None
        if type(now) not in (int, float) or now < stamp:
            raise ValueError("Recovery would downgrade saved review timestamp.")
        if now == stamp and _recovery_bytes(previous) != _recovery_bytes(current):
            raise ValueError("Recovery would change review evidence at the same timestamp.")


def _protect_profile_history(old, new):
    # The canonical workspace appends history events and retains the last 25.
    # Allow that exact rolling suffix, never accept a partial/stale history
    # solely because all the profile identities survived.
    for user, previous in old.items():
        current = new[user]
        if _recovery_bytes(previous) == _recovery_bytes(current):
            continue
        if not isinstance(previous, dict) or not isinstance(current, dict):
            raise ValueError("Recovery would change unrecognized profile history.")
        for field in ("opened", "reopened", "reviewed", "unconfirmed",
                      "snoozed", "lastOpened", "lastReviewed"):
            value = previous.get(field)
            if type(value) in (int, float) and value > 0:
                next_value = current.get(field)
                if type(next_value) not in (int, float) or next_value < value:
                    raise ValueError("Recovery would downgrade saved profile history.")
        if (previous.get("lastReviewed", 0) == current.get("lastReviewed", 0)
                and previous.get("lastDecision") and
                previous.get("lastDecision") != current.get("lastDecision")):
            raise ValueError("Recovery would change the last confirmed decision.")
        before = previous.get("events", [])
        after = current.get("events", [])
        if _recovery_bytes(before) == _recovery_bytes(after) or not before:
            continue
        if not isinstance(before, list) or not isinstance(after, list) or not after:
            raise ValueError("Recovery would lose saved profile history events.")
        # Compare event bytes rather than timestamps alone: duplicate events
        # at the same millisecond still carry independent evidence.
        prior = [_recovery_bytes(event) for event in before]
        incoming = [_recovery_bytes(event) for event in after]
        if len(incoming) >= len(prior) and incoming[:len(prior)] == prior:
            continue
        if len(incoming) == 25:
            overlap = next((n for n in range(min(len(prior), len(incoming)), 0, -1)
                            if prior[-n:] == incoming[:n]), 0)
            # New events must be at least as recent as the prior window.
            # Otherwise even a reversed list could share a one-event suffix.
            def timestamp(event):
                value = event.get("ts") if isinstance(event, dict) else None
                return value if type(value) in (int, float) and value > 0 else None
            prior_times = [timestamp(event) for event in before]
            next_times = [timestamp(event) for event in after]
            if all(t is not None for t in prior_times + next_times):
                if next_times == sorted(next_times):
                    if overlap and overlap < len(incoming) and min(next_times[overlap:]) >= max(prior_times):
                        continue
                    # A complete newer window may legitimately contain no
                    # old events; tied timestamps cannot prove that rollover.
                    if min(next_times) > max(prior_times):
                        continue
        raise ValueError("Recovery would lose or change saved profile history events.")


def _protect_action_log(before, after):
    """The existing action log prepends events and caps them at 500.

    Unlike immutable audit events, legitimate rolling history can drop the
    oldest tail. Never let a stale or partially loaded list rotate recovery.
    Validate only changed logs to keep existing legacy generations readable.
    """
    # Python considers True == 1 (including inside containers); JSON evidence
    # must use the same canonical comparison as checksums and shared IDs.
    if _recovery_bytes(before) == _recovery_bytes(after):
        return
    def records(rows):
        if not isinstance(rows,list) or len(rows)>500:
            raise ValueError("Invalid rolling action history.")
        ids = set()
        for row in rows:
            if (not isinstance(row,dict) or not isinstance(row.get("id"),str)
                    or not row["id"].strip() or row["id"] in ids
                    or type(row.get("ts")) not in (int,float)
                    or not 0 < row["ts"] <= 8640000000000000):
                raise ValueError("Invalid or duplicate rolling action history.")
            ids.add(row["id"])
        return [_recovery_bytes(row) for row in rows], ids
    incoming, incoming_ids = records(after)
    if not before:
        dates = [row["ts"] for row in after]
        if dates != sorted(dates, reverse=True):
            raise ValueError("Invalid rolling action history order.")
        return
    prior, prior_ids = records(before)
    if not incoming:
        raise ValueError("Recovery would lose rolling action history.")
    # All shared IDs must keep their full evidence, including description,
    # mode, timestamps and data; reject duplicates or reordered overlap.
    known={row["id"]:_recovery_bytes(row) for row in before}
    if any(known[row["id"]]!=_recovery_bytes(row) for row in after if row["id"] in known):
        raise ValueError("Recovery would change rolling action history.")
    overlap=next((n for n in range(min(len(prior),len(incoming)),0,-1)
                  if incoming[-n:]==prior[:n]),0)
    if overlap != len(prior_ids & incoming_ids):
        raise ValueError("Recovery would reorder rolling action history.")
    fresh=after[:len(after)-overlap]
    if not fresh or (overlap!=len(before) and len(after)!=500):
        raise ValueError("Recovery would truncate rolling action history.")
    dates=[row["ts"] for row in fresh]
    if dates!=sorted(dates,reverse=True) or min(dates)<max(row["ts"] for row in before):
        raise ValueError("Recovery would regress rolling action history.")
    if not overlap and min(dates)<=max(row["ts"] for row in before):
        raise ValueError("Recovery cannot prove complete rolling action history replacement.")


def _recovery_values(values):
    if not isinstance(values, dict) or not values or not set(values) <= set(RECOVERY_KEYS):
        raise ValueError("Unsupported recovery ledger keys.")
    if any(not isinstance(raw, str) for raw in values.values()):
        raise ValueError("Recovery requires serialized ledger bytes.")
    # Reject over-limit payloads before decoding/allocating nested ledgers.
    if len(_recovery_bytes(values)) > RECOVERY_LIMIT:
        raise ValueError("Recovery exceeds the 32 MiB normalized-data limit; previous recovery retained.")
    result = {}
    def inspect(value):
        if isinstance(value, dict):
            for k, v in value.items():
                if re.sub(r"[^a-z0-9]", "", k.lower()) in {"password", "accesstoken", "refreshtoken", "authorization", "cookie", "cookies", "sessiontoken", "apikey"}:
                    raise ValueError("Credentials excluded.")
                inspect(v)
        elif isinstance(value, list):
            for v in value:
                inspect(v)
        elif type(value) is float and not math.isfinite(value):
            # json.loads also accepts exponent overflow such as 1e999;
            # parse_constant alone does not reject that case.
            raise ValueError("Invalid ledger number.")
    def invalid_number(_):
        raise ValueError("Invalid ledger number.")
    for key, raw in values.items():
        try:
            parsed = json.loads(raw, object_pairs_hook=_unique_json, parse_constant=invalid_number)
            if not isinstance(parsed, RECOVERY_KEYS[key]):
                raise ValueError("Invalid ledger type.")
            inspect(parsed)
            if key == "ig_v69_profile_history":
                _history_records(parsed)
            if key == RECOVERY_AUDIT:
                _audit_ids(parsed)
            if key == RECOVERY_SNAPSHOTS:
                _snapshot_records(parsed)
            if key == RECOVERY_COUNTS:
                _counts_records(parsed)
            if key == RECOVERY_FOCUS and (not isinstance(parsed.get("rows"), list) or not parsed["rows"]):
                raise ValueError("Invalid archived Focus evidence.")
        except (RecursionError, TypeError, ValueError) as exc:
            raise ValueError("Invalid or unsupported recovery ledger: " + key) from exc
        result[key] = parsed
    return result



RECOVERY_FOCUS = "igc_recovery_focus_evidence_v1"
RECOVERY_AUDIT = "igc_recovery_audit_events_v1"
RECOVERY_SNAPSHOTS = "igc_recovery_relation_snapshots_v1"
RECOVERY_COUNTS = "igc_recovery_profile_counts_v1"
RECOVERY_KEYS[RECOVERY_FOCUS] = dict
RECOVERY_KEYS[RECOVERY_AUDIT] = list
RECOVERY_KEYS[RECOVERY_SNAPSHOTS] = list
RECOVERY_KEYS[RECOVERY_COUNTS] = dict


def _recovery_has_evidence(parsed):
    for key, value in parsed.items():
        if key == "ig_v69_profile_history":
            if _history_records(value):
                return True
        elif key == RECOVERY_COUNTS:
            if value["latest"] or value["history"]:
                return True
        elif value:
            return True
    return False


def _validate_recovery_doc(doc, scope):
    if not isinstance(doc, dict) or set(doc) != {"schema", "scope", "created", "values", "digest"} or type(doc["schema"]) is not int or doc["schema"] != 1:
        raise ValueError("Unsupported recovery schema.")
    if doc["scope"] != scope or _recovery_scope(**doc["scope"]) != scope:
        raise ValueError("Recovery belongs to a different account.")
    if not isinstance(doc["created"], str) or not re.fullmatch(r"[0-9]{20}", doc["created"]):
        raise ValueError("Invalid recovery timestamp.")
    # The timestamp orders generations and guards rotation. A matching
    # checksum/name does not establish that it represents a real UTC instant.
    # Validate fixed-width fields without strptime's variable-width parsing.
    stamp = doc["created"]
    try:
        dt.datetime(int(stamp[:4]), int(stamp[4:6]), int(stamp[6:8]),
                    int(stamp[8:10]), int(stamp[10:12]), int(stamp[12:14]),
                    int(stamp[14:]), tzinfo=dt.timezone.utc)
    except ValueError as exc:
        raise ValueError("Invalid recovery timestamp.") from exc
    parsed = _recovery_values(doc["values"])
    if not _recovery_has_evidence(parsed):
        raise ValueError("Empty recovery is not restorable.")
    digest = hashlib.sha256(_recovery_bytes({k:v for k,v in doc.items() if k != "digest"})).hexdigest()
    if doc["digest"] != digest:
        raise ValueError("Recovery checksum mismatch.")
    return doc


def _validate_recovery_ingress(parsed, previous=None):
    """One admission contract for new captures and portable evidence.

    The legacy decoder stays read-only and permissive for existing evidence.
    Reuse the established comparison identity rules; do not normalize,
    collapse or silently rewrite two ambiguous identities.
    """
    prior = previous or {}
    _validate_profile_history_ingress(parsed, prior)
    _validate_pending_review_archives(parsed, prior)
    _validate_snapshot_ingress(parsed, prior)
    if "ig_v39_action_log" in parsed:
        _protect_action_log(prior.get("ig_v39_action_log"), parsed["ig_v39_action_log"])
    for key in _COMPARISON_PROFILE_SETS | _COMPARISON_PROFILE_MAPS | {"ig_v47_pending_requests"}:
        if key not in parsed or (key in prior and _recovery_bytes(prior[key]) == _recovery_bytes(parsed[key])):
            continue
        try:
            _comparison_collections(key, parsed[key])
            if key == "ig_v47_pending_requests":
                # A normalized import row may lack a date, but a supplied
                # date cannot be a boolean, string, negative or impossible.
                for row in parsed[key]:
                    if "timestamp" in row and (type(row["timestamp"]) not in (int,float)
                            or not 0 <= row["timestamp"] <= 8640000000000000):
                        raise ValueError("Invalid Pending request timestamp.")
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            raise ValueError("Invalid or duplicate recovery profile identity: " + key) from exc
    # A correct outer checksum does not prove that a record is usable.
    # Preserve unchanged legacy records; never introduce new scalar review
    # metadata, impossible timestamps or nonnumeric pause deadlines.
    for key in ("ig_v15_review_meta", "ig_v50_pending_review_meta",
                "ig_v43_snooze_map", "ig_v50_pending_snooze_map"):
        for user, record in parsed.get(key, {}).items():
            previous = prior.get(key, {})
            if user in previous and _recovery_bytes(previous[user]) == _recovery_bytes(record):
                continue
            if key in ("ig_v15_review_meta", "ig_v50_pending_review_meta"):
                if not isinstance(record, dict):
                    raise ValueError("Invalid recovery review metadata.")
                if "reviewedAt" in record and (type(record["reviewedAt"]) not in (int, float)
                        or not 0 < record["reviewedAt"] <= 8640000000000000):
                    raise ValueError("Invalid recovery review timestamp.")
            elif type(record) not in (int, float) or not 0 <= record <= 8640000000000000:
                raise ValueError("Invalid recovery pause deadline.")


def _import_recovery(raw, scope):
    if not isinstance(raw, str) or len(raw.encode("utf-8")) > RECOVERY_DOCUMENT_LIMIT:
        raise ValueError("Invalid or oversized recovery document.")
    try:
        # Existing Desktop downloadFile emits UTF-8 BOM for compatibility.
        # Strip only one leading marker, never change ledger/digest content.
        doc = json.loads(raw.removeprefix("\ufeff"), object_pairs_hook=_unique_json)
        _validate_recovery_doc(doc, scope)
        # Portable inspection and first capture use the same admission
        # contract; historical generation reads intentionally do not.
        _validate_recovery_ingress(_recovery_values(doc["values"]))
        return doc
    except (TypeError, KeyError, AttributeError, RecursionError, ValueError) as exc:
        raise ValueError("Recovery import failed schema, scope or checksum verification.") from exc


def _audit_ids(rows):
    ids = set()
    for row in rows:
        if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
                or not row["id"].strip() or row["id"] in ids
                or not isinstance(row.get("action"), str) or not row["action"].strip()
                or type(row.get("ts")) not in (int, float)
                or not 0 < row["ts"] <= 8640000000000000):
            raise ValueError("Invalid or duplicate audit recovery event.")
        ids.add(row["id"])
    return ids



def _snapshot_records(rows):
    result = {}
    for row in rows:
        if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
                or not re.fullmatch(r"(?:rel_|legacy_)[a-z0-9]+", row["id"])
                or row["id"] in result or not isinstance(row.get("savedAt"), str)):
            raise ValueError("Invalid or duplicate relationship snapshot.")
        try:
            dt.datetime.fromisoformat(row["savedAt"].replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("Invalid snapshot date.") from exc
        for kind in ("following", "followers", "pending"):
            if not isinstance(row.get(kind), list):
                raise ValueError("Invalid snapshot relationship list.")
            for item in row[kind]:
                if (not isinstance(item, list) or len(item) != 2
                        or not isinstance(item[0], str) or not re.fullmatch(r"[A-Za-z0-9._]{1,30}", item[0])
                        or (item[1] is not None and type(item[1]) not in (int, float))):
                    raise ValueError("Invalid normalized snapshot relationship.")
        result[row["id"]] = _recovery_bytes({k:row[k] for k in ("following","followers","pending")})
    return result



def _counts_records(value):
    """Only normalized measurement fields; no controller credentials or work queues."""
    if not isinstance(value, dict) or set(value) != {"latest", "history"}:
        raise ValueError("Invalid Profile Counts recovery schema.")
    required = {"username", "followers", "following", "checked_at", "status", "source", "approximate"}
    latest, history = {}, {}
    def record(row, historical=False):
        if not isinstance(row, dict) or set(row) != required:
            raise ValueError("Invalid Profile Counts record fields.")
        user = row["username"]
        if not isinstance(user, str) or not re.fullmatch(r"[a-z0-9._]{1,30}", user):
            raise ValueError("Invalid Profile Counts username.")
        if row["status"] not in ("ok", "error", "unavailable") or historical and row["status"] != "ok":
            raise ValueError("Invalid Profile Counts status.")
        for k in ("followers","following"):
            count = row[k]
            if not isinstance(count, str) or (count != "" and not re.fullmatch(r"[0-9]{1,15}", count)) or (row["status"] == "ok" and count == ""):
                raise ValueError("Invalid Profile Counts measurement.")
        if type(row["approximate"]) is not bool or not isinstance(row["source"], str) or not row["source"] or len(row["source"]) > 128:
            raise ValueError("Invalid Profile Counts provenance.")
        stamp = row["checked_at"]
        # Match the browser's calendar/timezone contract. fromisoformat
        # alone silently truncates >6 fractional digits and normalizes
        # invalid offsets such as +01:60, making Vault accept unrestorable rows.
        match = re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,6})?)?(?:Z|[+-]([0-9]{2}):([0-9]{2}))",
            stamp,
        ) if isinstance(stamp, str) else None
        if match is None or (match.group(1) is not None and
                             (int(match.group(1)) >= 24 or int(match.group(2)) >= 60)):
            raise ValueError("Invalid Profile Counts timestamp.")
        try:
            moment = dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("Invalid Profile Counts timestamp.") from exc
        if moment.tzinfo is None:
            raise ValueError("Profile Counts timestamp has no timezone.")
        return user, moment
    if not isinstance(value["latest"], list) or not isinstance(value["history"], list):
        raise ValueError("Invalid Profile Counts recovery collections.")
    for row in value["latest"]:
        user, moment = record(row)
        if user in latest:
            raise ValueError("Duplicate latest Profile Counts identity.")
        latest[user] = (row, moment)
    for row in value["history"]:
        user, _ = record(row, True)
        ident = (user,row["checked_at"],row["followers"],row["following"])
        if ident in history:
            raise ValueError("Duplicate historical Profile Counts identity.")
        history[ident] = _recovery_bytes(row)
    for row, _ in latest.values():
        if row["status"] == "ok":
            ident=(row["username"],row["checked_at"],row["followers"],row["following"])
            if history.get(ident)!=_recovery_bytes(row):
                raise ValueError("Latest successful count lacks matching historical evidence and provenance.")
    return latest, history



def _snapshot_ingress_date(value):
    """Accept interoperable ISO dates, not Python-only or ambiguous local dates."""
    if not isinstance(value, str):
        raise ValueError("Invalid snapshot import date.")
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        value += "T00:00:00Z"
    match = re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,6})?)?(?:Z|[+-]([0-9]{2}):([0-9]{2}))",
        value,
    )
    if match is None or (match.group(1) is not None and
                         (int(match.group(1)) >= 24 or int(match.group(2)) >= 60)):
        raise ValueError("Invalid snapshot import date.")
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("Invalid snapshot import date.") from exc


def _validate_snapshot_ingress(parsed, previous):
    """New or changed observations must be usable by the snapshot ledger.

    Older generations remain readable and exportable byte for byte. An
    unchanged legacy row must not prevent protecting unrelated new decisions.
    """
    if RECOVERY_SNAPSHOTS not in parsed:
        return
    old = {row["id"]: _recovery_bytes(row) for row in previous.get(RECOVERY_SNAPSHOTS, [])}
    for row in parsed[RECOVERY_SNAPSHOTS]:
        if old.get(row["id"]) == _recovery_bytes(row):
            continue
        saved = _snapshot_ingress_date(row["savedAt"])
        if "lastImportedAt" in row and _snapshot_ingress_date(row["lastImportedAt"]) < saved:
            raise ValueError("Snapshot import date precedes original observation.")
        if "importCount" in row and (type(row["importCount"]) is not int
                                     or not 1 <= row["importCount"] <= 9007199254740991):
            raise ValueError("Invalid snapshot import count.")
        if "listCoverage" in row:
            coverage = row["listCoverage"]
            if (not isinstance(coverage, dict) or set(coverage) != {"following", "followers", "pending"}
                    or any(type(value) is not bool for value in coverage.values())
                    or (coverage["followers"] and row.get("followersEvidence") not in ("complete_or_json", "html"))):
                raise ValueError("Invalid snapshot list coverage.")
        counts = row.get("counts", {})
        if not isinstance(counts, dict):
            raise ValueError("Invalid snapshot relationship counts.")
        for kind in ("following", "followers", "pending"):
            if kind in counts and (type(counts[kind]) is not int or counts[kind] != len(row[kind])):
                raise ValueError("Snapshot relationship counts differ from evidence.")
            for _, stamp in row[kind]:
                if stamp is not None and not 0 <= stamp <= 8640000000000000:
                    raise ValueError("Invalid snapshot relationship timestamp.")


def _protect_snapshot_history(previous, current):
    # Reimporting an identical relationship set legitimately updates
    # lastImportedAt/importCount and source, but its coverage and original date
    # must not move and accumulated import evidence cannot shrink.
    old = _snapshot_records(previous)
    new = _snapshot_records(current)
    if any(new.get(k) != v for k,v in old.items()):
        raise ValueError("Recovery would discard or change snapshot relationship evidence.")
    latest = {row["id"]:row for row in current}
    for row in previous:
        incoming = latest[row["id"]]
        if _recovery_bytes(row) == _recovery_bytes(incoming):
            continue
        if row["savedAt"] != incoming["savedAt"]:
            raise ValueError("Recovery would change the original snapshot date.")
        if _recovery_bytes(row.get("followersEvidence")) != _recovery_bytes(incoming.get("followersEvidence")):
            raise ValueError("Recovery would change snapshot follower coverage evidence.")
        if _recovery_bytes(row.get("listCoverage")) != _recovery_bytes(incoming.get("listCoverage")):
            raise ValueError("Recovery would change snapshot list coverage evidence.")
        if type(row.get("importCount")) is int and row["importCount"] > 0:
            count = incoming.get("importCount")
            if type(count) is not int or count < row["importCount"]:
                raise ValueError("Recovery would downgrade snapshot import count.")
        if isinstance(row.get("lastImportedAt"), str):
            try:
                before = _snapshot_ingress_date(row["lastImportedAt"])
                after = _snapshot_ingress_date(incoming["lastImportedAt"])
                if after < before:
                    raise ValueError("Snapshot import date regressed.")
            except (KeyError, AttributeError, TypeError, ValueError) as exc:
                raise ValueError("Recovery would downgrade snapshot import date.") from exc


def _verify_durable_readback(expected, readback):
    """Verify the browser-reported actual rows, not just their identities.

    This is not independent access to IndexedDB. The native layer compares
    complete scoped target rows, with no unrelated account records required.
    """
    keys = set(expected) & {RECOVERY_AUDIT, RECOVERY_SNAPSHOTS, RECOVERY_COUNTS}
    if readback is None and not keys:
        return
    if not isinstance(readback, dict) or set(readback) != keys:
        raise ValueError("Durable recovery readback missing or unexpected ledger.")
    for key in keys:
        prior = json.loads(expected[key], object_pairs_hook=_unique_json)
        actual = readback[key]
        if key == RECOVERY_COUNTS:
            if not isinstance(actual, dict):
                raise ValueError("Profile Counts durable readback incomplete.")
            old_latest, old_history = _counts_records(prior)
            new_latest, new_history = _counts_records(actual)
            if (set(old_latest) != set(new_latest) or old_history != new_history
                    or any(_recovery_bytes(row) != _recovery_bytes(new_latest[user][0])
                           for user,(row,_) in old_latest.items())):
                raise ValueError("Profile Counts durable readback differs.")
        else:
            if not isinstance(actual, list):
                raise ValueError("Durable recovery readback is not an array.")
            validator = _audit_ids if key == RECOVERY_AUDIT else _snapshot_records
            validator(actual)
            before = {r["id"]:_recovery_bytes(r) for r in prior}
            after = {r["id"]:_recovery_bytes(r) for r in actual}
            if before != after:
                raise ValueError("Durable recovery readback differs: " + key)


def _protect_counts(previous, current):
    old_latest, old_history = _counts_records(previous)
    new_latest, new_history = _counts_records(current)
    if any(new_history.get(k) != v for k,v in old_history.items()) or not set(old_latest) <= set(new_latest):
        raise ValueError("Recovery would discard or change dated Profile Counts evidence.")
    for user, (old, stamp) in old_latest.items():
        new, new_stamp = new_latest[user]
        # Latest denotes the last successful measurement whenever one
        # exists; a failed attempt is not a measurement and cannot displace it.
        if old["status"] == "ok" and new["status"] != "ok":
            raise ValueError("Recovery would downgrade latest Profile Counts.")
        if old["status"] != "ok" and new["status"] == "ok":
            continue
        if new_stamp < stamp or (new_stamp == stamp and old != new):
            raise ValueError("Recovery would downgrade latest Profile Counts.")



# Read-only comparison of normalized evidence. Identity comparisons never
# authorize a merge, a review decision or an external relationship action.
_COMPARISON_PROFILE_SETS = {"ig_v13_protected","ig_v13_done","ig_v47_pending_opened",
                            "igc_pending_double_check_seen_v1","ig_cleaner_v96_double_check_seen",
                            "ig_cleaner_v96_recheck_seen","ig_cleaner_v95_recheck_seen"}
_COMPARISON_PROFILE_MAPS = {"ig_v15_review_meta","ig_v43_snooze_map",
                            "ig_v50_pending_review_meta","ig_v50_pending_snooze_map"}
_COMPARISON_EXAMPLES = 8


def _comparison_profile(user):
    if not isinstance(user, str) or not re.fullmatch(r"[A-Za-z0-9._]{1,30}", user):
        raise ValueError("Unrecognized profile identity.")
    return user.lower()


def _comparison_index(rows, identity, evidence=lambda row: row):
    records = {}
    for row in rows:
        key = identity(row)
        if key in records:
            raise ValueError("Duplicate comparison identity.")
        records[key] = _recovery_bytes(evidence(row))
    return records


def _comparison_collections(key, value):
    """Return indexed collections; reject ambiguous legacy shapes, not bytes."""
    if key in _COMPARISON_PROFILE_SETS:
        return {"records": _comparison_index(value, _comparison_profile, _comparison_profile)}
    if key in _COMPARISON_PROFILE_MAPS:
        return {"records": _comparison_index(value.items(), lambda row:_comparison_profile(row[0]), lambda row:row[1])}
    if key == "ig_v69_profile_history":
        return {"records": {user:_recovery_bytes(row) for user,row in _history_records(value).items()}}
    if key == "ig_v47_pending_requests":
        return {"records": _comparison_index(value, lambda row:_comparison_profile(row["username"]))}
    if key in ("ig_v39_action_log", RECOVERY_AUDIT, RECOVERY_SNAPSHOTS):
        def identity(row):
            ident = row["id"]
            if not isinstance(ident,str) or not ident.strip():
                raise ValueError("Unrecognized evidence identity.")
            return ident
        return {"records": _comparison_index(value, identity)}
    if key == RECOVERY_COUNTS:
        latest, history = _counts_records(value)
        return {"latest": {user:_recovery_bytes(row) for user,(row,_) in latest.items()}, "history":history}
    # Archived Focus is deliberately not decoded into actionable profiles.
    return None


def _compare_recovery_ledgers(current, saved):
    rows = []
    for key in sorted(set(current) | set(saved)):
        current_present, saved_present = key in current, key in saved
        base = {"ledger":key, "current_present":current_present,"saved_present":saved_present}
        try:
            live = _comparison_collections(key,current[key]) if current_present else None
            prior = _comparison_collections(key,saved[key]) if saved_present else None
        except (ValueError, TypeError, KeyError, AttributeError):
            rows.append({**base,"part":"opaque","mode":"unrecognized"})
            continue
        if live is None and prior is None:
            rows.append({**base,"part":"opaque","mode":"archive-only"})
            continue
        profile_examples = key in (_COMPARISON_PROFILE_SETS | _COMPARISON_PROFILE_MAPS |
                                  {"ig_v69_profile_history","ig_v47_pending_requests"})
        for part in sorted(set(live or {}) | set(prior or {})):
            now, old = (live or {}).get(part,{}), (prior or {}).get(part,{})
            current_only, saved_only = set(now)-set(old), set(old)-set(now)
            changed = {ident for ident in set(now)&set(old) if now[ident]!=old[ident]}
            same = len(now)-len(current_only)-len(changed)
            examples = {}
            if profile_examples or key == RECOVERY_COUNTS and part == "latest":
                # Only validated profile names; no opaque audit IDs, dates,
                # record bodies or arbitrary legacy strings enter the report.
                examples = {name:sorted(ids)[:_COMPARISON_EXAMPLES] for name,ids in
                            (("current_only",current_only),("saved_only",saved_only),("changed",changed))}
            rows.append({**base,"part":part,"mode":"indexed","same":same,
                         "current_only":len(current_only),"saved_only":len(saved_only),
                         "changed":len(changed),"examples":examples})
    return rows


def _read_recovery(path, scope=None, *, expected_name=None):
    fingerprint = _source_fingerprint(path)
    if fingerprint[2] > RECOVERY_DOCUMENT_LIMIT:
        raise ValueError("Invalid recovery file.")
    try:
        # Bound the actual read as well as the preflight stat; the file may
        # have changed after stat. Never parse a growing/oversized document.
        with path.open("rb") as stream:
            raw = stream.read(RECOVERY_DOCUMENT_LIMIT + 1)
        if len(raw) > RECOVERY_DOCUMENT_LIMIT:
            raise ValueError("Recovery document exceeds supported size.")
        doc = json.loads(raw, object_pairs_hook=_unique_json)
        identity = _recovery_scope(**doc["scope"])
        _validate_recovery_doc(doc, scope if scope is not None else identity)
        # Staged bytes must satisfy the eventual generation identity too.
        if (path.name if expected_name is None else expected_name) != f"generation-{doc['created']}-{doc['digest']}.json":
            raise ValueError("Recovery checksum mismatch.")
        if _source_fingerprint(path) != fingerprint:
            raise ValueError("Recovery changed during verification.")
        return doc
    except (TypeError, KeyError, AttributeError, RecursionError, ValueError) as exc:
        raise ValueError("Recovery is unreadable or corrupt; original preserved.") from exc


# Fixed recovery projections, never arbitrary client keys.
# Review metadata and companion sets stay together. Selective restore
# excludes old pending lists, Seen cycles, snoozes and active Focus.
RESTORE_MODES = {"audit-only": (RECOVERY_AUDIT,),
                 "snapshots-only": (RECOVERY_SNAPSHOTS,),
                 "counts-only": (RECOVERY_COUNTS,),
                 "protected-only": ("ig_v13_protected",),
                 "review-decisions-only": ("ig_v13_protected", "ig_v13_done", "ig_v15_review_meta"),
                 "pending-review-only": ("ig_v47_pending_opened", "ig_v50_pending_review_meta"),
                 "profile-history-only": ("ig_v69_profile_history",)}
ORDINARY_RESTORE_MODES = {"protected-only", "review-decisions-only", "pending-review-only", "profile-history-only"}


def _restore_mode_values(values, mode):
    if mode == "full":
        return values
    if not isinstance(mode, str) or mode not in RESTORE_MODES:
        raise ValueError("Unsupported recovery restore mode.")
    keys = RESTORE_MODES[mode]
    if not all(key in values for key in keys):
        raise ValueError("Selected recovery scope has incomplete saved ledgers.")
    target = {key:values[key] for key in keys}
    parsed = _recovery_values(target)
    evidence = ({key:parsed[key] for key in keys if key != "ig_v13_protected"}
                if mode == "review-decisions-only" else parsed)
    if not _recovery_has_evidence(evidence):
        raise ValueError("Selected recovery scope has no saved evidence.")
    return target


def _read_restore_state(path, workspace, scope=None):
    """Read the bounded, scope-bound intent/idle marker. Never repair corrupt bytes."""
    try:
        fingerprint = _source_fingerprint(path)
    except FileNotFoundError:
        return None
    if fingerprint[2] > 4096:
        raise ValueError("Invalid restore intent; preserve it for inspection.")
    # Bound the actual read too: a file can grow after the stat check.
    try:
        with path.open("rb") as stream:
            raw = stream.read(4097)
        if len(raw) > 4096:
            raise ValueError("Oversized restore intent.")
        doc = json.loads(raw, object_pairs_hook=_unique_json)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise ValueError("Invalid restore intent; preserve it for inspection.") from exc
    if not isinstance(doc, dict) or type(doc.get("schema")) is not int:
        raise ValueError("Invalid restore intent; preserve it for inspection.")
    try:
        actual_scope = _recovery_scope(doc["scope"]["owner"], doc["scope"]["account"])
        if actual_scope != doc["scope"] or (scope is not None and actual_scope != scope):
            raise ValueError("Wrong recovery scope.")
        schema = doc["schema"]
        generation = doc["generation"]
        valid_generation = isinstance(generation, str) and re.fullmatch(r"[0-9a-f]{64}", generation)
        valid_mode = isinstance(doc.get("mode"), str) and doc["mode"] in RESTORE_MODES
        if schema == 1:
            valid = set(doc) == {"schema", "scope", "generation"} and valid_generation
        elif schema == 2:
            valid = set(doc) == {"schema", "scope", "generation", "mode"} and valid_generation and valid_mode
        elif schema == 3:
            valid = (set(doc) == {"schema", "scope", "workspace", "generation", "mode", "revision"}
                     and doc["workspace"] == workspace
                     and isinstance(doc["revision"], str) and re.fullmatch(r"[0-9a-f]{64}", doc["revision"])
                     and ((generation is None and doc["mode"] is None)
                          or (valid_generation and (doc["mode"] == "full" or valid_mode))))
        else:
            valid = False
        if not valid or _source_fingerprint(path) != fingerprint:
            raise ValueError("Invalid restore state.")
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Invalid restore intent; preserve it for inspection.") from exc
    return doc


class WorkspaceRecovery:
    """Verified local generations, scoped by Windows slot and existing UI identity.

    The launcher holds its single-slot mutex. This lock serializes requests
    inside that slot; this is not a separate authentication provider.
    """
    def __init__(self, home, workspace="primary"):
        if workspace not in ("primary", "secondary"):
            raise ValueError("Invalid Windows workspace.")
        self.home = Path(home)
        self.workspace = workspace
        self.lock = threading.RLock()

    def _directory(self, scope, create=False):
        directory = self.home
        for part in ("recovery", self.workspace, hashlib.sha256(_recovery_bytes(scope)).hexdigest()):
            if not _directory_available(directory):
                if not create:
                    return None
                directory.mkdir(parents=True, exist_ok=True)
                _directory_available(directory)
            directory = directory / part
        if not _directory_available(directory):
            if not create:
                return None
            directory.mkdir(exist_ok=True)
            _directory_available(directory)
        return directory

    def _generations(self, scope):
        directory = self._directory(scope)
        if directory is None:
            return []
        return _scoped_generation_paths(directory)


    def _state(self, scope):
        directory = self._directory(scope)
        return None if directory is None else _read_restore_state(directory / "restore-intent.json", self.workspace, scope)

    def _intent(self, scope):
        state = self._state(scope)
        return state if state and state["generation"] is not None else None

    def _revision(self, scope, state):
        if state and state["schema"] == 3:
            return state["revision"]
        # Legacy intents and untouched scopes are readable but tokenless writes
        # are not permitted. A fresh observation is required before migration.
        return hashlib.sha256(_recovery_bytes({"scope":scope, "workspace":self.workspace, "legacy":state})).hexdigest()

    def _write_state(self, scope, generation, mode, expected, *, expected_generation=None):
        directory = self._directory(scope, create=True)
        target = directory / "restore-intent.json"
        doc = {"schema":3, "scope":scope, "workspace":self.workspace,
               "generation":generation, "mode":mode, "revision":secrets.token_hex(32)}
        fd, name = tempfile.mkstemp(prefix=".restore-intent-", suffix=".partial", dir=directory)
        temp = Path(name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(_recovery_bytes(doc))
                stream.flush()
                os.fsync(stream.fileno())
            # Validate actual staged bytes before replacing the previous intent.
            fingerprint = _source_fingerprint(temp)
            if _read_restore_state(temp, self.workspace, scope) != doc:
                raise ValueError("Staged restore state readback failed.")
            # The observed intent and selected generation must still belong
            # to the same restore transaction after staging. Abandon remains
            # possible even when the pending generation is missing.
            if expected_generation is not None:
                current = self.preview(scope["owner"], scope["account"])
                if current["generation"] != expected_generation:
                    raise ValueError("Recovery generation changed; preview again.")
            if self._state(scope) != expected:
                raise ValueError("Restore state changed; preview again.")
            if _source_fingerprint(temp) != fingerprint:
                raise ValueError("Staged restore state changed before publication.")
            os.replace(temp, target)
            if self._state(scope) != doc:
                raise ValueError("Restore state readback failed.")
        finally:
            temp.unlink(missing_ok=True)
        return doc

    def begin_restore(self, owner, account, generation, mode="full", *, revision=None):
        scope = _recovery_scope(owner, account)
        with self.lock:
            state = self._state(scope)
            if revision != self._revision(scope, state):
                raise ValueError("Restore revision changed; preview again.")
            current = self.preview(owner, account)["generation"]
            if not current or current["digest"] != generation:
                raise ValueError("Recovery changed; preview again.")
            _restore_mode_values(current["values"], mode)
            if state and state["generation"] is not None:
                if state["generation"] != generation or state.get("mode","full") != mode:
                    raise ValueError("Another restore mode is pending; resume that mode or explicitly abandon.")
            # Every explicitly confirmed resume takes a fresh revision.
            # Two renderers observing the same active intent cannot share
            # ownership of the next write/rollback/terminal receipt. This
            # does not cancel an IndexedDB transaction already in flight.
            active = self._write_state(scope, generation, mode, state,
                                       expected_generation=current)
            return {"generation":generation, "pending":True, "mode":mode, "revision":active["revision"]}

    def finish_restore(self, owner, account, generation, values, audit_ids, snapshot_ids=None, counts_receipt=None, durable_readback=None, mode="full", *, revision=None):
        scope = _recovery_scope(owner, account)
        with self.lock:
            intent = self._intent(scope)
            current = self.preview(owner, account)["generation"]
            if (not intent or revision != self._revision(scope, intent)
                    or intent["generation"] != generation or intent.get("mode","full") != mode
                    or not current or current["digest"] != generation):
                raise ValueError("Restore intent, mode or revision changed; preview again.")
            target = _restore_mode_values(current["values"], mode)
            expected = {k:v for k,v in target.items() if k not in (RECOVERY_FOCUS, RECOVERY_AUDIT, RECOVERY_SNAPSHOTS, RECOVERY_COUNTS)}
            if (not isinstance(values, dict)
                    or set(values) != set(expected)
                    or any(values.get(k) != v for k,v in expected.items())):
                raise ValueError("Browser recovery readback incomplete or outside selected scope.")
            if mode in ORDINARY_RESTORE_MODES and (audit_ids != [] or snapshot_ids not in (None, [])
                    or counts_receipt is not None):
                raise ValueError("Unexpected durable receipt for ordinary recovery scope.")
            if RECOVERY_AUDIT in target:
                ids = _audit_ids(json.loads(target[RECOVERY_AUDIT]))
                if not isinstance(audit_ids, list) or any(not isinstance(x, str) for x in audit_ids) or not ids <= set(audit_ids):
                    raise ValueError("Audit recovery readback incomplete.")
            if RECOVERY_SNAPSHOTS in target:
                ids = set(_snapshot_records(json.loads(target[RECOVERY_SNAPSHOTS])))
                if not isinstance(snapshot_ids, list) or any(not isinstance(x, str) for x in snapshot_ids) or not ids <= set(snapshot_ids):
                    raise ValueError("Snapshot recovery readback incomplete.")
            if RECOVERY_COUNTS in target:
                latest, history = _counts_records(json.loads(target[RECOVERY_COUNTS]))
                if (not isinstance(counts_receipt, dict) or not isinstance(counts_receipt.get("latest"), list)
                        or not isinstance(counts_receipt.get("history"), list)
                        or any(not isinstance(v, str) for v in counts_receipt["latest"])
                        or any(not isinstance(v, list) or len(v) != 4 or any(not isinstance(x, str) for x in v) for v in counts_receipt["history"])
                        or not set(latest) <= set(counts_receipt["latest"])
                        or not set(history) <= {tuple(v) for v in counts_receipt["history"]}):
                    raise ValueError("Profile Counts recovery readback incomplete.")
            _verify_durable_readback(target, durable_readback)
            # This is the UI's verified readback, not independent access to
            # Chrome storage. Keep every recovery generation unchanged.
            self._write_state(scope, None, None, intent, expected_generation=current)
            return {"generation": generation, "pending": False, "mode":mode, "revision":revision}

    def abandon_restore(self, owner, account, generation, confirmation, mode="full", *, revision=None):
        scope = _recovery_scope(owner, account)
        with self.lock:
            intent = self._intent(scope)
            if (confirmation != "abandon_restore_intent" or not intent
                    or revision != self._revision(scope, intent) or intent["generation"] != generation
                    or intent.get("mode","full") != mode):
                raise ValueError("Explicit confirmation of the current restore intent, mode and revision required.")
            self._write_state(scope, None, None, intent)
            return {"generation": generation, "pending": False, "mode":mode, "revision":revision}


    def preview(self, owner, account):
        scope = _recovery_scope(owner, account)
        with self.lock:
            state = self._state(scope)
            pending = state["generation"] if state else None
            mode = state.get("mode","full") if pending else None
            revision = self._revision(scope, state)
            corrupt = 0
            for path in self._generations(scope):
                try:
                    doc = _read_recovery(path, scope)
                except (OSError, ValueError):
                    corrupt += 1
                    continue
                if pending and pending != doc["digest"]:
                    # Never substitute another generation for an interrupted
                    # restore. Return the verified intent identity so the UI
                    # can offer its existing explicit abandon action.
                    return {"generation": None, "corrupt_newer": corrupt,
                            "restore_pending": pending, "restore_mode":mode, "restore_revision":revision, "restore_blocked": True}
                return {"generation": doc, "corrupt_newer": corrupt, "restore_pending": pending, "restore_mode":mode, "restore_revision":revision}
            if pending:
                return {"generation": None, "corrupt_newer": corrupt,
                        "restore_pending": pending, "restore_mode":mode, "restore_revision":revision, "restore_blocked": True}
            return {"generation": None, "corrupt_newer": corrupt, "restore_pending": None, "restore_mode":None, "restore_revision":revision}


    def list_generations(self, owner, account):
        """Read-only inventory of the existing scoped generations.
        Do not trust filenames as evidence; each entry is checked again.
        Corruption remains visible even when the latest valid preview works.
        """
        scope = _recovery_scope(owner, account)
        with self.lock:
            paths = self._generations(scope)
            entries = []
            for path in paths:
                try:
                    doc = _read_recovery(path, scope)
                    entries.append({"created":doc["created"], "digest":doc["digest"],
                                    "status":"verified", "ledgers":len(doc["values"])})
                except (OSError, ValueError):
                    entries.append({"created":path.name.split("-")[1],
                                    "digest":None, "status":"unreadable", "ledgers":None})
            return {"entries":entries}

    def export_generation(self, owner, account, generation):
        """Export one verified historical generation, never adopt or restore it."""
        scope = _recovery_scope(owner, account)
        if not isinstance(generation, str) or not re.fullmatch(r"[0-9a-f]{64}", generation):
            raise ValueError("Invalid historical recovery identifier.")
        with self.lock:
            paths = self._generations(scope)
            matches = [p for p in paths if p.name.endswith("-" + generation + ".json")]
            if len(matches) != 1:
                raise ValueError("Historical recovery no longer available; refresh inventory.")
            doc = _read_recovery(matches[0], scope)
            if doc["digest"] != generation:
                raise ValueError("Historical recovery changed.")
            return {"generation":doc}

    def capture_status(self, owner, account):
        """Compact, verified CAS input for automatic capture, not a restore."""
        result = self.preview(owner, account)
        doc = result["generation"]
        if doc is not None:
            # Only archived Focus is needed when the active batch disappeared.
            # All other ledgers stay on disk until an explicit preview.
            result["generation"] = {
                "digest": doc["digest"], "created": doc["created"],
                "values": {RECOVERY_FOCUS: doc["values"][RECOVERY_FOCUS]}
                          if RECOVERY_FOCUS in doc["values"] else {},
                "has_counts": RECOVERY_COUNTS in doc["values"],
            }
        return result

    def export_live(self, owner, account, values):
        """Validate a portable copy of current browser evidence without adoption.

        This deliberately does not consult or modify the generation directory.
        Conflicting, corrupt or interrupted native recovery must not prevent
        the owner from preserving a separate copy of valid live evidence.
        Same schema/scope/digest as saved generations; checksum is integrity,
        not independent verification of browser storage or authentication.
        """
        scope = _recovery_scope(owner, account)
        parsed = _recovery_values(values)
        _validate_recovery_ingress(parsed)
        if not _recovery_has_evidence(parsed):
            raise ValueError("No current evidence to export.")
        created = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M%S%f")
        doc = {"schema":1, "scope":scope, "created":created, "values":values.copy()}
        doc["digest"] = hashlib.sha256(_recovery_bytes(doc)).hexdigest()
        if len(_recovery_bytes(doc)) > RECOVERY_DOCUMENT_LIMIT:
            raise ValueError("Recovery document exceeds supported size.")
        return {"generation":doc}

    def compare_live(self, owner, account, values, generation):
        """Compare current evidence with one verified existing generation.

        No filesystem or browser mutation, no selection of a substitute if
        the chosen generation rotated or became unreadable. Empty current
        storage is meaningful here, unlike capture/export.
        """
        scope = _recovery_scope(owner, account)
        current = {} if isinstance(values,dict) and not values else _recovery_values(values)
        with self.lock:
            saved_doc = self.export_generation(owner, account, generation)["generation"]
            saved = _recovery_values(saved_doc["values"])
            return {"schema":1,"scope":scope,"saved_digest":saved_doc["digest"],
                    "rows":_compare_recovery_ledgers(current,saved)}

    def inspect_import(self, owner, account, raw):
        """Read-only external round-trip. A checksum is integrity, not authentication."""
        scope = _recovery_scope(owner, account)
        doc = _import_recovery(raw, scope)
        with self.lock:
            local = self.preview(owner, account)
            previous = local["generation"]
            if local["restore_pending"] or local["corrupt_newer"] or (previous and previous["values"] != doc["values"]):
                raise ValueError("Existing native recovery differs; keep both exports for reconciliation.")
            return {"generation": doc, "local_digest": previous["digest"] if previous else None,
                    "restore_revision":local["restore_revision"]}

    def adopt_import(self, owner, account, raw, expected, *, revision=None):
        with self.lock:
            checked = self.inspect_import(owner, account, raw)
            if checked["local_digest"] != expected or checked["restore_revision"] != revision:
                raise ValueError("Recovery changed; preview the file again.")
            return self.capture(owner, account, checked["generation"]["values"], expected)


    def capture_observed(self, owner, account, values, expected, *, revision=None):
        """Renderer capture admission shares the restore lifecycle CAS.

        The digest alone cannot detect begin/finish/abandon with no generation
        rotation. Require the exact observed revision under the same lock as
        the actual capture, not a separate bridge-side check.
        """
        scope = _recovery_scope(owner, account)
        with self.lock:
            if revision != self._revision(scope, self._state(scope)):
                raise ValueError("Recovery revision changed; collect fresh evidence.")
            receipt = self.capture(owner, account, values, expected)
            return {**receipt, "scope": scope, "revision": revision,
                    "expected": expected}

    def capture(self, owner, account, values, expected):
        scope = _recovery_scope(owner, account)
        parsed = _recovery_values(values)
        if not _recovery_has_evidence(parsed):
            raise ValueError("Empty recovery cannot replace saved decisions.")
        with self.lock:
            current = self.preview(owner, account)
            previous = current["generation"]
            if current["restore_pending"]:
                raise ValueError("Finish or abandon the pending restore before capturing.")
            if current["corrupt_newer"]:
                raise ValueError("Newer recovery is corrupt; inspect before saving.")
            if expected != (previous["digest"] if previous else None):
                raise ValueError("Recovery changed; refresh before saving.")
            old = _recovery_values(previous["values"]) if previous else {}
            _validate_recovery_ingress(parsed, old)
            if previous:
                if not set(old) <= set(parsed) or any(v and not parsed[k] for k,v in old.items()):
                    raise ValueError("Recovery would discard a populated ledger; inspect saved data first.")
                # A non-empty partial reimport/cloud pull is not evidence
                # that older decisions were intentionally removed. Freeze
                # automatic rotation on loss of any durable decision identity.
                for key in ("ig_v13_protected", "ig_v13_done", "ig_v15_review_meta",
                            "ig_v50_pending_review_meta", "ig_v69_profile_history"):
                    if key not in old:
                        continue
                    if key == "ig_v69_profile_history":
                        old_keys = set(_history_records(old[key]))
                        new_keys = set(_history_records(parsed[key]))
                    else:
                        old_keys = set(old[key]) if isinstance(old[key], dict) else {_recovery_bytes(v) for v in old[key]}
                        new_keys = set(parsed[key]) if isinstance(parsed[key], dict) else {_recovery_bytes(v) for v in parsed[key]}
                    if not old_keys <= new_keys:
                        raise ValueError("Recovery would remove saved decision identities; export and reconcile first.")
                    if key == "ig_v69_profile_history":
                        _protect_profile_history(_history_records(old[key]), _history_records(parsed[key]))
                    elif key in ("ig_v15_review_meta", "ig_v50_pending_review_meta"):
                        _protect_review_metadata(old[key], parsed[key],
                                                 pending=key == "ig_v50_pending_review_meta")
                if RECOVERY_AUDIT in old:
                    prior_audit = {r["id"]: _recovery_bytes(r) for r in old[RECOVERY_AUDIT]}
                    current_audit = {r["id"]: _recovery_bytes(r) for r in parsed[RECOVERY_AUDIT]}
                    if any(current_audit.get(k) != v for k,v in prior_audit.items()):
                        raise ValueError("Recovery would discard or change audit evidence.")
                if RECOVERY_SNAPSHOTS in old:
                    _protect_snapshot_history(old[RECOVERY_SNAPSHOTS], parsed[RECOVERY_SNAPSHOTS])
                if RECOVERY_COUNTS in old:
                    _protect_counts(old[RECOVERY_COUNTS], parsed[RECOVERY_COUNTS])
                if previous["values"] == values:
                    return {"digest": previous["digest"], "created": previous["created"], "unchanged": True}
            directory = self._directory(scope, create=True)
            # Bind the verified inventory to the same observation used for
            # ingress and retention. A second writer or external disk change
            # during staging must not publish a stale generation or prune
            # evidence that was never part of the admitted inventory.
            paths = self._generations(scope)
            inventory = {}
            for path in paths:
                fingerprint = _source_fingerprint(path)
                _read_recovery(path, scope)
                if _source_fingerprint(path) != fingerprint:
                    raise ValueError("Recovery inventory changed; refresh before saving.")
                inventory[path] = fingerprint

            def assert_inventory():
                if (self._generations(scope) != paths
                        or any(_source_fingerprint(path) != mark for path, mark in inventory.items())):
                    raise ValueError("Recovery inventory changed; refresh before saving.")

            if self.preview(owner, account) != current:
                raise ValueError("Recovery observation changed; refresh before saving.")
            assert_inventory()
            created = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M%S%f")
            if previous and created <= previous["created"]:
                raise ValueError("System clock moved backwards; recovery preserved.")
            doc = {"schema": 1, "scope": scope, "created": created, "values": values}
            digest = hashlib.sha256(_recovery_bytes(doc)).hexdigest()
            doc["digest"] = digest
            target = directory / f"generation-{created}-{digest}.json"
            fd, temp_name = tempfile.mkstemp(prefix=".generation-", suffix=".partial", dir=directory)
            temp = Path(temp_name)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(_recovery_bytes(doc))
                    stream.flush()
                    os.fsync(stream.fileno())
                # A corrupt newest file would fence future capture. Verify
                # the staged file using the canonical reader before promotion.
                fingerprint = _source_fingerprint(temp)
                if _read_recovery(temp, scope, expected_name=target.name) != doc:
                    raise ValueError("Staged recovery readback failed.")
                if self.preview(owner, account) != current:
                    raise ValueError("Recovery observation changed; refresh before saving.")
                assert_inventory()
                if target.exists():
                    raise ValueError("Recovery generation already exists.")
                if _source_fingerprint(temp) != fingerprint:
                    raise ValueError("Staged recovery changed before publication.")
                _publish_new_file(temp, target)
                published = _source_fingerprint(target)
                if _read_recovery(target, scope) != doc:
                    raise ValueError("Published recovery readback failed; originals retained.")
            finally:
                temp.unlink(missing_ok=True)
            # A competing restore may have observed the new generation.
            # Do not prune any prior evidence under its newer revision.
            expected_paths = [target, *paths]
            def assert_retention_authority():
                if (self._generations(scope) != expected_paths
                        or self._revision(scope, self._state(scope)) != current["restore_revision"]
                        or _source_fingerprint(target) != published
                        or any(_source_fingerprint(path) != inventory[path]
                               for path in expected_paths if path != target)):
                    raise ValueError("Recovery observation changed after publication; originals retained.")
            assert_retention_authority()
            for obsolete in paths[RECOVERY_RETAIN - 1:]:
                _read_recovery(obsolete, scope)
                assert_retention_authority()
                obsolete.unlink()
                expected_paths.remove(obsolete)
            return {"digest": digest, "created": created, "unchanged": False}



class WindowsUpdater:
    """Thread-safe update manager exposed ONLY via session-token loopback."""
    def __init__(self, current: str, app_home: Path, robot_results: Path, *, workspace="primary",
                 reserve_install_windows=None):
        numeric_version("v"+current)
        self.current = current
        self.app_home = Path(app_home)
        self.robot_results = Path(robot_results)
        self.recovery = WorkspaceRecovery(self.app_home, workspace)
        self.lock = threading.RLock()
        self.cancel = threading.Event()
        self.worker = None
        self.candidate = None
        self.expected_sha = None
        self.downloaded = None
        self.installer_process = None
        self.reserve_install_windows = reserve_install_windows
        self.install_windows_release = None
        self.state = {"status":"idle","current":current,"latest":None,
                      "progress":0,"message":"Updates have not been checked yet.",
                      "release_url":None,"notes":""}

    def snapshot(self):
        with self.lock:
            if self.state["status"] == "installer_started" and self.installer_process is not None:
                try:
                    code = self.installer_process.poll()
                except OSError:
                    code = None
                if type(code) is int:
                    self.installer_process = None
                    if self.install_windows_release is not None:
                        release, self.install_windows_release = self.install_windows_release, None
                        release()
                    self._set(status="installer_exited",
                              message=f"Setup launcher exited (code {code}). Restart Insta Cleaner to verify the installed version; installation is not confirmed.")
            return dict(self.state)

    def _watch_installer_exit(self, process):
        # A closed Updates dialog must not strand the other window slots.
        # On wait failure, leave admission fenced until a later valid poll.
        try:
            process.wait()
        except (OSError, ValueError):
            return
        with self.lock:
            if self.installer_process is process:
                self.snapshot()

    def _set(self, **fields):
        with self.lock:
            self.state.update(fields)

    def _start(self, name, target):
        with self.lock:
            if self.worker and self.worker.is_alive():
                raise ValueError("Another updater operation is still running.")
            self.snapshot()  # A completed/cancelled Setup launcher must not permanently lock updates.
            if self.state["status"] in ("preparing_install", "installer_started"):
                raise ValueError("Finish the current Windows Setup operation first.")
            self.cancel.clear()
            previous = dict(self.state)
            self._set(status=name,message=name.replace("_"," ").capitalize(),progress=0)
            try:
                self.worker = threading.Thread(target=target, daemon=True)
                self.worker.start()
            except Exception:
                self.worker = None
                self.state = previous
                raise
        return self.snapshot()

    def check(self):
        return self._start("checking", self._check)

    def _check(self):
        try:
            release = json.loads(_fetch_text(RELEASE_API), object_pairs_hook=_unique_json)
            info = release_setup(release, self.current)
            if info is None:
                with self.lock:
                    self.candidate = self.expected_sha = self.downloaded = None
                    self._set(status="up_to_date",latest=release.get("tag_name"),
                              message="No newer verified Windows Setup is published.",
                              progress=100,release_url=None,notes="")
                return
            expected = parse_sums(_fetch_text(info["sums_url"]), info["name"])
            if info["asset_digest"] is not None and info["asset_digest"] != expected:
                raise ValueError("Official Setup asset digest disagrees with release checksums.")
            with self.lock:
                self.candidate,self.expected_sha,self.downloaded = info, expected, None
                self._set(status="update_available",latest=info["tag"],
                          message="A newer Windows Setup is available. Download requires your approval.",
                          release_url=info["release_url"],notes=info["notes"],progress=0)
        except Exception as exc:
            with self.lock:
                self.candidate = self.expected_sha = self.downloaded = None
                self._set(status="unavailable", latest=None, release_url=None, notes="",
                          progress=0, message="Could not verify official update. Check your connection and retry.")

    def download(self):
        with self.lock:
            if self.state["status"] != "update_available" or not self.candidate or not self.expected_sha:
                raise ValueError("Check for a verified newer Windows Setup before downloading.")
            return self._start("downloading", self._download)

    def _download(self):
        with self.lock:
            info = dict(self.candidate)
            digest = self.expected_sha
            self.downloaded = None
        pending = None
        try:
            target_dir = self.app_home / "updates"
            target_dir.mkdir(parents=True, exist_ok=True)
            # Two Windows processes must never write/unlink each other's partial
            # download. Content-addressed final paths also isolate changed feeds.
            verified_dir = target_dir / digest
            verified_dir.mkdir(exist_ok=True)
            destination = verified_dir / info["name"]
            fd, temp_name = tempfile.mkstemp(prefix=".setup-", suffix=".partial", dir=target_dir)
            pending = Path(temp_name)
            h = hashlib.sha256()
            received = 0
            with os.fdopen(fd, "wb") as file:
                with urlopen(_request(info["download_url"]),timeout=45) as response:
                    if not _allowed_redirect(response):
                        raise ValueError("Setup download redirected outside GitHub.")
                    while chunk := response.read(1024*1024):
                        if self.cancel.is_set():
                            raise InterruptedError("Download cancelled by owner.")
                        received += len(chunk)
                        if received > MAX_SETUP_BYTES or received > info["size"]:
                            raise ValueError("Setup exceeded its declared release size.")
                        h.update(chunk)
                        file.write(chunk)
                        self._set(progress=int(100*received/info["size"]))
                file.flush()
                os.fsync(file.fileno())
            with self.lock:
                # Cancellation at EOF or during fsync must still win over publish.
                if self.cancel.is_set():
                    raise InterruptedError("Download cancelled by owner.")
                if received != info["size"] or h.hexdigest() != digest:
                    raise ValueError("Downloaded Setup size or SHA-256 does not match the official release.")
                if not destination.is_file() or _sha256(destination) != digest:
                    os.replace(pending, destination)
                self.downloaded = destination
                self._set(status="ready_to_install",message="Verified Setup downloaded. Installation needs your confirmation.",progress=100)
        except InterruptedError:
            self._set(status="postponed",message="Download cancelled; no installer launched.")
        except Exception:
            self._set(status="error",message="Update download failed. Check connectivity and available disk space, then retry.")
        finally:
            if pending is not None:
                try:
                    pending.unlink(missing_ok=True)
                except OSError:
                    # A locked incomplete file is never a verified installer.
                    pass

    def cancel_download(self):
        with self.lock:
            if self.state["status"] == "downloading":
                self.cancel.set()
            return self.snapshot()

    def install(self):
        with self.lock:
            if self.worker and self.worker.is_alive():
                raise ValueError("Wait for the update download to finish.")
            if self.state["status"] != "ready_to_install" or not self.downloaded or not self.expected_sha:
                raise ValueError("There is no downloaded, verified Setup ready to install.")
            installer,expected = self.downloaded,self.expected_sha
            previous = dict(self.state)
            self._set(status="preparing_install", message="Verifying Setup and creating a local restore point.")
        release_windows = None
        try:
            if not running_on_windows():
                raise RuntimeError("Windows Setup can only be launched on Windows.")
            if _sha256(installer) != expected:
                raise ValueError("The downloaded Setup changed after verification; installation was blocked.")
            if self.reserve_install_windows is not None:
                release_windows = self.reserve_install_windows()
                if not callable(release_windows):
                    raise ValueError("Windows update admission unavailable.")
            receipt = _create_restore_point(self.app_home/"backups", self.app_home, self.robot_results, self.current)
            backup = receipt.path
            # The final admission still uses the independent source receipt,
            # not a manifest that could have been replaced with the archive.
            receipt.verify(self.app_home, self.robot_results)
            # A slow backup must not turn an earlier hash into permission to
            # launch a modified executable. Revalidate immediately before spawn.
            if _sha256(installer) != expected:
                raise ValueError("The downloaded Setup changed after verification; installation was blocked.")
            if _source_fingerprint(backup) != receipt.fingerprint:
                raise ValueError("Published update backup changed; integrity verification failed.")
        except Exception:
            if callable(release_windows):
                release_windows()
            with self.lock:
                self.state = previous
            raise
        try:
            process = subprocess.Popen([str(installer)],close_fds=True)
        except Exception:
            if callable(release_windows):
                release_windows()
            self._set(status="error",message="Could not launch Windows Setup. User data and backup were preserved.")
            raise
        with self.lock:
            self.installer_process = process
            self.install_windows_release = release_windows
            self._set(status="installer_started",
                      message="Windows Setup started. Save work, stop active robots and close all Insta Cleaner Pro windows before continuing in Setup; no installation success is assumed.",
                      notes=f"Local pre-update state backup: {backup.name}")
            if release_windows is not None:
                try:
                    threading.Thread(target=self._watch_installer_exit, args=(process,), daemon=True).start()
                except Exception:
                    # Polling the same process remains the fallback.
                    pass
            return self.snapshot()
