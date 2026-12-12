"use strict";
/* Offline real-Chromium IndexedDB migration, account isolation and >250k
 * Following/Followers analysis acceptance. No real Instagram traffic. */
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),{pathToFileURL}=require("node:url");
const {chromium}=require("playwright");

(async()=>{
 const html=path.resolve(process.argv[2]||"");
 assert(fs.existsSync(html),"Pass a built standalone Desktop HTML");
 const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
 try{
  const ctx=await browser.newContext({viewport:{width:1300,height:860}});
  const page=await ctx.newPage(),errors=[];
  page.on("pageerror",e=>errors.push(e.message));
  await page.goto(pathToFileURL(html).href,{waitUntil:"domcontentloaded",timeout:60000});
  const key=await page.evaluate(()=>{
   const p=window.IGC_INSTAGRAM_PROFILES;
   return 'igc_profile_counts_v1__'+encodeURIComponent(p.owner)+'__'+encodeURIComponent(p.active);
  });
  assert(key.includes("igc_profile_counts_v1__"));
  // Simulate old stable v120.45 data; migration must be non-destructive.
  await page.evaluate(scope=>localStorage.setItem(scope,JSON.stringify({
   schema:"ig-cleaner-profile-counts-v1",
   records:{"legacy.user":{username:"legacy.user",followers:"201",
    following:"31",checked_at:"2026-10-10T12:00:00Z",status:"ok"}},
   updatedAt:"2026-10-10T12:00:00Z"
  })),key);
  await page.reload({waitUntil:"domcontentloaded"});
  const first=await page.evaluate(async()=>{
   await window.igcCountsStorageReady();
   return window.igcCountsGetRecord("legacy.user");
  });
  assert.equal(first?.followers,"201","Legacy count migrated without erasure");
  assert(await page.evaluate(scope=>!!localStorage.getItem(scope),key),
   "Original legacy backup must remain intact");
  const idbRecord=async username=>page.evaluate(async({scope,username})=>{
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{return await new Promise((res,rej)=>{
    const q=db.transaction("records","readonly").objectStore("records").get(scope+String.fromCharCode(0)+username);
    q.onsuccess=()=>res(q.result?.record||null);q.onerror=()=>rej(q.error)})}
   finally{db.close()}
  },{scope:key,username});
  assert.equal((await idbRecord("legacy.user"))?.followers,"201");
  // Every imported row, even after 250k profiles, must contribute to results.
  for(const n of [50000,100000,250000]){
   const start=Date.now();
   const metrics=await page.evaluate(n=>{
    followingRaw=Array.from({length:n},(_,i)=>({username:"p"+String(i).padStart(8,"0")}));
    window.igcCountsSetPage(0,true);
    const first=document.getElementById("igcCountsRows").textContent;
    const summary=document.getElementById("igcCountsSummary").textContent;
    window.igcCountsSetPage(Math.ceil(n/250)-1);
    const last=document.getElementById("igcCountsRows").textContent;
    const pageInfo=document.getElementById("igcCountsPageInfo").textContent;
    return {summary,first:first.slice(0,1500),last:last.slice(-1600),pageInfo};
   },n);
   const elapsed=Date.now()-start;
   assert(metrics.summary.includes(n+" profiles in Following"),"Full dataset counted: "+n);
   assert(metrics.first.includes("p00000000"),"First page lost: "+n);
   assert(metrics.last.includes("p"+String(n-1).padStart(8,"0")),"Last page lost: "+n);
   assert(metrics.pageInfo.includes(n.toLocaleString("en-US")),"Page count missing: "+n);
   assert(elapsed<45000,"Rendering locked up for "+n+" profiles: "+elapsed+"ms");
   console.log("PASS: "+n+" account profiles analyzed and paginated in "+elapsed+"ms");
  }
  await page.evaluate(()=>{followingRaw=[{username:"legacy.user"},{username:"new.user"}];window.igcCountsSetPage(0,true)});
  const csv="username,followers,following,checked_at,source,status,approximate\n"+
   "new.user,1200,600,2026-10-14T09:00:00Z,fixture,ok,false\n";
  await page.evaluate(async contents=>{
   await window.igcCountsImportFile({files:[{text:async()=>contents}],value:"new"});
  },csv);
  assert.equal((await idbRecord("new.user"))?.followers,"1200","CSV import persisted to IndexedDB");
  // A read started under A must not be admitted after an A-B-A generation
  // change. The registry epoch is advanced in the isolated browser fixture,
  // not by loading a real account or manipulating live Instagram.
  await page.evaluate(async()=>{
   let release;
   const delayed=window.igcCountsImportFile({files:[{text:()=>new Promise(resolve=>release=resolve)}],value:"late"});
   igcInstagramSwitchGeneration+=2;
   release("username,followers,following,checked_at,source,status,approximate\nnew.user,9999,9999,2026-12-10T00:00:00Z,fixture,ok,false\n");
   await delayed;
  });
  assert.equal((await idbRecord("new.user"))?.followers,"1200","A-B-A delayed CSV cannot write stale latest into real IndexedDB");
  // Re-audit import: older rows are archived, never allowed to downgrade latest.
  // The prior v120.47 latest count is also retained in the new append-only DB.
  const historyCsv="username,followers,following,checked_at,source,status,approximate\n"+
   "new.user,1000,500,2026-01-09T09:00:00Z,chrome-companion,ok,false\n"+
   "new.user,1300,650,2026-10-15T09:00:00Z,chrome-companion,ok,false\n"+
   "legacy.user,200,30,2026-01-01T09:00:00Z,chrome-companion,ok,false\n"+
   "foreign.user,999,999,2026-10-15T09:00:00Z,chrome-companion,ok,false\n";
  await page.evaluate(async content=>{
    await window.igcCountsImportFile({files:[{text:async()=>content}],value:"history"});
  },historyCsv);
  assert.equal((await idbRecord("new.user"))?.followers,"1300",
    "Re-audit must keep newest measurement as current count");
  assert.equal((await idbRecord("legacy.user"))?.followers,"201",
    "An older re-audit must not overwrite migrated v120.45 data");
  const historyFor=async username=>page.evaluate(async({scope,username})=>{
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_history_v1",1);
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{return await new Promise((res,rej)=>{
    const tx=db.transaction("measurements","readonly");
    const q=tx.objectStore("measurements").index("profile")
      .getAll(IDBKeyRange.only(scope+String.fromCharCode(0)+username));
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})}
   finally{db.close()}
  },{scope:key,username});
  // A newer legacy blob must not erase an older primary-only measurement.
  const oldPrimary={username:"migration.user",followers:"81",following:"7",checked_at:"2026-10-01T00:00:00Z",status:"ok"};
  const newLegacy={...oldPrimary,followers:"92",checked_at:"2026-11-01T00:00:00Z"};
  const legacyBytes=await page.evaluate(async({scope,oldPrimary,newLegacy})=>{
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{await new Promise((res,rej)=>{const tx=db.transaction("records","readwrite");
    tx.objectStore("records").put({id:scope+String.fromCharCode(0)+oldPrimary.username,scope,username:oldPrimary.username,record:oldPrimary});
    tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error);
   })}finally{db.close()}
   const doc=JSON.parse(localStorage.getItem(scope));doc.records[newLegacy.username]=newLegacy;
   const raw=JSON.stringify(doc);localStorage.setItem(scope,raw);return raw;
  },{scope:key,oldPrimary,newLegacy});
  await page.evaluate(()=>window.igcCountsRefresh());
  assert.equal((await idbRecord("migration.user"))?.followers,"92","New legacy measurement becomes latest");
  const migrated=await historyFor("migration.user");
  assert.deepEqual(migrated.map(r=>r.followers).sort(),["81","92"],"Migration archives displaced primary and new legacy before latest replacement");
  assert(migrated.every(r=>r.source==="legacy_unspecified"),"Unknown legacy source cannot become a browser observation");
  assert.equal(await page.evaluate(scope=>localStorage.getItem(scope),key),legacyBytes,"Original legacy blob unchanged");
  // Reverse migration: a legacy measurement older than primary must be
  // archived too, without replacing the newer primary or touching legacy bytes.
  const reverseBytes=await page.evaluate(async scope=>{
   const newer={username:"legacy.older",followers:"92",following:"7",checked_at:"2026-11-01T00:00:00Z",status:"ok",source:"fixture",approximate:false};
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{await new Promise((res,rej)=>{const tx=db.transaction("records","readwrite");
    tx.objectStore("records").put({id:scope+String.fromCharCode(0)+newer.username,scope,username:newer.username,record:newer});
    tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error);
   })}finally{db.close()}
   const doc=JSON.parse(localStorage.getItem(scope));
   doc.records[newer.username]={...newer,followers:"81",checked_at:"2026-10-01T00:00:00Z"};
   const raw=JSON.stringify(doc);localStorage.setItem(scope,raw);return raw;
  },key);
  for(let attempt=0;attempt<2;attempt++){
   await page.evaluate(()=>window.igcCountsRefresh());
   assert.equal((await idbRecord("legacy.older"))?.followers,"92","Older legacy evidence must never downgrade primary");
   assert.deepEqual((await historyFor("legacy.older")).map(r=>r.followers).sort(),["81","92"],"Both successful observations must be archived exactly once");
   assert.equal(await page.evaluate(scope=>localStorage.getItem(scope),key),reverseBytes,"Legacy bytes remain untouched");
  }
  // Older installs could have matching primary and legacy latest bytes
  // but no dated archive at all. Equality cannot prove archive coverage.
  const equalBytes=await page.evaluate(async scope=>{
   const row={username:"legacy.equal",followers:"63",following:"8",checked_at:"2026-09-01T00:00:00Z",status:"ok",source:"fixture",approximate:false};
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{await new Promise((res,rej)=>{const tx=db.transaction("records","readwrite");
    tx.objectStore("records").put({id:scope+String.fromCharCode(0)+row.username,scope,username:row.username,record:row});
    tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error);
   })}finally{db.close()}
   const doc=JSON.parse(localStorage.getItem(scope));doc.records[row.username]=row;
   const raw=JSON.stringify(doc);localStorage.setItem(scope,raw);return raw;
  },key);
  assert.equal((await historyFor("legacy.equal")).length,0);
  const recoveryHints=await page.evaluate(async()=>{
   const original=window.igcScheduleWindowsRecovery;let hints=0;
   window.igcScheduleWindowsRecovery=()=>hints++;
   try{
    await window.igcCountsRefresh();const first=hints;
    await window.igcCountsRefresh();return [first,hints];
   }finally{window.igcScheduleWindowsRecovery=original}
  });
  assert.deepEqual(recoveryHints,[1,1],"First repair requests capture; duplicate refresh does not");
  assert.deepEqual((await historyFor("legacy.equal")).map(r=>r.followers),["63"],"Matching legacy and primary must repair missing archive exactly once");
  assert.equal((await idbRecord("legacy.equal"))?.followers,"63");
  assert.equal(await page.evaluate(scope=>localStorage.getItem(scope),key),equalBytes);
  const newHistory=await historyFor("new.user");
  assert.equal(newHistory.length,3,
    "Initial count + older snapshot + newer snapshot must all persist independently");
  assert.deepEqual(newHistory.map(r=>r.followers).sort(),["1000","1200","1300"]);
  assert.equal((await historyFor("foreign.user")).length,0,
    "Foreign profiles may not enter measurement history");
  await page.evaluate(()=>{
   document.getElementById("igcCountsHistoryUser").value="new.user";
  });
  await page.evaluate(()=>window.igcCountsViewHistory());
  const timeline=await page.locator("#igcCountsHistoryView").innerText();
  assert(timeline.includes("3 saved measurements")&&timeline.includes("Δ followers"),
    "Automations must display a dated comparison after re-audit import");
  // Simulate another writer advancing durable latest after this page hydrates.
  await page.evaluate(async scope=>{
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{await new Promise((res,rej)=>{
    const tx=db.transaction("records","readwrite");
    tx.objectStore("records").put({id:scope+String.fromCharCode(0)+"new.user",scope,username:"new.user",
     record:{username:"new.user",followers:"1600",following:"800",checked_at:"2026-10-20T09:00:00Z",source:"other-window",status:"ok",approximate:false}});
    tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error);
   })}finally{db.close()}
  },key);
  const conflictingCsv="username,followers,following,checked_at,source,status,approximate\n"+
   "new.user,1500,750,2026-10-19T09:00:00Z,fixture,ok,false\n";
  const importCounts=async content=>page.evaluate(async content=>window.igcCountsImportFile({files:[{text:async()=>content}],value:"race"}),content);
  await importCounts(conflictingCsv);
  assert.equal((await idbRecord("new.user"))?.followers,"1600","Stale page must not overwrite newer durable latest");
  await importCounts(conflictingCsv);
  assert.equal((await idbRecord("new.user"))?.followers,"1600","Retry must refresh durable evidence");
  assert.equal(await page.evaluate(()=>window.igcCountsGetRecord("new.user")?.followers),"1600","UI must read recovered latest");
  assert((await historyFor("new.user")).some(r=>r.followers==="1500"),"Older successful observation remains in history");
  await importCounts("username,followers,following,checked_at,source,status,approximate\nnew.user,1700,850,2026-10-21T09:00:00Z,fixture,ok,false\n");
  assert.equal((await idbRecord("new.user"))?.followers,"1700","Fresh measurement may advance latest");
  // Real IndexedDB must not retain a contradictory winning observation or
  // allow CSV row order to determine the latest projection.
  const historyBeforeTie=JSON.stringify(await historyFor("new.user"));
  const latestBeforeTie=JSON.stringify(await idbRecord("new.user"));
  const tieHeader="username,followers,following,checked_at,source,status,approximate\n";
  const tieA="new.user,1800,850,2026-10-22T09:00:00Z,fixture,ok,false\n";
  const tieB="new.user,1900,850,2026-10-22T09:00:00Z,fixture,ok,false\n";
  for(const body of [tieA+tieB,tieB+tieA,"new.user,9999,850,2026-10-21T09:00:00Z,fixture,ok,false\n"]){
   await importCounts(tieHeader+body);
   assert.equal(JSON.stringify(await idbRecord("new.user")),latestBeforeTie,"Ambiguous current or batch latest must preserve IndexedDB latest");
   assert.equal(JSON.stringify(await historyFor("new.user")),historyBeforeTie,"Ambiguous latest must preserve the dated IndexedDB ledger");
   assert.match(await page.locator("#igcCountsFootnote").innerText(),/conflicting latest/i);
  }
  const other=key+"__different-instagram";
  const alien=await page.evaluate(async scope=>{
   const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_profile_counts_v2");
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   try{return await new Promise((res,rej)=>{
    const q=db.transaction("records","readonly").objectStore("records").index("scope").count(IDBKeyRange.only(scope));
    q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})}
   finally{db.close()}
  },other);
  assert.equal(alien,0,"Records from another Instagram account must not be mixed");
  await page.reload({waitUntil:"domcontentloaded"});
  await page.evaluate(()=>window.igcCountsStorageReady());
  assert.equal((await idbRecord("new.user"))?.followers,"1700","Persisted latest survives browser reload");
  assert.equal((await historyFor("new.user")).length,6,"Historical snapshots including concurrent observations survive reload");
  // Previously the offline audit fallback silently retained only 12,000.
  // Reconcile every recoverable old event without deleting the old backup.
  await page.evaluate(()=>{
   const events=Array.from({length:12031},(_,i)=>({
    id:"legacy-audit-"+i,ts:1700000000000+i,username:"audit"+i,
    action:"reviewed",deviceId:"old-device",deviceType:"desktop",
    module:"review",meta:{}
   }));
   localStorage.setItem("igc_v12026_audit_events_fallback",JSON.stringify(events));
  });
  await page.reload({waitUntil:"domcontentloaded"});
  const auditCount=await page.evaluate(async()=>{
   const start=Date.now();
   while(Date.now()-start<20000){
    const db=await new Promise((res,rej)=>{const q=indexedDB.open("ig_cleaner_cross_device_audit",1);
     q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
    let n=0;
    try{n=await new Promise((res,rej)=>{
     const q=db.transaction("events","readonly").objectStore("events").count();
     q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})}
    finally{db.close()}
    if(n>=12031)return n;
    await new Promise(r=>setTimeout(r,400));
   }
   return 0;
  });
  assert(auditCount>=12031,"Legacy audit lost events above the previous 12k cutoff: "+auditCount);
  assert(await page.evaluate(()=>localStorage.getItem("igc_v12026_audit_events_fallback")!==null),
   "Audit fallback backup was destroyed during reconciliation");
  assert(errors.filter(e=>/igcCounts|IndexedDB/.test(e)).length===0,
   "Unexpected application errors: "+errors.join(" | "));
  console.log("PASS: account-scoped IndexedDB migration, backup, durable CSV, reload");
  await ctx.close();
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
