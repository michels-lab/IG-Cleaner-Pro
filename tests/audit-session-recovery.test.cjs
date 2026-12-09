"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const script=html.match(/<script id="igc-v12026-cross-device-audit-js">([\s\S]*?)<\/script>/)[1];
const source=script.slice(script.indexOf("const DB_NAME="),script.indexOf("function filtered()"));
const KEY="igc_v12026_active_audit_session",FALLBACK="igc_v12026_audit_events_fallback";
const event=(u,id=u,extra={})=>({id,username:u,ts:1000,action:"reviewed",deviceType:"desktop",module:"main",...extra});
const input=[event("one"),event("two"),event("ONE","duplicate"),event("own.profile"),event("bad/path")];
const cohort={id:"old-audit",createdAt:1000,openedAt:1000,label:"saved",originDevice:"desktop",usernames:["one","two"],originEventIds:["one","two"]};
function fixture({raw=new Map(),disk=new Map(),saved}={}){
 const registry={owner:"a",active:"legacy",generation:0,accounts:[{account_key:"legacy",username:"own.profile"}]};
 const ctrl={denySave:false,denyRemove:false,failRead:false,failGet:false,failDb:false,denyFallback:false,failAt:Infinity,beforeCommit:null},opened=[],alerts=[];
 raw.set("igc_v12027_supabase_session",JSON.stringify({user:{email:"a@example.test"}}));
 raw.set("igc_v12026_device_identity",JSON.stringify({id:"fixture",type:"desktop",label:"Fixture"}));
 if(saved!==undefined)raw.set(KEY,saved);
 const storage={
  getItem:k=>raw.get(k)??null,
  setItem(k,v){if((k===KEY&&ctrl.denySave)||(k===FALLBACK&&ctrl.denyFallback))throw Error("Quota denied");raw.set(k,String(v))},
  removeItem(k){if(k===KEY&&ctrl.denyRemove)throw Error("Remove denied");raw.delete(k)}
 };
 const db={close(){},transaction(_,mode){
  const pending=[],tx={error:null,aborted:false,abort(){this.aborted=true}};
  tx.objectStore=()=>({
   put(x){if(pending.length>=ctrl.failAt)throw Error("partial disk failure");pending.push(x)},
   get(id){const q={result:disk.get(id)};Promise.resolve().then(()=>{if(ctrl.failGet){q.error=Error("fixture ID read denied");q.onerror?.();return}q.onsuccess?.()});return q},
   getAll(){const q={result:[...disk.values()]};Promise.resolve().then(()=>{if(ctrl.failRead){q.error=Error("fixture history read denied");q.onerror?.();return}q.onsuccess?.();tx.oncomplete?.()});return q}
  });
  if(mode==="readwrite")Promise.resolve().then(()=>Promise.resolve().then(()=>{
   if(ctrl.beforeCommit){const f=ctrl.beforeCommit;ctrl.beforeCommit=null;f()}
   if(tx.aborted){tx.onabort?.();return}
   if(ctrl.failDb){tx.error=Error("disk denied");tx.onerror?.();return}
   for(const x of pending)disk.set(x.id,x);
   tx.oncomplete?.();
  }));
  return tx;
 }};
 const window={IGC_INSTAGRAM_PROFILES:registry};
 const api=new Function("window","localStorage","indexedDB","cleanUsername","msg","console","render","nativeOpen","setTimeout","clearTimeout",
  source+"\nreturn {A,load,startAuditFromEvents};")(
  window,storage,{open(){const q={result:db};Promise.resolve().then(()=>q.onsuccess?.());return q}},
  u=>String(u||"").toLowerCase(),m=>alerts.push(m),{error:m=>alerts.push(m),warn:m=>alerts.push(m)},
  ()=>{},url=>{opened.push(url);return null},()=>0,()=>{});
 return {...api,window,registry,raw,disk,ctrl,opened,alerts};
}
(async()=>{
 // A frozen cohort must survive an unavailable primary history and
 // may only resume/complete after the original evidence is readable again.
 const recovering=fixture({saved:JSON.stringify(cohort),disk:new Map([["one",event("one")],["two",event("two")]])});
 recovering.ctrl.failRead=true;
 assert.equal(await recovering.load(),false);
 assert.equal(await recovering.window.igcAuditCompleteActive(),false);
 assert.equal(await recovering.window.igcAuditReopenActive(),false);
 assert.equal(await recovering.window.igcAuditCancelActive(),false);
 assert.equal(recovering.raw.get(KEY),JSON.stringify(cohort));assert.equal(recovering.opened.length,0);
 recovering.ctrl.failRead=false;
 assert.equal(await recovering.load(),true);assert.equal(recovering.A.active.id,cohort.id);
 recovering.ctrl.failGet=true;recovering.ctrl.failRead=true;
 assert.equal(await recovering.window.igcAuditCompleteActive(),false);
 assert.equal(recovering.A.ready,false);assert.equal(recovering.raw.get(KEY),JSON.stringify(cohort));
 assert.equal(recovering.disk.size,2);assert.equal(recovering.raw.has(FALLBACK),false);
 recovering.ctrl.failGet=false;recovering.ctrl.failRead=false;
 assert.equal(await recovering.load(),true);
 assert.equal(await recovering.window.igcAuditCompleteActive(),true);
 assert.equal(recovering.raw.has(KEY),false);
 assert.equal(recovering.A.events.filter(e=>e.action==="audited").length,2);
 const f=fixture();await f.load();assert.equal(f.A.ready,true);
 f.ctrl.denySave=true;
 const denied=await f.startAuditFromEvents(input,"fixture","desktop",20);
 assert.equal(f.opened.length,0,"Denied durable session must not open profiles");
 assert.equal(f.A.active,null);assert.equal(f.raw.has(KEY),false);assert.equal(f.disk.size,0);
 assert.equal(denied,false);
 f.ctrl.denySave=false;assert.equal(await f.startAuditFromEvents(input,"fixture","desktop",20),true);
 const active=f.A.active,bytes=f.raw.get(KEY);
 assert.equal(active.usernames.join(","),"one,two");assert.equal(f.opened.length,2);
 assert.equal(f.A.events.filter(e=>e.action==="audit_opened").length,0);
 assert.equal(f.A.events.filter(e=>e.action==="audit_open_requested"&&e.meta.verified===false).length,2);
 assert.equal(await f.startAuditFromEvents(input,"replace","desktop",20),false);
 assert.equal(f.raw.get(KEY),bytes);assert.equal(f.opened.length,2);
 f.ctrl.denyRemove=true;assert.equal(await f.window.igcAuditCancelActive(),false);
 assert.equal(f.A.active.id,active.id);assert.equal(f.raw.get(KEY),bytes);
 f.ctrl.denyRemove=false;f.ctrl.failAt=1;f.ctrl.denyFallback=true;
 assert.equal(await f.window.igcAuditCompleteActive(),false);
 assert.equal(f.raw.get(KEY),bytes);assert.equal(f.A.events.filter(e=>e.action==="audited").length,0);assert.equal(f.disk.size,3);
 f.ctrl.failAt=Infinity;f.ctrl.denyFallback=false;f.ctrl.denyRemove=true;
 assert.equal(await f.window.igcAuditCompleteActive(),false);
 assert.equal(f.raw.get(KEY),bytes);assert.equal(f.disk.size,6);
 assert.equal(f.A.events.filter(e=>e.action==="audited").length,2);
 assert.equal(await f.window.igcAuditReopenActive(),false);assert.equal(f.opened.length,2);
 assert.equal(await f.window.igcAuditCancelActive(),false);
 // Crash/reload after durable completion, before active-state deletion.
 const restarted=fixture({raw:f.raw,disk:f.disk});await restarted.load();
 assert.equal(restarted.A.active.id,active.id);
 assert.equal(await restarted.window.igcAuditCompleteActive(),true);
 assert.equal(restarted.raw.has(KEY),false);assert.equal(restarted.disk.size,6);
 assert.equal(restarted.A.events.filter(e=>e.action==="audit_session_completed").length,1);
 assert.equal(await restarted.window.igcAuditCompleteActive(),false);
 // Incomplete previous write remains recoverable and does not open anything.
 const legacy=fixture({saved:JSON.stringify(cohort),disk:new Map([["old-first",event("one","old-first",{action:"audited",module:"audit",batchId:cohort.id,originEventId:"one"})]])});
 await legacy.load();assert.equal(await legacy.window.igcAuditCompleteActive(),true);
 assert.equal(legacy.disk.size,3);assert.equal(legacy.disk.has("old-first"),true);
 assert.equal(legacy.opened.length,0);
 for(const invalid of ["{bad",JSON.stringify({...cohort,usernames:["one","ONE"]}),JSON.stringify({...cohort,originEventIds:[]})]){
  const g=fixture({saved:invalid});await g.load();
  assert.equal(g.A.ready,true);assert.equal(await g.startAuditFromEvents(input,"fixture","desktop",20),false);
  assert.equal(g.raw.get(KEY),invalid);assert.equal(g.disk.size,0);assert.equal(g.opened.length,0);
 }
 const foreign=fixture({saved:JSON.stringify(cohort)});await foreign.load();
 const replacement=JSON.stringify({...cohort,id:"another-window"});
 foreign.raw.set(KEY,replacement);
 assert.equal(await foreign.window.igcAuditCompleteActive(),false);
 assert.equal(foreign.raw.get(KEY),replacement);assert.equal(foreign.disk.size,0);
 const aba=fixture();await aba.load();
 aba.ctrl.beforeCommit=()=>{aba.registry.active="ig_other";aba.registry.generation++;aba.registry.active="legacy";aba.registry.generation++};
 assert.equal(await aba.startAuditFromEvents(input,"fixture","desktop",20),false);
 assert.equal(aba.opened.length,0);assert.equal(aba.raw.has(KEY),true);
 assert.equal(await aba.window.igcAuditCompleteActive(),false);
 // A cancel queued during completion must not clear a different cohort.
 const simultaneous=fixture({saved:JSON.stringify(cohort)});await simultaneous.load();
 const both=await Promise.all([simultaneous.window.igcAuditCompleteActive(),simultaneous.window.igcAuditCancelActive()]);
 assert.equal(both.join(","),"true,false");assert.equal(simultaneous.disk.size,3);
 const conflicting=fixture({saved:JSON.stringify(cohort),disk:new Map([["wrong",event("one","wrong",{action:"audited",module:"audit",batchId:cohort.id,originEventId:"wrong"})]])});
 await conflicting.load();assert.equal(await conflicting.window.igcAuditCompleteActive(),false);
 assert.equal(conflicting.disk.size,1);assert.equal(conflicting.raw.get(KEY),JSON.stringify(cohort));
 // Legacy historical log must not change the original Reviewed timestamp.
 const previous=event("one","original-review",{ts:1234});
 const confirmed=fixture({saved:JSON.stringify(cohort),disk:new Map([[previous.id,previous]])});
 await confirmed.load();assert.equal(await confirmed.window.igcAuditCompleteActive(),true);
 assert.equal(confirmed.disk.get(previous.id).ts,1234);assert.equal(confirmed.disk.get(previous.id).action,"reviewed");
 console.log("PASS: frozen audit persistence, explicit requests, own-profile guard, atomic completion, reload cleanup, legacy partial receipts, cross-window/A-B-A and no original review mutation");
})().catch(e=>{console.error(e);process.exitCode=1});
