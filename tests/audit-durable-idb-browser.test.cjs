"use strict";
// Exercise the actual built app against real IndexedDB in an isolated Chromium
// context. Never open Instagram or use a real login; all rows are fixtures.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const {pathToFileURL}=require("node:url");
const {chromium}=require("playwright");
(async()=>{
 const file=path.resolve(process.argv[2]||"");
 assert(file.endsWith(".html")&&fs.existsSync(file),"Pass built standalone HTML");
 const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
 try{
  const context=await browser.newContext({viewport:{width:1366,height:900}});
  await context.route("**/*",r=>r.request().url().startsWith("file:")?r.continue():r.abort("blockedbyclient"));
  const page=await context.newPage();
  await page.goto(pathToFileURL(file).href,{waitUntil:"domcontentloaded",timeout:60000});
  await page.waitForFunction(()=>window.igcAuditDebugState?.ready===true,null,{timeout:15000});
  assert.equal(await page.evaluate(()=>window.IGC_INSTAGRAM_PROFILES.active),"legacy");
  const result=await page.evaluate(async()=>{
   const row=(id,decision="old")=>({id,ts:1000,username:"fixture.profile",action:"reviewed",module:"main",deviceId:"fixture",decision});
   const write=async(value)=>{
    const db=await new Promise((res,rej)=>{const q=window.indexedDB.open("ig_cleaner_cross_device_audit",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
    try{await new Promise((res,rej)=>{const tx=db.transaction("events","readwrite");tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error);tx.objectStore("events").put(value)})}finally{db.close()}
   };
   const read=async()=>{
    const db=await new Promise((res,rej)=>{const q=window.indexedDB.open("ig_cleaner_cross_device_audit",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
    try{return await new Promise((res,rej)=>{const q=db.transaction("events","readonly").objectStore("events").getAll();q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})}finally{db.close()}
   };
   const first="fixture-late-id",other="fixture-unrelated-id";
   await write(row(first,"other-window"));
   let rejected=false;
   try{await window.igcAuditMergeRemoteEvents([row(other),row(first)])}catch(e){rejected=/Conflicting audit event identity/.test(e.message)}
   const afterConflict=await read();
   const fallbackBefore=window.localStorage.getItem("igc_v12026_audit_events_fallback");
   // Exact replay of the externally written record is safe and idempotent.
   await window.igcAuditMergeRemoteEvents([row(first,"other-window")]);
   const afterReplay=await read();
   const published=window.igcAuditGetEvents().filter(e=>e.id===first);
   const fallback=JSON.stringify([row(first,"contradiction"),row("fixture-fallback-only")]);
   window.localStorage.setItem("igc_v12026_audit_events_fallback",fallback);
   return {rejected,conflictDecision:afterConflict.find(e=>e.id===first)?.decision,
    unrelated:afterConflict.some(e=>e.id===other),fallbackBefore,
    replayCount:afterReplay.filter(e=>e.id===first).length,published:published.map(e=>e.decision),fallback};
  });
  assert.equal(result.rejected,true,"A durable conflicting ID must abort the complete transaction");
  assert.equal(result.conflictDecision,"other-window");assert.equal(result.unrelated,false);
  assert.equal(result.fallbackBefore,null,"Conflict must not downgrade into fallback");
  assert.equal(result.replayCount,1);assert.deepEqual(result.published,["other-window"]);
  await page.reload({waitUntil:"domcontentloaded"});
  await page.waitForFunction(()=>/Conflicting audit event identity/.test(window.IGC_AUDIT_STORAGE_ERROR||""),null,{timeout:15000});
  const recovered=await page.evaluate(async()=>{
   window.igcAuditRender();
   const db=await new Promise((res,rej)=>{const q=window.indexedDB.open("ig_cleaner_cross_device_audit",1);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)});
   let rows;
   try{rows=await new Promise((res,rej)=>{const q=db.transaction("events","readonly").objectStore("events").getAll();q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})}finally{db.close()}
   return {ready:window.igcAuditDebugState.ready,events:window.igcAuditGetEvents().length,
    count:document.querySelector("#igcAuditCount")?.textContent,
    body:document.querySelector("#igcAuditBody")?.textContent,
    fallback:window.localStorage.getItem("igc_v12026_audit_events_fallback"),
    decision:rows.find(e=>e.id==="fixture-late-id")?.decision,
    copied:rows.some(e=>e.id==="fixture-fallback-only")};
  });
  assert.equal(recovered.ready,false);assert.equal(recovered.events,0);
  assert.match(recovered.count,/unknown/i);assert.match(recovered.body,/unavailable/i);
  assert.equal(recovered.fallback,result.fallback);assert.equal(recovered.decision,"other-window");
  assert.equal(recovered.copied,false,"Contradictory hydration must not copy unrelated fallback evidence");
  console.log("PASS: real Chromium IndexedDB conflict abort, idempotent replay, reload conflict and unknown UI");
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
