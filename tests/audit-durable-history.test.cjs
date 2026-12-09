"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const script=html.match(/<script id="igc-v12026-cross-device-audit-js">([\s\S]*?)<\/script>/)[1];
const source=script.slice(script.indexOf("const DB_NAME="),script.indexOf("function saveActive("));
const fallback="igc_v12026_audit_events_fallback",session="igc_v12027_supabase_session";
const row=(id,extra={})=>({id,ts:1000,action:"reviewed",username:id,module:"main",deviceId:"fixture",decision:"old",...extra});
function fixture({initial=[],saved=null}={}){
 const registry={owner:"owner-a",active:"legacy",generation:0},raw=new Map(),disk=new Map(initial.map(x=>[x.id,x]));
 const control={failRead:false,failGet:false,failWrite:false,denyFallback:false,ignoreFallback:false,failAt:Infinity,beforeCommit:null},errors=[],renders=[];
 raw.set(session,JSON.stringify({user:{email:"a@example.test"}}));
 raw.set("igc_v12026_device_identity",JSON.stringify({id:"fixture",type:"desktop",label:"Fixture"}));
 if(saved!==null)raw.set(fallback,saved);
 const storage={
  getItem:k=>raw.get(k)??null,
  setItem(k,v){if(k===fallback&&control.denyFallback)throw Error("QuotaExceeded");if(k===fallback&&control.ignoreFallback)return;raw.set(k,String(v))},
  removeItem:k=>raw.delete(k)
 };
 const db={close(){},transaction(_store,mode){
  const pending=[],tx={error:null,aborted:false,abort(){this.aborted=true}};
  tx.objectStore=()=>({
   put(x){if(pending.length>=control.failAt)throw Error("write interrupted");pending.push(x)},
   get(id){const q={result:disk.get(id)};Promise.resolve().then(()=>{if(control.failGet){q.error=Error("fixture ID read denied");q.onerror?.();return}q.onsuccess?.()});return q},
   getAll(){const q={result:[...disk.values()]};Promise.resolve().then(()=>{if(control.failRead){q.error=Error("fixture history read denied");q.onerror?.();return}q.onsuccess?.();tx.oncomplete?.()});return q}
  });
  if(mode==="readwrite")Promise.resolve().then(()=>Promise.resolve().then(()=>{
   if(control.beforeCommit){const fn=control.beforeCommit;control.beforeCommit=null;fn()}
   if(tx.aborted){tx.onabort?.();return}
   if(control.failWrite){tx.error=Error("disk denied");tx.onerror?.();return}
   for(const x of pending)disk.set(x.id,x);
   tx.oncomplete?.();
  }));
  return tx;
 }};
 const indexedDB={open(){const q={result:db};Promise.resolve().then(()=>q.onsuccess?.());return q}};
 const window={IGC_INSTAGRAM_PROFILES:registry};
 const api=new Function("window","localStorage","indexedDB","cleanUsername","msg","console","scheduleRender","render",
  "activeFocusBatch","activeExtraReviewBatch","reviewedMeta","pendingReviewedMeta","document",
  source+"\nreturn {A,add,addReviewEvent,mergeAuditRows,load};")(
  window,storage,indexedDB,v=>String(v||"").toLowerCase(),m=>errors.push(m),
  {error:m=>errors.push(m)},()=>renders.push("scheduled"),()=>renders.push("render"),
  null,null,{}, {}, {querySelector:()=>null});
 return {...api,control,raw,disk,registry,errors,renders,window};
}
(async()=>{
 // Unreadable primary storage must never become a ready empty/partial log.
 for(const saved of [null,JSON.stringify([row("fallback-only")])]){
  const inaccessible=fixture({initial:[row("durable-only")],saved});
  inaccessible.control.failRead=true;
  assert.equal(await inaccessible.load(),false);
  assert.equal(inaccessible.A.ready,false);
  assert.equal(inaccessible.disk.size,1);
  assert.equal(inaccessible.raw.get(fallback)??null,saved);
  await assert.rejects(inaccessible.add(row("unsafe")),/not ready/);
  inaccessible.control.failRead=false;
  assert.equal(await inaccessible.load(),true);
  assert.equal(inaccessible.A.ready,true);
  assert.equal(inaccessible.A.events.length,saved===null?1:2);
 }
 // After a good load, an unreadable durable ID must not permit fallback
 // publication or a false completion; a later successful reload recovers.
 const lost=fixture({initial:[row("durable-only")]});
 await lost.load();lost.control.failGet=true;lost.control.failRead=true;
 await assert.rejects(lost.add(row("unsafe")),/history read denied/);
 assert.equal(lost.A.ready,false);assert.equal(lost.disk.size,1);
 assert.equal(lost.raw.has(fallback),false);
 lost.control.failGet=false;lost.control.failRead=false;
 assert.equal(await lost.load(),true);assert.equal(lost.A.events.length,1);
 // Failed transactional ID lookup followed by readable durable collision:
 // the independent read still vetoes fallback, even if RAM lacks that ID.
 const lateUnread=fixture();await lateUnread.load();
 lateUnread.disk.set("late",row("late",{decision:"other"}));
 lateUnread.control.failGet=true;
 await assert.rejects(lateUnread.mergeAuditRows([row("new"),row("late")]),/Conflicting audit event identity/);
 assert.equal(lateUnread.raw.has(fallback),false);assert.equal(lateUnread.disk.size,1);
 assert.equal(lateUnread.A.events.length,0);
 const f=fixture({initial:[row("original")]});
 await f.load();assert.equal(f.A.ready,true);assert.equal(f.A.events.length,1);
 f.control.failWrite=true;f.control.denyFallback=true;
 const before=JSON.stringify(f.A.events);
 await assert.rejects(f.add(row("unsaved")),/QuotaExceeded/);
 assert.equal(JSON.stringify(f.A.events),before);assert.equal(f.disk.size,1);assert.equal(f.raw.has(fallback),false);
 f.control.failWrite=false;f.control.denyFallback=false;
 await f.add(row("saved"));assert.equal(f.disk.size,2);assert.equal(f.A.events.length,2);
 await Promise.all([f.add(row("repeat")),f.add(row("repeat"))]);
 assert.equal(f.A.events.filter(x=>x.id==="repeat").length,1);assert.equal(f.disk.size,3);
 const bad=JSON.stringify(f.A.events);
 for(const rows of [[row("bad",{ts:0})],[row("dup"),row("dup")],[{ts:1000,action:"reviewed"}]]){
  await assert.rejects(f.mergeAuditRows(rows),/Invalid or duplicate/);
  assert.equal(JSON.stringify(f.A.events),bad);
 }
 f.control.failWrite=true;f.control.denyFallback=true;
 await assert.rejects(f.mergeAuditRows([row("remote")]),/QuotaExceeded/);
 assert.equal(JSON.stringify(f.A.events),bad);
 f.control.denyFallback=false;
 await f.mergeAuditRows([row("remote")]);assert.equal(f.A.events.length,4);
 assert.equal(JSON.parse(f.raw.get(fallback))[0].id,"remote");
 f.control.failWrite=false;
 await Promise.all([f.mergeAuditRows([row("remote-2")]),f.mergeAuditRows([row("remote-3")])]);
 assert.equal(f.A.events.length,6);
 // Immutable event IDs: exact replays are accepted, contradictory rows
 // cannot change the original bytes or make a partial merge.
 const historic=f.A.events.find(e=>e.id==="remote-2");
 const exact=await f.mergeAuditRows([historic]);
 assert.equal(exact.count,1);
 const beforeConflict=JSON.stringify(f.A.events),diskBeforeConflict=f.disk.size;
 await assert.rejects(f.mergeAuditRows([row("new-but-not-committed"),{...historic,action:"opened"}]),/Conflicting audit event identity/);
 assert.equal(JSON.stringify(f.A.events),beforeConflict);assert.equal(f.disk.size,diskBeforeConflict);
 await assert.rejects(f.add({...historic,decision:"different"}),/Conflicting audit event identity/);
 assert.equal(JSON.stringify(f.A.events),beforeConflict);
 const metaRow=row("meta-order",{meta:{nested:{z:1,a:2},x:3}});
 await f.mergeAuditRows([metaRow]);
 const metaReplay=row("meta-order",{meta:{x:3,nested:{a:2,z:1}}});
 assert.equal((await f.mergeAuditRows([metaReplay])).count,1);
 assert.equal(f.A.events.filter(e=>e.id==="meta-order").length,1);
 const old=JSON.stringify(f.A.events),oldFallback=f.raw.get(fallback);
 f.control.failWrite=true;
 f.control.beforeCommit=()=>{f.registry.active="ig_other_account";f.registry.generation++};
 await assert.rejects(f.add(row("cross")),/workspace changed/);
 assert.equal(JSON.stringify(f.A.events),old);assert.equal(f.raw.get(fallback),oldFallback);
 f.registry.active="legacy";f.registry.generation++;
 await assert.rejects(f.add(row("aba")),/not ready/);
 assert.equal(JSON.stringify(f.A.events),old);
 // Same email in signed-out config and subsequent login is still one scope.
 const same=fixture();
 same.raw.delete(session);
 same.raw.set("igc_v12027_supabase_config",JSON.stringify({email:"a@example.test"}));
 await same.load();assert.equal(same.A.ready,true);
 same.raw.set(session,JSON.stringify({user:{email:"A@example.test"}}));
 await same.add(row("same-owner"));assert.equal(same.disk.size,1);
 same.raw.set(session,JSON.stringify({user:{email:"b@example.test"}}));
 await assert.rejects(same.add(row("different-owner")),/not ready/);
 assert.equal(same.disk.size,1);
 // Same event ID in IndexedDB and fallback may never hide a contradiction.
 const collision=fixture({initial:[row("shared")],saved:JSON.stringify([row("shared",{decision:"different"}),row("unrelated")])});
 const collisionBytes=collision.raw.get(fallback);
 await collision.load();assert.equal(collision.A.ready,false);
 assert.equal(collision.raw.get(fallback),collisionBytes);assert.equal(collision.disk.size,1);
 assert.equal(collision.disk.get("shared").decision,"old");
 await assert.rejects(collision.add(row("unsafe-after-collision")),/not ready/);
 const exactCopies=fixture({initial:[row("shared")],saved:JSON.stringify([row("shared"),row("unrelated")])});
 await exactCopies.load();assert.equal(exactCopies.A.ready,true);assert.equal(exactCopies.A.events.length,2);
 assert.equal(exactCopies.disk.size,2);
 // A second client wrote the durable ID after this client loaded.
 const late=fixture();await late.load();late.disk.set("late",row("late",{decision:"other"}));
 await assert.rejects(late.mergeAuditRows([row("unrelated"),row("late")]),/Conflicting audit event identity/);
 assert.equal(late.disk.size,1);assert.equal(late.disk.get("late").decision,"other");
 assert.equal(late.A.events.length,0);assert.equal(late.raw.has(fallback),false);
 await late.mergeAuditRows([row("late",{decision:"other"})]);assert.equal(late.disk.size,1);assert.equal(late.A.events.length,1);
 // Stale fallback is also immutable before IndexedDB or fallback writes.
 const lateFallback=fixture();await lateFallback.load();
 const savedLate=JSON.stringify([row("late",{decision:"other"})]);lateFallback.raw.set(fallback,savedLate);
 await assert.rejects(lateFallback.mergeAuditRows([row("unrelated"),row("late")]),/Conflicting audit event identity/);
 assert.equal(lateFallback.disk.size,0);assert.equal(lateFallback.raw.get(fallback),savedLate);
 lateFallback.control.failWrite=true;
 await assert.rejects(lateFallback.mergeAuditRows([row("late")]),/Conflicting audit event identity/);
 assert.equal(lateFallback.raw.get(fallback),savedLate);assert.equal(lateFallback.A.events.length,0);
 const noReadback=fixture();await noReadback.load();noReadback.control.failWrite=true;noReadback.control.ignoreFallback=true;
 await assert.rejects(noReadback.add(row("not-saved")),/persistence could not be confirmed/);
 assert.equal(noReadback.A.events.length,0);assert.equal(noReadback.raw.has(fallback),false);
 const damaged=fixture({saved:'{"bad":true}'});
 await damaged.load();assert.equal(damaged.A.ready,false);
 await assert.rejects(damaged.add(row("unsafe")),/not ready/);
 assert.equal(damaged.raw.get(fallback),'{"bad":true}');assert.equal(damaged.disk.size,0);
 const reconciliation=fixture({initial:[row("db-only")],saved:JSON.stringify([row("fallback-only")])});
 reconciliation.control.failWrite=true;
 await reconciliation.load();assert.equal(reconciliation.A.ready,true);
 assert.equal(reconciliation.A.events.length,2);assert.equal(reconciliation.disk.size,1);
 assert(reconciliation.errors.length>0);
 // A changed decision and its Reviewed evidence are one durable transaction.
 const g=fixture({initial:[row("previous",{username:"profile",decision:"old"})]});
 await g.load();
 g.control.failAt=1;g.control.denyFallback=true;
 await assert.rejects(g.addReviewEvent("profile",{kind:"main",decision:"new"}),/QuotaExceeded/);
 assert.equal(g.disk.size,1);assert.equal(g.A.events.length,1);
 g.control.failAt=Infinity;g.control.denyFallback=false;
 await g.addReviewEvent("profile",{kind:"main",decision:"new"});
 assert.equal(g.disk.size,3);assert.equal(g.A.events.length,3);
 assert.equal(g.A.events.filter(x=>x.action==="decision_changed").length,1);
 assert.equal(g.A.events.filter(x=>x.action==="reviewed"&&x.decision==="new").length,1);
 console.log("PASS: durable audit writes, fallback corruption and quota, serialized merge, A-B-A, atomic changed decision + Reviewed");
})().catch(e=>{console.error(e);process.exitCode=1});
