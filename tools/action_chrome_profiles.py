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


def canonical_private_path(root, relative, *, directory=True):
    """Admit an exact private path beneath an already canonical trusted root.

    Reject redirected children, including intermediate directories, NTFS
    junctions/reparse points and unexpected types. A UI file must not have
    another hard-link name. Missing paths are allowed, without creating
    anything. The trusted root itself may have been relocated by its owner;
    callers resolve it once, not each child to an arbitrary new location.
    """
    root, relative = Path(root), Path(relative)
    if (not root.is_absolute() or relative.is_absolute() or relative.drive
            or not relative.parts or ".." in relative.parts):
        raise ValueError("Private workspace path is redirected or invalid.")
    try:
        if root.resolve() != root:
            raise ValueError("Private workspace path is redirected or invalid.")
        candidate = root
        for index, part in enumerate(relative.parts):
            candidate = candidate / part
            expected_directory = directory or index < len(relative.parts) - 1
            try:
                info = candidate.lstat()
            except FileNotFoundError:
                info = None
            if info is not None:
                expected_type = (stat.S_ISDIR(info.st_mode) if expected_directory
                                 else stat.S_ISREG(info.st_mode))
                if (not expected_type
                        or getattr(info, "st_file_attributes", 0)
                        & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
                        or (not expected_directory and info.st_nlink > 1)):
                    raise ValueError("Private workspace path is redirected or invalid.")
            if candidate.resolve() != candidate:
                raise ValueError("Private workspace path is redirected or invalid.")
    except (OSError, RuntimeError) as exc:
        raise ValueError("Cannot safely resolve the private workspace path.") from exc
    return candidate


def private_profile_directory(root, owner, account):
    """Return the original owner/account path; never follow a cookie-store alias."""
    root = Path(root)
    digest = hashlib.sha256((owner + "\0" + account).encode("utf-8")).hexdigest()[:32]
    return canonical_private_path(root.parent, Path(root.name) / digest)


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
