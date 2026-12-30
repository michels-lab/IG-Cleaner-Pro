# Exact v120.97 released history decoder, source blob 821486ff1586ebb454cff16762f3ecef748ab9ba
import re

HISTORY_FIELDS = ("username", "opened", "reopened", "reviewed", "unconfirmed",
                  "snoozed", "lastOpened", "lastReviewed", "lastDecision", "lastSection", "events")


def _history_records(value):
    """Inspect actual profile identities across the existing plain/v2/v3 codecs.

    Do not use envelope keys as profile identities. Reject unknown formats,
    duplicate users and bad dictionary references without rewriting evidence.
    """
    if not isinstance(value, dict):
        raise ValueError("Invalid profile history.")
    version = value.get("__igcHistoryCompact")
    if "__igcHistoryCompact" not in value:
        result = value
    else:
        if type(version) is not int or version not in (2, 3) or not isinstance(value.get("rows"), list):
            raise ValueError("Unknown or malformed profile history codec.")
        dictionary = value.get("dictionary", [])
        if version == 3 and (not isinstance(dictionary, list) or any(not isinstance(pair, list) or len(pair) != 2 for pair in dictionary)):
            raise ValueError("Invalid profile history dictionary.")
        result = {}
        for row in value["rows"]:
            if not isinstance(row, list) or len(row) < 2 or not isinstance(row[0], str) or row[0] in result or type(row[1]) is not int:
                raise ValueError("Duplicate or malformed profile history row.")
            user, mask = row[:2]
            if mask == -1 and len(row) == 3:
                result[user] = row[2]
                continue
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
                        elif ev[0] == 0 and version == 3 and len(ev) == 3 and type(ev[2]) is int and 0 <= ev[2] < len(dictionary):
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



