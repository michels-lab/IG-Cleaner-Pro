"""Persistent, deterministic visit scheduler for the user-controlled local robot.

Two independent limits apply before opening each profile:
  * rolling count of visits within a time window
  * minimum spacing since the previous visit
Every attempted visit consumes a slot, including unavailable/error/blocked.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import tempfile
from pathlib import Path
import time

MAX_WINDOW_COUNT = 10000
MAX_WINDOW_MINUTES = 1440
MAX_DELAY_SECONDS = 3600
DEFAULT_COUNT = 50
DEFAULT_WINDOW_MINUTES = 60
DEFAULT_DELAY_SECONDS = 72.0


def check_pacing(count, minutes, delay):
    try:
        count_value = int(count)
        minutes_value = int(minutes)
        delay_value = float(delay)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError("Los límites de consulta deben ser números válidos.") from exc
    if isinstance(count, bool) or isinstance(minutes, bool):
        raise ValueError("El tamaño de tanda y los minutos deben ser enteros.")
    if count_value != count or minutes_value != minutes:
        raise ValueError("El tamaño de tanda y los minutos deben ser enteros.")
    if not 1 <= count_value <= MAX_WINDOW_COUNT:
        raise ValueError("Perfiles por ventana: elige de 1 a 10,000.")
    if not 1 <= minutes_value <= MAX_WINDOW_MINUTES:
        raise ValueError("Ventana: elige de 1 a 1,440 minutos.")
    if not math.isfinite(delay_value) or not 0 <= delay_value <= MAX_DELAY_SECONDS:
        raise ValueError("Espera mínima: elige de 0 a 3,600 segundos.")
    return count_value, minutes_value, delay_value


def _from_iso(stamp):
    try:
        dt_value = dt.datetime.fromisoformat(str(stamp).replace("Z", "+00:00"))
        if dt_value.tzinfo is None:
            return None
        return dt_value.timestamp()
    except (TypeError, ValueError, OverflowError):
        return None


def _unique_state_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("Duplicate key in saved pacing evidence.")
        value[key] = item
    return value


def _read_pacing_json(path: Path):
    # Only an actually absent file can be initialized. Do not interpret
    # unreadable or dangling evidence as a new visit budget.
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError("Saved pacing evidence points to a missing file.")
        return None, False
    return json.loads(raw, object_pairs_hook=_unique_state_object), True


def _pacing_token(path: Path):
    try:
        stat = path.stat()
    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError("Saved pacing evidence points to a missing file.")
        return None
    return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)


def _save_pacing_json(path: Path, value, token):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=path.name + ".", suffix=".tmp", delete=False) as out:
            temp = Path(out.name)
            json.dump(value, out, separators=(",", ":"), allow_nan=False)
            out.flush()
            os.fsync(out.fileno())
        if _pacing_token(path) != token:
            raise ValueError("Saved pacing evidence changed during staging; previous state preserved.")
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def history_path(results_file: Path):
    return results_file.with_suffix(results_file.suffix + ".visits.json")


def load_history(file: Path, previous_results=None, now=None):
    """Upgrade existing result files conservatively when no visit log exists."""
    now = time.time() if now is None else now
    try:
        raw, existing_ledger = _read_pacing_json(file)
        if existing_ledger and not isinstance(raw, list):
            raise ValueError("Historial de visitas inválido.")
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        # A damaged file is NOT interpreted as zero history.
        raise ValueError("No se puede leer el historial de pausas. Conserva el archivo y revisa su estado.") from exc
    if not existing_ledger:
        raw = [_from_iso(r.get("checked_at", "")) for r in (previous_results or {}).values()]
    values=[]
    for item in raw:
        if existing_ledger:
            # A syntactically valid JSON array is not necessarily a valid visit
            # ledger. Dropping malformed/future records here silently resets the
            # rate budget, so stop the robot and retain the original bytes.
            if (isinstance(item, bool) or not isinstance(item, (int, float))
                    or not math.isfinite(item) or item <= 0 or item > now + 60):
                raise ValueError(
                    "The saved Profile Counts visit history has invalid or future timestamps. "
                    "The original journal was preserved; resolve the clock/journal issue before restarting."
                )
        if isinstance(item, (int, float)) and not isinstance(item, bool) and math.isfinite(item) and 0 < item <= now + 60:
            if item >= now - MAX_WINDOW_MINUTES * 60:
                values.append(float(item))
    return sorted(values)


def save_history(file: Path, events, *, expected=None, now=None):
    """Record an attempted visit without overwriting a newer saved ledger."""
    now = time.time() if now is None else now
    token = _pacing_token(file)
    current = load_history(file, now=now)
    # Legacy CSV seeding is allowed only when no visit ledger actually exists.
    if token is not None and expected is not None:
        retained = sorted(t for t in expected if t >= now - MAX_WINDOW_MINUTES * 60)
        if current != retained:
            raise ValueError("Saved visit history changed on disk; reload before continuing.")
    if token != _pacing_token(file):
        raise ValueError("Saved visit history changed during read; previous state preserved.")
    if any(isinstance(t, bool) or not isinstance(t, (int, float))
           or not math.isfinite(t) or t <= 0 or t > now + 60 for t in events):
        raise ValueError("Invalid timestamps in proposed visit history.")
    _save_pacing_json(file, events, token)


def wait_required(events, count: int, minutes: int, delay: float, now=None):
    """Seconds until both limits allow the next profile; no network requests."""
    count, minutes, delay = check_pacing(count, minutes, delay)
    now = time.time() if now is None else now
    recent = sorted(t for t in events if now - minutes * 60 <= t <= now + 60)
    wait_gap = max(0.0, max(events, default=-1e30) + delay - now)
    if len(recent) >= count:
        # The oldest of the most recent COUNT events must leave the window.
        wait_window = max(0.0, recent[-count] + minutes * 60 - now + 0.05)
    else:
        wait_window = 0.0
    return max(wait_gap, wait_window)


def finish_visit(file: Path, events, at=None, *, started_at=None):
    """Close a recorded visit even when a next page was prefetched meanwhile.

    A prefetch must already have its own durable visit slot. Without started_at
    retain the historical last-entry behavior for existing callers.
    """
    if not events:
        raise ValueError("No hay una visita activa para finalizar.")
    at = time.time() if at is None else at
    recent = list(events)
    index = len(recent) - 1
    if started_at is not None:
        indexes = [i for i, timestamp in enumerate(recent) if timestamp == started_at]
        if len(indexes) != 1:
            raise ValueError("El registro de visita cambió; no se puede confirmar su pausa.")
        index = indexes[0]
    recent[index] = max(recent[index], at)
    save_history(file, recent, expected=events, now=at)
    return recent


def register_visit(file: Path, events, at=None):
    at = time.time() if at is None else at
    recent = [stamp for stamp in events if stamp > at - MAX_WINDOW_MINUTES * 60]
    recent.append(at)
    save_history(file, recent, expected=events, now=at)
    return recent

def check_batch_rest(every, minutes):
    try:
        every_value = int(every)
        minutes_value = float(minutes)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError("La pausa de tanda debe utilizar números válidos.") from exc
    if (isinstance(every, bool) or every_value != every or
            not math.isfinite(minutes_value)):
        raise ValueError("La pausa de tanda necesita un entero de perfiles y minutos válidos.")
    if every_value == 0 and minutes_value == 0:
        return 0, 0.0
    if not 1 <= every_value <= 10000 or not 0 < minutes_value <= 1440:
        raise ValueError("Pausa de tanda: ambos valores deben ser positivos; perfiles 1–10,000 y minutos hasta 1,440.")
    return every_value, minutes_value


def batch_path(results_file: Path):
    return results_file.with_suffix(results_file.suffix + ".batch.json")


def load_batch_state(path: Path):
    try:
        state, exists = _read_pacing_json(path)
        if not exists:
            return {"count":0,"rest_until":0.0,"every":0,"minutes":0.0}
        if (not isinstance(state, dict) or
                type(state.get("count")) is not int or
                not 0 <= state["count"] <= 10000 or
                isinstance(state.get("rest_until"), bool) or
                not isinstance(state.get("rest_until"), (int, float)) or
                not math.isfinite(state["rest_until"]) or
                state["rest_until"] < 0 or
                type(state.get("every")) is not int or
                isinstance(state.get("minutes"), bool) or
                not isinstance(state.get("minutes"), (int, float)) or
                not math.isfinite(state["minutes"])):
            raise ValueError("Invalid persisted Profile Counts batch-rest state.")
        every, minutes = check_batch_rest(state["every"], state["minutes"])
        if state["count"] > 0 and (not every or state["count"] >= every):
            raise ValueError("Invalid saved batch counter; previous pacing state was preserved.")
        return state
    except (OSError, ValueError, TypeError, KeyError, RecursionError) as exc:
        raise ValueError("El registro local de pausas de tanda está dañado. No se reiniciará automáticamente.") from exc


def save_batch_state(path: Path, state: dict, *, expected=None):
    token = _pacing_token(path)
    current = load_batch_state(path)
    if expected is not None and current != expected:
        raise ValueError("Saved batch rest changed on disk; reload before continuing.")
    if token != _pacing_token(path):
        raise ValueError("Saved batch rest changed during read; previous state preserved.")
    _save_pacing_json(path, state, token)


def batch_wait(state: dict, every: int, minutes: float, now=None):
    if not every:
        return 0.0
    now = time.time() if now is None else now
    return max(0.0, float(state.get("rest_until",0)) - now)


def finish_batch_visit(file: Path, state: dict, every: int, minutes: float, now=None):
    """Counts attempted profiles and schedules a long rest each N profiles.

    The counter survives restarts and does not include passwords/usernames.
    A changed batch size begins a new counter while preserving any active rest.
    """
    every, minutes = check_batch_rest(every, minutes)
    if not every:
        return state
    now = time.time() if now is None else now
    matching = state.get("every") == every and state.get("minutes") == minutes
    count = int(state.get("count", 0)) if matching else 0
    count += 1
    until = float(state.get("rest_until", 0))
    if count >= every:
        count = 0
        until = max(until, now + minutes * 60)
    updated={"count":count,"rest_until":until,"every":every,"minutes":minutes}
    save_batch_state(file, updated, expected=state)
    return updated

