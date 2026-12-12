"""Isolated persistent Chrome profiles for each app owner / Instagram account.

Legacy Windows robots historically shared ONE persistent Chrome user-data-dir
while their action WAL was already owner/account-scoped. Changing the selected
workspace could therefore leave Chrome signed in as the preceding Instagram
account. Never copy or move the legacy login cookies to an arbitrary account.
Each scope signs in manually once, retaining its own persistent browser data.

This module only computes a private local path. It never launches Chrome,
reads credentials, changes a relationship or alters the action journal.
"""
from __future__ import annotations

import hashlib
import stat
from pathlib import Path


def private_profile_directory(root, owner, account):
    """Return the original scoped directory, never a redirected cookie store.

    The caller owns the canonical parent. Reject symlinks, Windows junctions,
    other reparse points, non-directories and resolved-path changes in the
    private root or account directory. Missing paths are fine: this function
    never creates, moves, reads or deletes a browser profile.
    """
    root = Path(root)
    digest = hashlib.sha256((owner + "\0" + account).encode("utf-8")).hexdigest()[:32]
    folder = root / digest
    try:
        for candidate in (root, folder):
            try:
                info = candidate.lstat()
            except FileNotFoundError:
                info = None
            if info is not None and (
                    not stat.S_ISDIR(info.st_mode)
                    or getattr(info, "st_file_attributes", 0)
                    & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
                raise ValueError("Private Chrome profile directory is redirected or invalid.")
            if candidate.resolve() != candidate:
                raise ValueError("Private Chrome profile directory is redirected or invalid.")
    except (OSError, RuntimeError) as exc:
        raise ValueError("Cannot safely resolve the private Chrome profile directory.") from exc
    return folder


class ActionChromeProfiles:
    def __init__(self, legacy_session_dir):
        self.legacy_session_dir = Path(legacy_session_dir).resolve()
        self.root = (self.legacy_session_dir.parent /
                     (self.legacy_session_dir.name + "-account-action-chrome-v1"))

    def directory(self, owner, account):
        if (not isinstance(owner, str) or not isinstance(account, str)
                or not owner or not account or len(owner) > 200
                or len(account) > 120
                or any(ord(ch) < 32 for ch in owner + account)):
            raise ValueError("Choose a valid app owner and Instagram workspace.")
        return private_profile_directory(self.root, owner, account)
