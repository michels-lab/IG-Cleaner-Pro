"""Real Chromium + native Windows loopback recovery; synthetic profiles only.

Uses the exact prepared native HTML artifact, real localStorage/IndexedDB and
actual WorkspaceRecovery. Blocks all network except the test loopback.
"""
import json
from pathlib import Path
import sys
import tempfile
import threading
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from profile_counts_bridge import Collector, build_server
from windows_updater import WindowsUpdater, RECOVERY_FOCUS, RECOVERY_AUDIT, RECOVERY_SNAPSHOTS, RECOVERY_COUNTS

TOKEN = "synthetic-recovery-capability-1234567890"
OWNER = "signed_out"
ACCOUNT = "legacy"
PROTECTED = "ig_v13_protected"
REVIEWED = "ig_v13_done"
FOCUS = "ig_v68_active_focus_batch"
EVENT = {"id": "fixture_event_1", "action": "reviewed", "ts": 1700000000000,
         "username": "fixture_a", "deviceId": "fixture_desktop", "deviceType": "desktop",
         "deviceLabel": "Fixture", "module": "main", "decision": "keep"}
SNAPSHOT = {"id":"rel_fixture", "savedAt":"2026-12-09T12:00:00Z", "following":[["fixture_a",1]], "followers":[], "pending":[]}
COUNT = {"username":"fixture_a","followers":"42","following":"3","checked_at":"2026-12-09T12:00:00Z","status":"ok","source":"fixture","approximate":False}
COUNTS = {"latest":[COUNT],"history":[COUNT]}
COHORT = {"kind": "main", "openedAt": 1700000000000, "rows": [{"username": "fixture_b", "href": None}]}


def open_page(browser, url, origin):
    ctx = browser.new_context()
    ctx.route("**/*", lambda route: route.continue_()
              if route.request.url.startswith((origin + "/", "file:", "data:", "blob:"))
              else route.abort())
    page = ctx.new_page()
    page.on("dialog", lambda dialog: dialog.accept())
    # No automatic recovery during deterministic manual test. All other
    # app timers, including the robot status reader, run normally.
    page.add_init_script("""(() => {
      const timeout = window.setTimeout.bind(window), interval=window.setInterval.bind(window);
      window.setTimeout=(fn,ms,...args)=>(ms===1500&&String(fn).includes('igcRecoveryStartup')||ms===250&&String(fn).includes('dispatchCaptureHint'))?0:timeout(fn,ms,...args);
      window.setInterval=(fn,ms,...args)=>ms===10000&&String(fn).includes('evidence(collect()')?0:interval(fn,ms,...args);
    })()""")
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_function("window.igcAuditHistoryReady?.()===true && window.igcAutoSwitchGuard?.()===true", timeout=60000)
    page.evaluate("window.showPage('backup')")
    panel = page.locator("#igcWindowsRecoveryPanel")
    assert panel.count() == 1 and panel.locator("[data-status]").count() == 1
    assert page.locator("#igcInstagramCloudStatus").count() == 1, "Keep unrelated cloud status in the fixture"
    panel.locator("[data-save]").wait_for(state="visible")
    return ctx, page


