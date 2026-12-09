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


def browser_fixture(home, manifest, mode):
    """Actual isolated Chrome profiles and file origins from installed binaries.
    No login, no live account actions, no browser/profile reset.
    """
    from playwright.sync_api import sync_playwright
    if mode == "browser-seed":
        if manifest.exists():
            raise RuntimeError("Browser fixture manifest already exists.")
        nonce = uuid.uuid4().hex[:12]
        record = {"scopes": {
            slot: {"username":f"fixture_{slot}_{nonce}", "id":f"migration_{slot}_{nonce}"}
            for slot in ("primary","secondary")}}
    else:
        record = json.loads(manifest.read_text(encoding="utf-8"))
    with sync_playwright() as pw:
        for slot, data in record["scopes"].items():
            origin = home / ("IG-Cleaner-Pro.html" if slot=="primary" else "second-window/IG-Cleaner-Pro.html")
            profile = home / ("workspace-browser" if slot=="primary" else "workspace-browser-secondary")
            assert origin.is_file() and profile.is_dir()
            assert not origin.is_symlink() and not profile.is_symlink()
            ctx = pw.chromium.launch_persistent_context(str(profile),channel="chrome",headless=True,
                    args=["--disable-background-networking","--no-first-run","--no-default-browser-check"],
                    service_workers="block")
            try:
                ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(("file:","data:","blob:")) else route.abort())
                page=ctx.pages[0] if ctx.pages else ctx.new_page()
                page.goto(origin.as_uri(),wait_until="domcontentloaded",timeout=60000)
                page.wait_for_function("typeof window.igcAuditGetEvents==='function' && typeof window.igcAuditMergeRemoteEvents==='function'",timeout=30000)
                if mode=="browser-seed":
                    page.evaluate("""async ({username,id})=>{
                      for(const k of ['ig_v13_protected','ig_v13_done']){
                        const raw=localStorage.getItem(k);
                        if(raw!==null&&JSON.stringify(JSON.parse(raw))!=='[]')throw Error('Unexpected prior browser fixture evidence');
                      }
                      localStorage.setItem('ig_v13_protected',JSON.stringify([username]));
                      localStorage.setItem('ig_v13_done',JSON.stringify([username]));
                      const result=await window.igcAuditMergeRemoteEvents([{id,action:'reviewed',ts:1700000000000,username,
                        deviceId:'fixture_desktop',deviceType:'desktop',deviceLabel:'Fixture',module:'main',decision:'keep'}]);
                      if(result?.ok!==true)throw Error('Published browser audit seed failed');
                    }""",data)
                else:
                    page.wait_for_function("""({username,id})=>
                      JSON.stringify(JSON.parse(localStorage.getItem('ig_v13_protected')||'[]'))===JSON.stringify([username]) &&
                      JSON.stringify(JSON.parse(localStorage.getItem('ig_v13_done')||'[]'))===JSON.stringify([username]) &&
                      window.igcAuditGetEvents().some(row=>row.id===id&&row.username===username)""",arg=data,timeout=30000)
                    other=next(v for k,v in record["scopes"].items() if k!=slot)
                    assert not page.evaluate("(id)=>window.igcAuditGetEvents().some(row=>row.id===id)",other["id"])
            finally:
                ctx.close()
    if mode=="browser-seed":
        manifest.write_text(json.dumps(record),encoding="utf-8")
    else:
        print("PASS: published-artifact browser review/protection and durable audit evidence preserved in both actual Chrome origins.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("seed", "check", "browser-seed", "browser-check"))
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
    if args.mode.startswith("browser-"):
        browser_fixture(home,manifest,args.mode)
        return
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
