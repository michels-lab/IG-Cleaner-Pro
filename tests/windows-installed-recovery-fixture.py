"""Real native generations through Windows setup/reinstall/uninstall.

Restricted to ephemeral GitHub Actions; random named account scopes.
No real Instagram, browser storage deletion or recovery file deletion.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import windows_updater as wu


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("seed", "check"))
    parser.add_argument("--home", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    args = parser.parse_args()
    if os.environ.get("GITHUB_ACTIONS") != "true" or not os.environ.get("RUNNER_TEMP"):
        raise RuntimeError("Installed recovery fixture requires GitHub Actions.")
    home = args.home.resolve()
    if home != (Path(os.environ["LOCALAPPDATA"]) / "Michels Lab" / "Insta Cleaner Pro").resolve():
        raise RuntimeError("Unexpected installed recovery fixture home.")
    manifest = args.manifest.resolve()
    if not manifest.is_relative_to(Path(os.environ["RUNNER_TEMP"]).resolve()):
        raise RuntimeError("Fixture manifest must remain in runner temporary storage.")
    if args.mode == "seed":
        if manifest.exists():
            raise RuntimeError("Fixture manifest already exists.")
        owner = "u_fixture" + uuid.uuid4().hex + "_17"
        account = "ig_fixture_" + uuid.uuid4().hex
        scopes = {}
        for slot in ("primary", "secondary"):
            store = wu.WorkspaceRecovery(home, slot)
            assert store.preview(owner, account)["generation"] is None
            expected = None
            for n in range(1, 4):
                values = {"ig_v13_protected": json.dumps([f"fixture_{slot}_{i}" for i in range(n)]),
                          "ig_v13_done": json.dumps([f"review_{slot}_{i}" for i in range(n)])}
                expected = store.capture(owner, account, values, expected)["digest"]
            files = {p.relative_to(home).as_posix(): digest(p) for p in store._generations(wu._recovery_scope(owner, account))}
            assert len(files) == 3
            scopes[slot] = {"digest": expected, "values": values, "files": files}
        manifest.write_text(json.dumps({"owner": owner, "account": account, "scopes": scopes}), encoding="utf-8")
    else:
        record = json.loads(manifest.read_text(encoding="utf-8"))
        owner, account = record["owner"], record["account"]
        for slot, expected in record["scopes"].items():
            store = wu.WorkspaceRecovery(home, slot)
            actual = store.preview(owner, account)
            assert actual["corrupt_newer"] == 0 and actual["restore_pending"] is None
            assert actual["generation"]["digest"] == expected["digest"]
            assert actual["generation"]["values"] == expected["values"]
            assert store.preview(owner, "ig_other_fixture")["generation"] is None
            files = {p.relative_to(home).as_posix(): digest(p) for p in store._generations(wu._recovery_scope(owner, account))}
            assert files == expected["files"]
        assert record["scopes"]["primary"]["values"] != record["scopes"]["secondary"]["values"]
        print("PASS: all six verified native recovery generations preserved, slots isolated.")
    # Disposable runner; never delete recovery files here.


if __name__ == "__main__":
    main()