def main():
    source = Path(sys.argv[1]).resolve()
    assert source.is_file(), source
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        updater = WindowsUpdater("120.83", root / "app", root / "robot")
        server = build_server(Collector(root / "robot", root / "chrome"), TOKEN, 0, updater=updater)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f"http://127.0.0.1:{server.server_port}"
        url = source.as_uri() + f"#igc-robot={server.server_port}.{TOKEN}"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
                try:
                    # Timeline reads valid fallback-only history even while
                    # IndexedDB is healthy, without migrating/deleting it.
                    mixed, mixed_page = open_page(browser, url, origin)
                    try:
                        fallback_snapshot = {**SNAPSHOT, "id": "rel_fallback"}
                        fallback_key = "ig_v12025_snapshot_history_fallback"
                        mixed_page.evaluate(
                            """async ({primary, fallback, key})=>{
                                await window.igcWindowsMergeSnapshots([primary]);
                                localStorage.setItem(key, JSON.stringify([fallback]));
                                window.showPage('compare');
                            }""", {"primary": SNAPSHOT, "fallback": fallback_snapshot, "key": fallback_key})
                        mixed_page.wait_for_function(
                            """()=>{const s=document.querySelector('#igcV125SnapA');
                            return !!s&&[...s.options].some(o=>o.value==='rel_fixture')&&[...s.options].some(o=>o.value==='rel_fallback')}""",
                            timeout=60000)
                        assert mixed_page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))", fallback_key) == [fallback_snapshot]
                        assert {row["id"] for row in mixed_page.evaluate("window.igcWindowsReadDurableSnapshots()")} == {"rel_fixture", "rel_fallback"}
                        assert updater.recovery.preview(OWNER, ACCOUNT)["generation"] is None
                        # An exact restore of fallback-only evidence must not
                        # create another primary record or freeze reimports.
                        assert mixed_page.evaluate("row=>window.igcWindowsMergeSnapshots([row])", fallback_snapshot) == ["rel_fallback"]
                        primary_ids = mixed_page.evaluate("""()=>new Promise((resolve,reject)=>{
                            const req=indexedDB.open('ig_cleaner_pro_history',1);
                            req.onerror=()=>reject(req.error);
                            req.onsuccess=()=>{const db=req.result,tx=db.transaction('snapshots','readonly'),q=tx.objectStore('snapshots').getAllKeys();
                              q.onsuccess=()=>{resolve(q.result);db.close()};q.onerror=()=>{reject(q.error);db.close()};};
                        })""")
                        assert primary_ids == ["rel_fixture"], primary_ids
                        assert mixed_page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))", fallback_key) == [fallback_snapshot]
                        # Native Counts restore must reuse the same history ledger.
                        # Fallback-only evidence already satisfies the dated identity.
                        saved_count = {**COUNT, "username": "fallback_count"}
                        mixed_page.evaluate("""row=>{
                            const p=window.IGC_INSTAGRAM_PROFILES;
                            const scope='igc_profile_counts_v1__'+encodeURIComponent(p.owner)+'__'+encodeURIComponent(p.active);
                            const sep=String.fromCharCode(0),id=[scope,row.username,row.checked_at,row.followers,row.following].join(sep);
                            localStorage.setItem('igc_profile_counts_history_fallback_v1__'+scope,JSON.stringify([{...row,id,scope,profile:scope+sep+row.username}]));
                        }""", saved_count)
                        mixed_page.evaluate("row=>window.igcWindowsMergeCounts({latest:[],history:[row]})",saved_count)
                        history_keys = mixed_page.evaluate("""()=>new Promise((resolve,reject)=>{
                            const req=indexedDB.open('ig_cleaner_profile_counts_history_v1',1);
                            req.onerror=()=>reject(req.error);
                            req.onsuccess=()=>{const db=req.result,tx=db.transaction('measurements','readonly'),q=tx.objectStore('measurements').getAllKeys();
                              tx.oncomplete=()=>{resolve(q.result);db.close()};tx.onerror=()=>{reject(tx.error);db.close()};};
                        })""")
                        assert history_keys == [], history_keys
                        assert mixed_page.evaluate("window.igcWindowsReadDurableCounts()") == {"latest": [], "history": [saved_count]}
                        # Legacy latest-only data without provenance is recoverable
                        # but must not be represented as a verified browser visit.
                        mixed_page.evaluate("""()=>{
                            const p=window.IGC_INSTAGRAM_PROFILES;
                            const scope='igc_profile_counts_v1__'+encodeURIComponent(p.owner)+'__'+encodeURIComponent(p.active);
                            localStorage.setItem(scope,JSON.stringify({schema:'ig-cleaner-profile-counts-v1',records:{legacy_count:{username:'legacy_count',followers:'19',following:'4',checked_at:'2026-11-01T00:00:00Z',status:'ok'}}}));
                        }""")
                        legacy_counts=mixed_page.evaluate("window.igcWindowsReadDurableCounts()")
                        assert legacy_counts["latest"][0]["source"] == "legacy_unspecified"
                        assert any(row["username"]=="legacy_count" and row["source"]=="legacy_unspecified" for row in legacy_counts["history"])
                        # Reproduce a different writer's primary update during
                        # the native history read with actual Chromium IndexedDB.
                        result=mixed_page.evaluate("""async()=>{
                            const p=window.IGC_INSTAGRAM_PROFILES;
                            const scope='igc_profile_counts_v1__'+encodeURIComponent(p.owner)+'__'+encodeURIComponent(p.active);
                            const db=await new Promise((resolve,reject)=>{
                              const q=indexedDB.open('ig_cleaner_profile_counts_v2',1);
                              q.onsuccess=()=>resolve(q.result);q.onerror=()=>reject(q.error);
                            });
                            const original=IDBDatabase.prototype.transaction;
                            let wrote=false,committed;
                            IDBDatabase.prototype.transaction=function(names,mode,...rest){
                              if(!wrote&&this.name==='ig_cleaner_profile_counts_history_v1'&&mode==='readonly'){
                                wrote=true;
                                committed=new Promise((resolve,reject)=>{
                                  const tx=original.call(db,'records','readwrite');
                                  const row={username:'concurrent_count',followers:'77',following:'8',checked_at:'2026-12-01T00:00:00Z',status:'ok',source:'fixture',approximate:false};
                                  tx.objectStore('records').put({id:scope+String.fromCharCode(0)+row.username,scope,username:row.username,record:row});
                                  tx.oncomplete=resolve;tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error);
                                });
                              }
                              return original.call(this,names,mode,...rest);
                            };
                            try{
                              try{await window.igcWindowsReadDurableCounts();return {wrote,error:null};}
                              catch(e){return {wrote,error:String(e.message||e)};}
                            }finally{
                              IDBDatabase.prototype.transaction=original;
                              if(committed)await committed;
                              db.close();
                            }
                        }""")
                        assert result["wrote"] and "changed during durable read" in (result["error"] or ""), result
                        retry_counts=mixed_page.evaluate("window.igcWindowsReadDurableCounts()")
                        assert any(row["username"]=="concurrent_count" and row["followers"]=="77" for row in retry_counts["latest"])
                        print("PASS: native capture refuses concurrent latest change, retry reads actual durable rows.")
                        print("PASS: native Counts fallback-only restore does not duplicate primary; legacy unknown provenance preserved.")
                        print("PASS: real Chromium timeline reads primary and fallback together without moving/deleting evidence.")
                    finally:
                        mixed.close()
                    old, page = open_page(browser, url, origin)
                    page.evaluate("""async ({protectedKey, reviewedKey, focusKey, cohort, event, snapshot, counts})=>{
                      localStorage.setItem(protectedKey, JSON.stringify(['fixture_a']));
                      localStorage.setItem(reviewedKey, JSON.stringify(['fixture_a']));
                      localStorage.setItem(focusKey, JSON.stringify(cohort));
                      const receipt=await window.igcAuditMergeRemoteEvents([event]);
                      if(receipt.ok!==true)throw Error('Fixture audit seed failed');
                      await window.igcWindowsMergeSnapshots([snapshot]);
                      await window.igcWindowsMergeCounts(counts);
                    }""", dict(protectedKey=PROTECTED, reviewedKey=REVIEWED, focusKey=FOCUS, cohort=COHORT, event=EVENT, snapshot=SNAPSHOT, counts=COUNTS))
                    page.locator("#igcWindowsRecoveryPanel [data-save]").click()
                    page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled", timeout=60000)
                    outcome = page.locator("#igcWindowsRecoveryPanel [data-status]").inner_text()
                    assert "Verified Windows recovery saved" in outcome, "Native capture rejected: " + outcome
                    saved = updater.recovery.preview(OWNER, ACCOUNT)["generation"]
                    assert json.loads(saved["values"][PROTECTED]) == ["fixture_a"]
                    assert json.loads(saved["values"][RECOVERY_FOCUS]) == COHORT
                    assert any(row["id"] == EVENT["id"] for row in json.loads(saved["values"][RECOVERY_AUDIT]))
                    assert json.loads(saved["values"][RECOVERY_SNAPSHOTS]) == [SNAPSHOT]
                    assert json.loads(saved["values"][RECOVERY_COUNTS]) == COUNTS
                    # Create a second generation from real browser data.
                    # Export the prior one through the actual native UI.
                    page.evaluate("(key)=>localStorage.setItem(key,JSON.stringify(['fixture_a','fixture_b']))",PROTECTED)
                    page.locator("#igcWindowsRecoveryPanel [data-save]").click()
                    page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                    newest=updater.recovery.preview(OWNER,ACCOUNT)["generation"]
                    assert newest["digest"]!=saved["digest"]
                    assert json.loads(newest["values"][PROTECTED])==["fixture_a","fixture_b"]
                    page.locator("#igcWindowsRecoveryPanel [data-history]").click()
                    select=page.locator("#igcWindowsRecoveryPanel [data-generation]")
                    select.select_option(saved["digest"],timeout=60000)
                    with page.expect_download(timeout=60000) as download:
                        page.locator("#igcWindowsRecoveryPanel [data-export-history]").click()
                    raw=Path(download.value.path()).read_text(encoding="utf-8")
                    exported=json.loads(raw.removeprefix("\ufeff"))
                    assert exported==saved
                    # A downloaded historical document is inspectable in a
                    # separate empty native slot, but cannot replace latest.
                    empty_slot=type(updater.recovery)(root/"app","secondary")
                    assert empty_slot.inspect_import(OWNER,ACCOUNT,raw)["generation"]==saved
                    try:
                        updater.recovery.inspect_import(OWNER,ACCOUNT,raw)
                    except ValueError:
                        pass
                    else:
                        raise AssertionError("Historical export unexpectedly replaceable in latest slot")
                    assert json.loads(page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED))==["fixture_a","fixture_b"]
                    assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]["digest"]==newest["digest"]
                    # Continue existing interruption/restore fixture against
                    # the newest generation; historical export never selects it.
                    saved=newest
                    print("PASS: historical export of actual native generation; latest unchanged, no browser mutation.")
                    old.close()
                    # A conflicting durable record in a separate clean
                    # context must be detected before intent or ordinary
                    # ledger writes. Identity alone is not proof of content.
                    conflict, page = open_page(browser, url, origin)
                    try:
                        foreign = {**COUNT, "source":"fixture-conflict"}
                        page.evaluate("payload=>window.igcWindowsMergeCounts(payload)",
                                      {"latest":[foreign],"history":[foreign]})
                        page.locator("#igcWindowsRecoveryPanel [data-preview]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-restore]').disabled")
                        page.locator("#igcWindowsRecoveryPanel [data-restore]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        outcome=page.locator("#igcWindowsRecoveryPanel [data-status]").inner_text()
                        assert "conflicting durable evidence" in outcome, outcome
                        assert page.evaluate("(key)=>localStorage.getItem(key)", PROTECTED) in (None,'[]')
                        assert updater.recovery.preview(OWNER, ACCOUNT)["restore_pending"] is None
                        assert page.evaluate("window.igcWindowsReadDurableCounts()") == {"latest":[foreign],"history":[foreign]}
                        # Preserve both sides using the exact native schema.
                        # Current export is detached, not capture or adoption.
                        current_before=updater.recovery.preview(OWNER,ACCOUNT)["generation"]
                        with page.expect_download(timeout=60000) as live_download:
                            page.locator("#igcWindowsRecoveryPanel [data-export-live]").click()
                        live_raw=Path(live_download.value.path()).read_text(encoding="utf-8-sig")
                        live_doc=json.loads(live_raw)
                        assert json.loads(live_doc["values"][RECOVERY_COUNTS])=={"latest":[foreign],"history":[foreign]}
                        assert RECOVERY_FOCUS not in live_doc["values"]
                        assert "different." in page.locator("#igcWindowsRecoveryPanel [data-live-status]").inner_text()
                        assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]==current_before
                        assert updater.recovery.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert empty_slot.inspect_import(OWNER,ACCOUNT,live_raw)["generation"]==live_doc
                        assert page.locator("#igcWindowsRecoveryPanel [data-restore]").is_enabled()
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED) in (None,"[]")
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        panel.locator("[data-compare]").click()
                        page.wait_for_function("document.querySelector('#igcWindowsRecoveryPanel [data-compare-status]').textContent.includes('Read-only comparison against saved')",timeout=60000)
                        report=panel.locator("[data-compare-report]").inner_text()
                        assert "Profile Counts · latest: 0 matching · 0 current only · 0 saved only · 1 different" in report,report
                        assert "fixture_a" in report
                        assert "Archived Focus" in report and "archive only" in report
                        assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]==current_before
                        assert updater.recovery.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert panel.locator("[data-restore]").is_enabled()
                        assert page.evaluate("window.igcWindowsReadDurableCounts()") == {"latest":[foreign],"history":[foreign]}
                        print("PASS: scoped record comparison in Chromium, differing Profile Counts provenance visible, no writes or Focus replay.")
                        print("PASS: conflicting live evidence exported via Chromium, saved generation unchanged, inspectable portable copy.")
                    finally:
                        conflict.close()
                    # An independent audit restore must work despite both
                    # a conflicting ordinary ledger and conflicting Counts.
                    independent,page=open_page(browser,url,origin)
                    try:
                        page.evaluate("""async ({key,foreign})=>{
                          localStorage.setItem(key,JSON.stringify(['fixture_local']));
                          await window.igcWindowsMergeCounts({latest:[foreign],history:[foreign]});
                        }""",{"key":PROTECTED,"foreign":foreign})
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        panel.locator("[data-preview]").click()
                        panel.locator("[data-restore-mode]").select_option("audit-only",timeout=60000)
                        # Commit real audit IndexedDB rows, then lose the
                        # completion path once. Resume the exact persisted mode.
                        page.evaluate("""() => {
                          const merge=window.igcAuditMergeRemoteEvents;
                          window.igcAuditMergeRemoteEvents=async rows=>{
                            window.igcAuditMergeRemoteEvents=merge;
                            const result=await merge(rows);
                            if(result?.ok!==true)throw Error('fixture audit merge failed');
                            throw Error('fixture independent audit interruption');
                          };
                        }""")
                        panel.locator("[data-restore]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert "fixture independent audit interruption" in panel.locator("[data-status]").inner_text()
                        pending=updater.recovery.preview(OWNER,ACCOUNT)
                        assert pending["restore_pending"]==saved["digest"] and pending["restore_mode"]=="audit-only"
                        assert panel.locator("[data-restore-mode]").is_disabled()
                        assert panel.locator("[data-close-preview]").is_disabled()
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED)=='["fixture_local"]'
                        assert page.evaluate("window.igcWindowsReadDurableCounts()")=={"latest":[foreign],"history":[foreign]}
                        assert len([row for row in page.evaluate("window.igcWindowsReadDurableAudit()") if row["id"]==EVENT["id"]])==1
                        panel.locator("[data-preview]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-restore]').disabled",timeout=60000)
                        assert panel.locator("[data-restore-mode]").input_value()=="audit-only"
                        assert panel.locator("[data-restore-mode]").is_disabled()
                        with page.expect_navigation(wait_until="domcontentloaded",timeout=60000):
                            panel.locator("[data-restore]").click()
                        page.wait_for_function("window.igcAuditHistoryReady?.()===true && window.igcAuditGetEvents().some(x=>x.id==='fixture_event_1')",timeout=60000)
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED)=='["fixture_local"]'
                        assert page.evaluate("window.igcWindowsReadDurableCounts()")=={"latest":[foreign],"history":[foreign]}
                        assert page.evaluate("window.igcWindowsReadDurableSnapshots()")==[]
                        assert page.evaluate("(key)=>localStorage.getItem(key)",FOCUS) is None
                        assert updater.recovery.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]==saved
                        assert len([row for row in page.evaluate("window.igcWindowsReadDurableAudit()") if row["id"]==EVENT["id"]])==1
                        print("PASS: independent audit restore and interruption/retry in real Chromium, exact mode and conflicting ordinary/Counts preserved, no duplicate event.")
                        # Restore reloads the app, whose default page is
                        # Home. Navigate back to Vault before the next click.
                        # Do not force-click a hidden panel.
                        page.wait_for_function("window.igcAutoSwitchGuard?.()===true",timeout=60000)
                        page.evaluate("window.showPage('backup')")
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        panel.locator("[data-preview]").wait_for(state="visible",timeout=60000)
                        panel.locator("[data-preview]").click()
                        panel.locator("[data-restore-mode]").select_option("snapshots-only",timeout=60000)
                        with page.expect_navigation(wait_until="domcontentloaded",timeout=60000):
                            panel.locator("[data-restore]").click()
                        page.wait_for_function("window.igcWindowsReadDurableSnapshots && window.igcAuditHistoryReady?.()===true",timeout=60000)
                        assert page.evaluate("window.igcWindowsReadDurableSnapshots()")==[SNAPSHOT]
                        assert page.evaluate("window.igcWindowsReadDurableCounts()")=={"latest":[foreign],"history":[foreign]}
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED)=='["fixture_local"]'
                        assert updater.recovery.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]==saved
                        print("PASS: independent snapshot restore in real Chromium, other evidence preserved.")
                    finally:
                        independent.close()
                    # Counts-only must leave ordinary data, audit and snapshots alone.
                    measurements,page=open_page(browser,url,origin)
                    try:
                        page.evaluate("(key)=>localStorage.setItem(key,JSON.stringify(['fixture_local']))",PROTECTED)
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        panel.locator("[data-preview]").click()
                        panel.locator("[data-restore-mode]").select_option("counts-only",timeout=60000)
                        with page.expect_navigation(wait_until="domcontentloaded",timeout=60000):
                            panel.locator("[data-restore]").click()
                        page.wait_for_function("window.igcWindowsReadDurableCounts && window.igcAuditHistoryReady?.()===true",timeout=60000)
                        assert page.evaluate("window.igcWindowsReadDurableCounts()")==COUNTS
                        assert page.evaluate("window.igcWindowsReadDurableSnapshots()")==[]
                        assert not page.evaluate("window.igcAuditGetEvents().some(x=>x.id==='fixture_event_1')")
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED)=='["fixture_local"]'
                        assert updater.recovery.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert updater.recovery.preview(OWNER,ACCOUNT)["generation"]==saved
                        print("PASS: independent Counts restore in real Chromium without importing ordinary decisions, audit or snapshots.")
                    finally:
                        measurements.close()
                    # A fresh browser context has no original browser storage,
                    # while the native LocalAppData fixture is unchanged.
                    fresh, page = open_page(browser, url, origin)
                    assert page.evaluate("(key)=>localStorage.getItem(key)", PROTECTED) in (None, '[]')
                    assert not page.evaluate("window.igcAuditGetEvents().some(x=>x.id==='fixture_event_1')")
                    page.locator("#igcWindowsRecoveryPanel [data-preview]").click()
                    page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-restore]').disabled")
                    # Real audit IndexedDB commit, then a controlled one-time
                    # failure before the next store. The intent must survive,
                    # ordinary writes roll back, and retry must be idempotent.
                    page.evaluate("""() => {
                      const merge=window.igcWindowsMergeSnapshots;
                      window.igcWindowsMergeSnapshots=async rows=>{
                        window.igcWindowsMergeSnapshots=merge;
                        throw Error('fixture interruption after audit commit');
                      };
                    }""")
                    page.locator("#igcWindowsRecoveryPanel [data-restore]").click()
                    page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                    outcome=page.locator("#igcWindowsRecoveryPanel [data-status]").inner_text()
                    assert "fixture interruption after audit commit" in outcome, outcome
                    assert updater.recovery.preview(OWNER, ACCOUNT)["restore_pending"] == saved["digest"]
                    assert page.evaluate("(key)=>localStorage.getItem(key)", PROTECTED) in (None,'[]')
                    assert page.evaluate("window.igcWindowsReadDurableSnapshots()") == []
                    assert len([row for row in page.evaluate("window.igcWindowsReadDurableAudit()") if row["id"] == EVENT["id"]]) == 1
                    page.locator("#igcWindowsRecoveryPanel [data-preview]").click()
                    page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-restore]').disabled")
                    try:
                        with page.expect_navigation(wait_until="domcontentloaded", timeout=60000):
                            page.locator("#igcWindowsRecoveryPanel [data-restore]").click()
                    except Exception as exc:
                        outcome=page.locator("#igcWindowsRecoveryPanel [data-status]").inner_text(timeout=5000)
                        raise AssertionError("Native restore did not reload after verified receipt: "+outcome) from exc
                    page.wait_for_function("""(key)=>localStorage.getItem(key)==='["fixture_a","fixture_b"]' && window.igcAuditHistoryReady?.()===true && window.igcAuditGetEvents().some(x=>x.id==='fixture_event_1')""", arg=PROTECTED, timeout=60000)
                    assert page.evaluate("(key)=>localStorage.getItem(key)", REVIEWED) == '["fixture_a"]'
                    assert page.evaluate("(key)=>localStorage.getItem(key)", FOCUS) is None
                    assert page.evaluate("window.igcWindowsReadDurableSnapshots()") == [SNAPSHOT]
                    assert page.evaluate("window.igcWindowsReadDurableCounts()") == COUNTS
                    assert updater.recovery.preview(OWNER, ACCOUNT)["restore_pending"] is None
                    assert len([row for row in page.evaluate("window.igcWindowsReadDurableAudit()") if row["id"] == EVENT["id"]]) == 1
                    fresh.close()
                    # Two real renderer clients observe the same intent. A
                    # new lifecycle with the same digest/mode must not accept
                    # the first client's delayed abandon or restore selection.
                    store=updater.recovery
                    revision=store.preview(OWNER,ACCOUNT)["restore_revision"]
                    first=store.begin_restore(OWNER,ACCOUNT,saved["digest"],"audit-only",revision=revision)["revision"]
                    stale_ctx,stale_page=open_page(browser,url,origin)
                    try:
                        stale_panel=stale_page.locator("#igcWindowsRecoveryPanel")
                        stale_panel.locator("[data-preview]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-abandon]').disabled",timeout=60000)
                        store.abandon_restore(OWNER,ACCOUNT,saved["digest"],"abandon_restore_intent","audit-only",revision=first)
                        second=store.begin_restore(OWNER,ACCOUNT,saved["digest"],"audit-only",revision=store.preview(OWNER,ACCOUNT)["restore_revision"])["revision"]
                        stale_panel.locator("[data-abandon]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert "revision" in stale_panel.locator("[data-status]").inner_text().lower()
                        assert store.preview(OWNER,ACCOUNT)["restore_revision"]==second
                        stale_panel.locator("[data-restore]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert store.preview(OWNER,ACCOUNT)["restore_revision"]==second
                        assert stale_page.evaluate("window.igcWindowsReadDurableAudit()")==[]
                        stale_panel.locator("[data-preview]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-abandon]').disabled",timeout=60000)
                        # Explicit resume rotates the revision even without
                        # abandonment. A second renderer cannot use the old
                        # active token to write or terminate the successor.
                        third=store.begin_restore(OWNER,ACCOUNT,saved["digest"],"audit-only",revision=second)["revision"]
                        assert third!=second
                        stale_panel.locator("[data-abandon]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert "revision" in stale_panel.locator("[data-status]").inner_text().lower()
                        stale_panel.locator("[data-restore]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert store.preview(OWNER,ACCOUNT)["restore_revision"]==third
                        assert stale_page.evaluate("window.igcWindowsReadDurableAudit()")==[]
                        stale_panel.locator("[data-preview]").click()
                        stale_page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-abandon]').disabled",timeout=60000)
                        stale_panel.locator("[data-abandon]").click()
                        stale_page.wait_for_function("document.querySelector('#igcWindowsRecoveryPanel [data-status]').textContent.includes('Restore intent abandoned')",timeout=60000)
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"] is None
                    finally:
                        stale_ctx.close()
                    print("PASS: real stale renderer cannot abandon or restore a replacement same-generation/mode intent.")
                    # Displace only the synthetic current generation while
                    # its exact restore intent exists. Vault may inspect/export
                    # other verified evidence but must never restore it instead.
                    store=updater.recovery
                    from windows_updater import _recovery_scope
                    scope=_recovery_scope(OWNER,ACCOUNT)
                    store.begin_restore(OWNER,ACCOUNT,saved["digest"],revision=store.preview(OWNER,ACCOUNT)["restore_revision"])
                    original=store._generations(scope)[0]
                    displaced=root/"fixture-displaced-generation.json"
                    original.rename(displaced)
                    blocked=None
                    try:
                        blocked,page=open_page(browser,url,origin)
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        panel.locator("[data-preview]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-abandon]').disabled",timeout=60000)
                        assert "Interrupted restore is blocked" in panel.locator("[data-status]").inner_text()
                        assert panel.locator("[data-restore]").is_disabled()
                        assert panel.locator("[data-export]").is_disabled()
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"]==saved["digest"]
                        older=store.list_generations(OWNER,ACCOUNT)["entries"][0]["digest"]
                        panel.locator("[data-history]").click()
                        panel.locator("[data-generation]").select_option(older,timeout=60000)
                        with page.expect_download(timeout=60000) as download:
                            panel.locator("[data-export-history]").click()
                        exported=json.loads(Path(download.value.path()).read_text(encoding="utf-8-sig"))
                        assert exported["digest"]==older
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"]==saved["digest"]
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED) in (None,"[]")
                        panel.locator("[data-abandon]").click()
                        page.wait_for_function("document.querySelector('#igcWindowsRecoveryPanel [data-status]').textContent.includes('Restore intent abandoned')",timeout=60000)
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert store.preview(OWNER,ACCOUNT)["generation"]["digest"]==older
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED) in (None,"[]")
                    finally:
                        if blocked is not None:
                            blocked.close()
                        displaced.rename(original)
                    assert store.preview(OWNER,ACCOUNT)["generation"]["digest"]==saved["digest"]
                    print("PASS: blocked interrupted restore visible, historical export only, explicit abandon, original fixture generation preserved.")
                    print("PASS: native Chromium recovery across fresh browser storage; preflight conflict rejected, real audit DB interruption/retry without duplicate event, archived Focus, verified full restore receipt.")
                    # Isolate every real renderer test in a fresh context.
                    review_meta="ig_v15_review_meta"
                    pending_opened="ig_v47_pending_opened"
                    pending_meta="ig_v50_pending_review_meta"
                    history_key="ig_v69_profile_history"
                    pending_raw="ig_v47_pending_requests"
                    extra={review_meta:'{"fixture_a":{"reviewedAt":1700000000000,"decision":"keep"}}',
                           pending_opened:'["fixture_pending","fixture_unconfirmed"]',
                           pending_meta:'{"fixture_pending":{"reviewedAt":1700000000000,"decision":"keep"}}',
                           history_key:'{"fixture_a":{"opened":2,"reviewed":1}}',
                           pending_raw:'[{"username":"fixture_old","timestamp":1700000000}]'}
                    store.capture(OWNER,ACCOUNT,{**saved["values"],**extra},saved["digest"])
                    selective=store.preview(OWNER,ACCOUNT)["generation"]
                    cases={"protected-only":[PROTECTED],
                           "review-decisions-only":[PROTECTED,REVIEWED,review_meta],
                           "pending-review-only":[pending_opened,pending_meta],
                           "profile-history-only":[history_key]}
                    for mode,keys in cases.items():
                        ctx,page=open_page(browser,url,origin)
                        try:
                            panel=page.locator("#igcWindowsRecoveryPanel")
                            other={pending_raw:'[["fixture_current",1700000000000]]'}
                            if PROTECTED not in keys:other[PROTECTED]='["fixture_local"]'
                            if REVIEWED not in keys:other[REVIEWED]='["fixture_local"]'
                            page.evaluate("values=>Object.entries(values).forEach(([k,v])=>localStorage.setItem(k,v))",other)
                            panel.locator("[data-preview]").click()
                            panel.locator("[data-restore-mode]").select_option(mode,timeout=60000)
                            with page.expect_navigation(wait_until="domcontentloaded",timeout=60000):
                                panel.locator("[data-restore]").click()
                            page.wait_for_function("window.igcAuditHistoryReady?.()===true",timeout=60000)
                            for key in keys:
                                if key==history_key:
                                    assert page.evaluate("(k)=>igcUnpackProfileHistory(JSON.parse(localStorage.getItem(k)))",key)==json.loads(selective["values"][key])
                                else:
                                    assert page.evaluate("(k)=>JSON.parse(localStorage.getItem(k))",key)==json.loads(selective["values"][key])
                            for key,raw in other.items():
                                assert page.evaluate("(k)=>JSON.parse(localStorage.getItem(k))",key)==json.loads(raw)
                            assert page.evaluate("(k)=>localStorage.getItem(k)",FOCUS) is None
                            assert page.evaluate("window.igcWindowsReadDurableAudit()")==[]
                            assert page.evaluate("window.igcWindowsReadDurableSnapshots()")==[]
                            assert page.evaluate("window.igcWindowsReadDurableCounts()")=={"latest":[],"history":[]}
                            assert store.preview(OWNER,ACCOUNT)["restore_pending"] is None
                            assert store.preview(OWNER,ACCOUNT)["generation"]==selective
                        finally:
                            ctx.close()
                    print("PASS: four selective ordinary recovery modes in real Chromium; no old Pending list, Focus or unrelated durable history restored.")
                    # Full mode: reject malformed empty target before intent,
                    # then interrupt after a real audit transaction with a
                    # concurrent ordinary-ledger write. Keep the new bytes
                    # and audit evidence; no later store or terminal receipt.
                    ctx,page=open_page(browser,url,origin)
                    try:
                        panel=page.locator("#igcWindowsRecoveryPanel")
                        page.evaluate("(key)=>localStorage.setItem(key,'{}')",PROTECTED)
                        panel.locator("[data-preview]").click()
                        panel.locator("[data-restore]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert "Different local data" in panel.locator("[data-status]").inner_text()
                        assert page.evaluate("(key)=>localStorage.getItem(key)",PROTECTED)=="{}"
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        page.evaluate("(key)=>localStorage.removeItem(key)",PROTECTED)
                        current_pending='[["fixture_concurrent",1700000000000]]'
                        page.evaluate("""({key,value})=>{
                          const merge=window.igcAuditMergeRemoteEvents;
                          window.igcAuditMergeRemoteEvents=async rows=>{
                            const result=await merge(rows);
                            localStorage.setItem(key,value);
                            return result;
                          };
                        }""",dict(key=pending_raw,value=current_pending))
                        panel.locator("[data-restore]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-save]').disabled",timeout=60000)
                        assert "Restore interrupted" in panel.locator("[data-status]").inner_text()
                        assert page.evaluate("(key)=>localStorage.getItem(key)",pending_raw)==current_pending
                        assert any(row["id"]==EVENT["id"] for row in page.evaluate("window.igcWindowsReadDurableAudit()"))
                        assert page.evaluate("window.igcWindowsReadDurableSnapshots()")==[]
                        assert page.evaluate("window.igcWindowsReadDurableCounts()")=={"latest":[],"history":[]}
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"]==selective["digest"]
                        panel.locator("[data-preview]").click()
                        page.wait_for_function("!document.querySelector('#igcWindowsRecoveryPanel [data-abandon]').disabled",timeout=60000)
                        panel.locator("[data-abandon]").click()
                        page.wait_for_function("document.querySelector('#igcWindowsRecoveryPanel [data-status]').textContent.includes('Restore intent abandoned')",timeout=60000)
                        assert store.preview(OWNER,ACCOUNT)["restore_pending"] is None
                        assert store.preview(OWNER,ACCOUNT)["generation"]==selective
                        assert page.evaluate("(key)=>localStorage.getItem(key)",pending_raw)==current_pending
                    finally:
                        ctx.close()
                    print("PASS: full recovery rejects wrong-type empty target and stops after real audit commit on concurrent ledger drift.")
                    # Manual v13 import uses real FileReader and real scoped
                    # browser storage. Inject a late write failure in the
                    # actual Storage API, then retry and reload the workspace.
                    ctx,page=open_page(browser,url,origin)
                    try:
                        result=page.evaluate("""async ()=>{
                          const keys=['ig_v13_protected','ig_v13_done','ig_v15_review_meta',
                            'ig_v47_pending_opened','ig_v50_pending_review_meta','ig_v68_active_focus_batch',
                            'ig_v69_profile_history','ig_v39_action_log'];
                          const backup={version:'v13',instagramAccountKey:'legacy',instagramOwnerFingerprint:'signed_out',
                            protected:['fixture_protected'],reviewed:['fixture_reviewed'],
                            reviewedMeta:{fixture_reviewed:{reviewedAt:1700000000000,decision:'keep'}},
                            pendingOpened:['fixture_pending'],pendingReviewedMeta:{fixture_pending:{reviewedAt:1700000000000,decision:'still_pending'}},
                            activeFocusBatch:{kind:'main',openedAt:1700000000000,rows:[{username:'fixture_focus',href:null}]},
                            profileHistory:{fixture_reviewed:{opened:1,reviewed:1,lastReviewed:1700000000000}}};
                          const raw=()=>Object.fromEntries(keys.map(k=>[k,localStorage.getItem(k)]));
                          const ram=()=>JSON.stringify({protected:[...protectedSet],reviewed:[...doneSet],
                            meta:reviewedMeta,pending:[...pendingOpenedSet],pendingMeta:pendingReviewedMeta,
                            focus:activeFocusBatch,history:profileHistory,actionLog});
                          const prior=JSON.stringify(raw()),priorRam=ram();
                          const originalSet=Storage.prototype.setItem,originalSync=window.igcQueueStateSync;
                          const originalMsg=window.msg;let sync=0;
                          window.igcQueueStateSync=()=>{sync++};
                          const run=async fail=>{
                            const messages=[];
                            window.msg=(message,level)=>{messages.push({message,level});originalMsg(message,level)};
                            Storage.prototype.setItem=function(key,value){
                              if(fail&&key==='ig_v69_profile_history')throw new DOMException('fixture quota','QuotaExceededError');
                              return originalSet.call(this,key,value);
                            };
                            const input={files:[new File([JSON.stringify(backup)],'fixture.json',{type:'application/json'})],value:'fixture'};
                            importFullBackup(input);
                            for(let i=0;i<200&&input.value;i++)await new Promise(r=>setTimeout(r,20));
                            if(input.value)throw Error('FileReader fixture did not finish');
                            return messages.at(-1);
                          };
                          try{
                            const failed=await run(true);
                            const unchanged=JSON.stringify(raw())===prior&&ram()===priorRam&&sync===0;
                            const done=await run(false);
                            return {failed,unchanged,done,sync,raw:raw(),focus:activeFocusBatch,
                              reviewed:[...doneSet],opened:[...pendingOpenedSet]};
                          }finally{
                            Storage.prototype.setItem=originalSet;window.igcQueueStateSync=originalSync;window.msg=originalMsg;
                          }
                        }""")
                        assert result["failed"]["level"]=="e",result
                        assert "original written ledgers restored" in result["failed"]["message"],result
                        assert result["unchanged"],result
                        assert result["done"]["level"]=="s",result
                        assert result["sync"]==1,result
                        assert result["reviewed"]==["fixture_reviewed"]
                        assert result["opened"]==["fixture_pending"]
                        assert result["focus"]["rows"][0]["href"] is None
                        assert json.loads(result["raw"]["ig_v39_action_log"])[0]["type"]=="import"
                        page.reload(wait_until="domcontentloaded")
                        page.wait_for_function("window.igcAuditHistoryReady?.()===true",timeout=60000)
                        assert page.evaluate("[...doneSet]")==["fixture_reviewed"]
                        # Do not navigate to Dashboard or invoke the loader:
                        # hydration must already be complete on initial Vault.
                        assert page.evaluate("localStorage.getItem('ig_v47_pending_opened')")==result["raw"]["ig_v47_pending_opened"]
                        assert page.evaluate("localStorage.getItem('ig_v50_pending_review_meta')")==result["raw"]["ig_v50_pending_review_meta"]
                        assert page.evaluate("[...pendingOpenedSet]")==["fixture_pending"]
                        assert page.evaluate("pendingReviewedMeta.fixture_pending.decision")=="still_pending"
                        assert page.evaluate("activeFocusBatch.rows[0].href") is None
                        assert page.evaluate("igcUnpackProfileHistory(JSON.parse(localStorage.getItem('ig_v69_profile_history')))")["fixture_reviewed"]["reviewed"]==1
                        assert json.loads(page.evaluate("localStorage.getItem('ig_v39_action_log')"))[0]["type"]=="import"
                    finally:
                        ctx.close()
                    print("PASS: real FileReader and Chromium Storage late quota rollback, retry, single sync and durable reload.")
                    # Actual Chromium Storage quota: isolated disposable context.
                    ctx,page=open_page(browser,url,origin)
                    try:
                        result=page.evaluate("""()=>{
                          const key=LS_ACTIVE_FOCUS_BATCH, filler='igc_test_only_quota_filler';
                          const rows=Array.from({length:30},(_,i)=>safeBatchRow({
                            username:'quota_fixture_'+i,href:'https://www.instagram.com/quota_fixture_'+i+'/',
                            name:'Fixture repeated display',relation:'does_not_follow_back',
                            riskLevel:'high',riskReasons:['long repeated synthetic reason','second repeated reason'],
                            riskScore:i,iFollow:true,isFollower:false}));
                          rows[3].href=null;
                          const batch={kind:'main',label:'Focus 30',openedAt:Date.now(),status:'opened_unconfirmed',rows};
                          const sizes=[igcEncodeActiveFocusBatch,igcEncodeFocusBatchQuota,igcEncodeFocusBatchDictionary]
                            .map(fn=>JSON.stringify(fn(batch)).length);
                          if(!(sizes[0]>sizes[1]&&sizes[1]>sizes[2]))throw Error('Fixture codecs not ordered');
                          localStorage.setItem(LS_DONE,JSON.stringify(Array.from({length:789},(_,i)=>'fixture_prior_'+i)));
                          const original=localStorage.getItem(LS_DONE);
                          loadActiveFocusBatch();
                          let lo=0,hi=16*1024*1024;
                          while(lo+1<hi){
                            const mid=Math.floor((lo+hi)/2);
                            try{localStorage.setItem(filler,'x'.repeat(mid));lo=mid}
                            catch(e){if(e.name!=='QuotaExceededError')throw e;hi=mid}
                          }
                          const room=Math.floor((sizes[1]+sizes[2])/2)+igcScopedStorageKey(key).length;
                          localStorage.setItem(filler,'x'.repeat(lo-room));
                          activeFocusBatch=batch;
                          let raw;
                          try{saveActiveFocusBatch();raw=localStorage.getItem(key)}
                          finally{localStorage.removeItem(filler)}
                          const exact=JSON.stringify(igcValidateFocusCohort(igcDecodeActiveFocusBatch(JSON.parse(raw))))===JSON.stringify(batch);
                          return {format:JSON.parse(raw).storageFormat,exact,prior:localStorage.getItem(LS_DONE)===original,raw};
                        }""")
                        assert result["format"]==4,result
                        assert result["exact"] and result["prior"],result
                        page.reload(wait_until="domcontentloaded")
                        page.wait_for_function("window.igcAuditHistoryReady?.()===true",timeout=60000)
                        assert page.evaluate("localStorage.getItem(LS_ACTIVE_FOCUS_BATCH)")==result["raw"]
                        assert page.evaluate("activeFocusBatch.rows.length")==30
                        assert page.evaluate("doneSet.size")==789
                    finally:
                        ctx.close()
                    print("PASS: actual Chromium quota, lossless Focus 30 fallback and 789 prior decisions after reload.")


                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == "__main__":
    main()
