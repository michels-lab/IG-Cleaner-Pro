"use strict";
// Regression for an offline/older Desktop sending obsolete relationship snapshots.
// Runs production functions under a mocked per-Instagram Supabase REST endpoint.
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const script=html.match(/<script id="igc-v12030-supabase-sync-js">([\s\S]*?)<\/script>/)?.[1];
assert(script,"Missing production cloud sync");
function slice(start,end){
 const a=script.indexOf(start),b=script.indexOf(end,a+start.length);
 assert(a>=0&&b>a,"Missing sync implementation section: "+start);
 return script.slice(a,b);
}
const row=username=>({username,href:"https://www.instagram.com/"+username+"/",timestamp:1234});
const ago=ms=>new Date(Date.now()-ms).toISOString();
function harness(account,deviceType='desktop'){
 const store=new Map(),remote=new Map(),writes=[],renders=[];
 let denyPending=false;
 const ctx={console,Date,Number,String,Math,JSON,Set,Map,Array,
  LS_PENDING_REQUESTS:"pending",msg:()=>{},
  localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){if(k==="pending"&&denyPending)return;store.set(k,v)},removeItem:k=>store.delete(k)},
  window:{},followingRaw:[row("old")],followersRaw:[],pendingRequestsRaw:[],
  followingMap:new Map(),followersMap:new Map(),dataMeta:{},S:{stats:{}},
  currentDevice:()=>({type:deviceType,id:"test-device"}),
  saveDataMeta:()=>store.set("meta",JSON.stringify(ctx.dataMeta)),
  renderSyncedLists:changed=>renders.push([...changed]),ms:s=>Date.parse(s)||0
 };
 ctx.rest=async(q,opts={})=>{
   if(opts.method==="POST"){
     assert(q.startsWith("list_snapshots?on_conflict"));
     for(const incoming of JSON.parse(opts.body)){
       const existing=remote.get(incoming.list_name);
       // Mimic server trigger, which rejects old or equal imported timestamps.
       if(!existing||Date.parse(incoming.captured_at)>Date.parse(existing.captured_at))
         remote.set(incoming.list_name,JSON.parse(JSON.stringify(incoming)));
       writes.push(incoming);
     }
     return null;
   }
   assert(q.startsWith("list_snapshots?select="));
   return [...remote.values()].map(x=>JSON.parse(JSON.stringify(x)));
 };
 ctx.account=account;
 vm.createContext(ctx);
 // Exercise actual account-scoped writer, not a mocked successful return.
 function sourceSlice(start,end){
   const a=html.indexOf(start),b=html.indexOf(end,a+start.length);
   assert(a>=0&&b>a,"Missing production ledger "+start);return html.slice(a,b);
 }
 vm.runInContext(sourceSlice("function igcLocalLedgerScope(){","// Stage protection"),ctx);
 vm.runInContext(sourceSlice("function igcPendingImportScope(){","function pendingLabelMap("),ctx);
 // The production pushListSnapshots function now requires the real shared
 // owner/account/generation fence. Keep this offline list-fixture scoped to
 // a single stable legacy workspace; test its real helper, not a no-op mock.
 vm.runInContext(slice("function sessionOwner(session){","function expiresAtSeconds(session){"),ctx);
 vm.runInContext(slice("function igcCaptureSyncScope(){","async function rest(path,opt={}){"),ctx);
 vm.runInContext(slice("function hash(s){","function renderSyncedLists(changed){"),ctx);
 vm.runInContext(slice("window.igcMarkLocalSnapshotsDirty=function(kinds){","async function pushPreparedBatches(){"),ctx);
 return {ctx,remote,writes,renders,store,denyPending:v=>{denyPending=v}};
}
const snapshot=(x,name,source,capturedAt)=>{
 const payload=source.map(u=>({...row(u),name:"",url:"",fbid:"",source:"",method:""}));
 return {list_name:name,payload,item_count:payload.length,content_hash:x.ctx.hash(JSON.stringify(payload)),
   captured_at:capturedAt,updated_at:capturedAt,source_device:"desktop"};
};
(async()=>{
 // Existing cloud snapshot beats a stale legacy local dataset on first sign-in.
 const old=harness("first");
 old.remote.set("following",snapshot(old,"following",["cloud.new"],ago(120000)));
 assert.equal((await old.ctx.pushListSnapshots()).lists,0);
 assert.equal(old.writes.length,0,"Do not re-upload outdated list with today's timestamp");
 await old.ctx.pullListSnapshots();
 assert.deepEqual(old.ctx.followingRaw.map(r=>r.username),["cloud.new"]);
 assert.equal(old.ctx.dataMeta.following.dirtyAt,undefined);

 // A new explicit manual import is legitimate and must update the cloud.
 old.ctx.followingRaw=[row("fresh.import")];
 old.ctx.window.igcMarkLocalSnapshotsDirty(["following"]);
 assert(old.ctx.dataMeta.following.dirtyAt>0);
 assert.equal((await old.ctx.pushListSnapshots()).lists,1);
 assert.deepEqual(old.writes.map(x=>x.list_name),["following"]);
 await old.ctx.pullListSnapshots();
 assert.deepEqual(old.ctx.followingRaw.map(r=>r.username),["fresh.import"]);
 assert.equal((await old.ctx.pushListSnapshots()).lists,0,"No duplicate upload after sync");

 // An import made earlier than a newer cloud revision must not win.
 const stale=harness("first");
 stale.remote.set("following",snapshot(stale,"following",["new.remote"],new Date(Date.now()+100000).toISOString()));
 stale.ctx.followingRaw=[row("stale.local")];
 stale.ctx.window.igcMarkLocalSnapshotsDirty(["following"]);
 assert.equal((await stale.ctx.pushListSnapshots()).lists,0);
 await stale.ctx.pullListSnapshots();
 assert.deepEqual(stale.ctx.followingRaw.map(r=>r.username),["new.remote"]);

 // A Pending-only ZIP import must not change following/followers timestamps.
 const pending=harness("second");
 pending.ctx.pendingRequestsRaw=[row("pending.new")];
 pending.ctx.window.igcMarkLocalSnapshotsDirty(["pending"]);
 assert(pending.ctx.dataMeta.pending.dirtyAt>0);
 assert.equal(pending.ctx.dataMeta.following,undefined);
 assert.equal((await pending.ctx.pushListSnapshots()).lists,2,
   "Initial empty cloud can accept existing Following plus explicit Pending; Followers remains empty");
 assert.deepEqual(pending.writes.map(x=>x.list_name),["following","pending"]);
 assert.equal(old.ctx.followingRaw[0].username,"fresh.import",
   "Two independent Instagram sessions must never mutate each other's local lists");

 // A verified empty Pending export is a real import, not an absent input:
 // syncing it must remove older Pending accounts instead of resurrecting them.
 const empty=harness("third");
 empty.remote.set("following",snapshot(empty,"following",["old"],ago(90000)));
 empty.remote.set("pending",snapshot(empty,"pending",["stale.pending"],ago(90000)));
 empty.ctx.pendingRequestsRaw=[];
 empty.ctx.window.igcMarkLocalSnapshotsDirty(["pending"]);
 assert.equal((await empty.ctx.pushListSnapshots()).lists,1,
   "Explicit empty Pending import must upload rather than silently skip");
 assert.equal(empty.remote.get("pending").item_count,0);
 await empty.ctx.pullListSnapshots();
 assert.equal(empty.ctx.pendingRequestsRaw.length,0);

 // Reproduction reported by owner: Android still shows 52 historical
 // cloud requests while a newer, explicitly empty HTML Pending import shows 0.
 // A read must not resurrect those 52 before the authorized empty upload.
 const divergent=harness("same-owner-same-instagram");
 const fiftyTwo=Array.from({length:52},(_,i)=>"old.pending."+i);
 // Following is already published; the test must isolate the Pending upload.
 // Otherwise the first-sync fixture legitimately writes Following AND Pending.
 divergent.remote.set("following",snapshot(divergent,"following",["old"],ago(90000)));
 divergent.remote.set("pending",snapshot(divergent,"pending",fiftyTwo,ago(90000)));
 divergent.ctx.pendingRequestsRaw=[];
 divergent.ctx.window.igcMarkLocalSnapshotsDirty(["pending"]);
 await divergent.ctx.pullListSnapshots();
 assert.equal(divergent.ctx.pendingRequestsRaw.length,0,
   "A stale 52-row cloud read must not overwrite verified empty HTML Pending");
 assert.equal(divergent.remote.get("pending").item_count,52,
   "Read-only reconciliation must not silently destroy the older cloud evidence");
 assert.equal((await divergent.ctx.pushListSnapshots()).lists,1,
   "Explicit empty Pending may replace the stale cloud only after successful upload");
 assert.equal(divergent.remote.get("pending").item_count,0);
 await divergent.ctx.pullListSnapshots();
 assert.equal(divergent.ctx.pendingRequestsRaw.length,0);

 // An HTML with no imported Pending is NOT proof of zero. Keep the cloud.
 const noPendingImport=harness("unimported");
 noPendingImport.remote.set("pending",snapshot(noPendingImport,"pending",fiftyTwo,ago(90000)));
 await noPendingImport.ctx.pullListSnapshots();
 assert.equal(noPendingImport.ctx.pendingRequestsRaw.length,52,
   "A missing export must not erase the last known Pending snapshot");

 // Invalid remote shape/count/identity and silent storage denial preserve evidence.
 const invalid=harness("invalid");
 invalid.ctx.pendingRequestsRaw=[row("keep.pending")];
 invalid.store.set("pending",JSON.stringify(invalid.ctx.pendingRequestsRaw));
 const original=invalid.store.get("pending");
 for(const bad of [{payload:null,item_count:0},{payload:[],item_count:1},
    {payload:[row("dup"),row("DUP")],item_count:2},
    ...[true,null,"1",8640000000000001].map(timestamp=>({payload:[{...row("wrong.date"),timestamp}],item_count:1}))]){
   invalid.remote.set("pending",{...snapshot(invalid,"pending",[],ago(1000)),...bad});
   await invalid.ctx.pullListSnapshots();
   assert.equal(invalid.store.get("pending"),original);
   assert.equal(invalid.ctx.pendingRequestsRaw[0].username,"keep.pending");
   assert.equal(invalid.ctx.dataMeta.pending,undefined);
 }
 invalid.remote.set("pending",snapshot(invalid,"pending",["new.pending"],ago(100)));
 invalid.denyPending(true);
 await invalid.ctx.pullListSnapshots();
 assert.equal(invalid.store.get("pending"),original);
 assert.equal(invalid.ctx.pendingRequestsRaw[0].username,"keep.pending");
 assert.equal(invalid.ctx.dataMeta.pending,undefined);
 invalid.denyPending(false);
 await invalid.ctx.pullListSnapshots();
 assert.equal(invalid.ctx.pendingRequestsRaw[0].username,"new.pending");
 assert.equal(JSON.parse(invalid.store.get("pending"))[0].username,"new.pending");
 assert(invalid.ctx.dataMeta.pending);
 // Native Android Advanced Workspace must never upload stale caches; only
 // explicit imports may travel from Android to Desktop and back.
 const android=harness("android-a","android");
 android.remote.set("following",snapshot(android,"following",["cloud.following"],ago(60000)));
 android.ctx.followingRaw=[row("old.android.cache")];
 assert.equal((await android.ctx.pushListSnapshots()).lists,0,
  "Android must not publish an old WebView cache merely because it differs");
 await android.ctx.pullListSnapshots();
 assert.deepEqual(android.ctx.followingRaw.map(r=>r.username),["cloud.following"]);
 android.ctx.followingRaw=[row("new.android.zip")];
 android.ctx.window.igcMarkLocalSnapshotsDirty(["following"]);
 assert.equal((await android.ctx.pushListSnapshots()).lists,1,
  "An explicitly verified Android ZIP import must reach the cloud");
 assert.equal(android.remote.get("following").source_device,"android");
 assert.equal((await android.ctx.pushListSnapshots()).lists,0,
  "Android must not republish a previously synced import");
 assert.equal(android.remote.get("following").item_count,1);
 android.ctx.pendingRequestsRaw=[];
 android.remote.set("pending",snapshot(android,"pending",["old.unaccepted"],ago(90000)));
 android.ctx.window.igcMarkLocalSnapshotsDirty(["pending"]);
 assert.equal((await android.ctx.pushListSnapshots()).lists,1);
 assert.equal(android.remote.get("pending").item_count,0,
  "A verified empty Android Pending ZIP must clear older cloud Pending");

 // Production imports must mark origin only after a successful parse, not on view refresh.
 assert(html.includes("window.igcMarkLocalSnapshotsDirty?.(['following','followers'])"));
 assert(html.includes("window.igcMarkLocalSnapshotsDirty?.(['pending'])"));
 assert(html.includes("...(newFollowing!==null?['following']:[])"));
 console.log("PASS: no stale list republish; newer imports, independent Pending and Instagram account isolation");
})().catch(e=>{console.error(e);process.exitCode=1});

// Regression: one logical history, even when a temporary IndexedDB outage
// left valid records in the existing fallback key. Execute production code.
async function testLocalSnapshotLedger(html){
 const start=html.indexOf('function snapshotLedgerScope(){'),end=html.indexOf('async function saveCurrent(',start);
 if(start<0||end<0)throw Error('Missing canonical local snapshot ledger');
 const helperStart=html.indexOf('function snapshotCoverage(row){'),helperEnd=html.indexOf('function currentSnapshot(',helperStart);
 if(helperStart<0||helperEnd<0)throw Error('Missing canonical coverage helpers');
 const source=html.slice(helperStart,helperEnd)+html.slice(start,end);
 let checks=0;
 const check=(ok,message)=>{checks++;if(!ok)throw Error(message)};
 const same=(a,b,message)=>check(JSON.stringify(a)===JSON.stringify(b),message);
 const rejects=async(fn,match)=>{let error;try{await fn()}catch(e){error=e}check(!!error&&match.test(String(error.message)), 'Expected rejection '+match+'; got '+String(error?.message))};
 const row=(id,n=1)=>({id:'rel_'+id,savedAt:'2026-12-01T00:00:00Z',following:[['fixture_'+id,n]],followers:[],pending:[],importCount:1});
 function fixture(primary=[],fallback=[]){
  const data=new Map(primary.map(v=>[v.id,v])),p={owner:'u_fixture',active:'ig_fixture_a',generation:1};
  const state={raw:JSON.stringify(fallback),failOpen:false,failWrite:false,silent:false,quota:false,readHook:null,putHook:null,owner:p.owner,closed:0};
  const H={};
  const localStorage={getItem:()=>state.raw,setItem(k,v){if(state.quota)throw Error('fixture quota');if(!state.silent)state.raw=v}};
  const db={close(){state.closed++},transaction(name,mode){
   let aborted=false;
   const tx={abort(){aborted=true;Promise.resolve().then(()=>tx.onabort?.())}};
   function req(read){const q={};Promise.resolve().then(()=>{
    if(aborted)return;
    q.result=read();q.onsuccess?.();
    Promise.resolve().then(()=>{if(!aborted)tx.oncomplete?.()});
   });return q}
   function write(fn){if(state.failWrite){aborted=true;tx.error=Error('fixture transaction refusal');Promise.resolve().then(()=>tx.onerror?.());return}fn()}
   tx.objectStore=()=>({
    getAll:()=>req(()=>{if(state.readHook){const fn=state.readHook;state.readHook=null;fn()}return [...data.values()]}),
    get:id=>req(()=>{if(state.putHook){const fn=state.putHook;state.putHook=null;fn()}return data.get(id)}),
    add:v=>write(()=>data.set(v.id,v)),put:v=>write(()=>data.set(v.id,v)),delete:id=>write(()=>data.delete(id))
   });
   return tx;
  }};
  const openDb=async()=>{if(state.failOpen)throw Error('fixture IndexedDB unavailable');return db};
  let nonce=0;const crypto={getRandomValues(bytes){bytes.fill(0);bytes[15]=++nonce;return bytes}};
  const api=new Function('window','igcOwnerFingerprint','localStorage','openDb','H','SNAP_STORE','SNAP_FALLBACK','refreshSnaps','crypto','igcFollowersComplete',source+';return {dbAll,dbDelete,saveSnap,snapshotReadLedger,snapshotMergeRows}')({IGC_INSTAGRAM_PROFILES:p},()=>state.owner,localStorage,openDb,H,'snapshots','fallback',async()=>{},crypto,v=>v==='complete_or_json'||v==='html');
  return {api,p,state,data,H};
 }
 const a=row('a'),b=row('b');
 const both=fixture([a],[b]);
 same((await both.api.dbAll()).map(x=>x.id),[a.id,b.id],'Fallback must remain visible after DB recovery');
 same(JSON.parse(both.state.raw),[b],'Read must not rewrite fallback');
 const dup=fixture([a],[a]);
 same(await dup.api.dbAll(),[a],'Identical copies deduplicate');
 same(await dup.api.saveSnap(a),a,'Duplicate import must not diverge copies');
 same(JSON.parse(dup.state.raw),[a],'Duplicate fallback unchanged');
 same([...dup.data.values()],[a],'Duplicate primary unchanged');
 await rejects(()=>dup.api.dbDelete(a.id),/both stores/);
 same([...dup.data.values()],[a],'No partial deletion of duplicate');
 const conflict=fixture([a],[row('a',2)]);
 await rejects(()=>conflict.api.dbAll(),/Conflicting snapshot/);
 await rejects(()=>conflict.api.saveSnap(b),/Conflicting snapshot/);
 same([...conflict.data.values()],[a],'Conflict preserves primary');
 same(JSON.parse(conflict.state.raw),[row('a',2)],'Conflict preserves fallback');
 const malformed=fixture([a],[]);malformed.state.raw='not JSON';
 await rejects(()=>malformed.api.dbAll(),/JSON|Unexpected/);
 check(malformed.state.raw==='not JSON','Do not overwrite malformed fallback');
 const repeated=fixture([a],[b]);
 const updated=await repeated.api.saveSnap(b);
 check(updated.importCount===2,'Fallback-only import count increases in original store');
 same([...repeated.data.values()],[a],'Fallback-only write must not create divergent primary copy');
 same(JSON.parse(repeated.state.raw),[updated],'Fallback update verified');
 await repeated.api.dbDelete(b.id);
 same(JSON.parse(repeated.state.raw),[],'Explicit fallback-only delete targets actual store');
 same([...repeated.data.values()],[a],'Explicit fallback delete does not affect primary');
 const seven=Array.from({length:7},(_,i)=>row('f'+i));
 const outage=fixture([],seven);outage.state.failOpen=true;
 same(await outage.api.dbAll(),seven,'Fallback remains available during outage');
 check(outage.H.dbFailed===true,'Outage is explicitly partial, not a complete history');
 await rejects(()=>outage.api.snapshotReadLedger(false),/IndexedDB unavailable/);
 const saved=await outage.api.saveSnap(a);
 same(JSON.parse(outage.state.raw),[saved,...seven],'No silent six-snapshot eviction');
 same(await outage.api.saveSnap(a),saved,'No divergent repeat while IndexedDB is unavailable');
 outage.state.failOpen=false;
 same((await outage.api.dbAll()).map(x=>x.id),[saved.id,...seven.map(x=>x.id)],'Fallback history still visible after recovery');
 check(outage.H.dbFailed===false,'Healthy DB marks full merged view');
 const refusal=fixture([],seven);refusal.state.failOpen=true;refusal.state.silent=true;
 await rejects(()=>refusal.api.saveSnap(a),/fallback changed/);
 same(JSON.parse(refusal.state.raw),seven,'Silent refusal preserves existing fallback bytes');
 refusal.state.silent=false;refusal.state.quota=true;
 await rejects(()=>refusal.api.saveSnap(a),/fixture quota/);
 same(JSON.parse(refusal.state.raw),seven,'Quota cannot evict prior fallback snapshots');
 const primary=fixture([a],[]);
 const result=await primary.api.saveSnap(a);
 check(result.importCount===2,'Primary import count preserved');
 same(primary.data.get(a.id),result,'Primary actual write readback');
 primary.state.failWrite=true;
 const newFallback=await primary.api.saveSnap(b);
 same([...primary.data.values()],[result],'Failed primary write preserves history');
 same(JSON.parse(primary.state.raw),[newFallback],'Verified absence allows a new fallback record');
 await rejects(()=>primary.api.saveSnap(a),/transaction refusal/);
 same(JSON.parse(primary.state.raw),[newFallback],'No divergent fallback for existing primary row');
 primary.state.failWrite=false;
 primary.state.putHook=()=>primary.data.set(a.id,row('a',3));
 await rejects(()=>primary.api.saveSnap(a),/changed before write/);
 same(primary.data.get(a.id),row('a',3),'Concurrent primary write preserved');
 const aba=fixture([a],[b]);aba.state.readHook=()=>aba.p.generation+=2;
 await rejects(()=>aba.api.dbAll(),/workspace changed/);
 same(JSON.parse(aba.state.raw),[b],'A-B-A cannot replace fallback');
 const owner=fixture([a],[b]);owner.state.owner='u_other';
 await rejects(()=>owner.api.saveSnap(b),/owner changed/);
 same([...owner.data.values()],[a],'Owner mismatch cannot write primary');
 const hashCollision=fixture([a],[]);
 const other=row('a',9),persisted=await hashCollision.api.saveSnap(other);
 same(hashCollision.data.get(a.id),a,'A short-signature collision must not replace previous relationship evidence');
 check(persisted.id!==a.id&&persisted.id.startsWith(a.id+'collision'),'Distinct evidence has its own stable identity');
 same(hashCollision.data.get(persisted.id),persisted,'Collision observation is durably stored');
 const repeatedCollision=await hashCollision.api.saveSnap(other);
 check(repeatedCollision.id===persisted.id&&repeatedCollision.importCount===2,'Same collision observation reuses its identity');
 check(hashCollision.data.size===2,'Repeated collision does not create duplicates');
 const collidingFallback=fixture([], [a]);
 const nextFallbackCollision=await collidingFallback.api.saveSnap(other);
 same(JSON.parse(collidingFallback.state.raw),[a],'Collision cannot replace fallback evidence');
 check(nextFallbackCollision.id!==a.id&&collidingFallback.data.has(nextFallbackCollision.id),'Collision against fallback is a separate record');
 const offlineExisting=fixture([a],[]);
 offlineExisting.state.failOpen=true;
 const observation=await offlineExisting.api.saveSnap(a);
 check(observation.id!==a.id&&observation.id.startsWith(a.id+'offline'),'Unavailable primary requires independent observation identity');
 same(await offlineExisting.api.saveSnap(a),observation,'Offline repeat must not produce another record');
 offlineExisting.state.failOpen=false;
 same((await offlineExisting.api.dbAll()).map(x=>x.id),[a.id,observation.id],'Recovery shows both independent observations without conflict');
 same(offlineExisting.data.get(a.id),a,'Offline observation preserves primary evidence');
 const missingPrimary=fixture([],[]);missingPrimary.state.failOpen=true;
 const missingObservation=await missingPrimary.api.saveSnap(a);
 missingPrimary.state.failOpen=false;
 const nowAvailable=await missingPrimary.api.saveSnap(a);
 check(nowAvailable.id===missingObservation.id&&nowAvailable.importCount===2,'Healthy reimport reuses the offline identity when no primary exists');
 const dateRow={...a,lastImportedAt:'2026-12-10T00:00:00Z'};
 const dateGuard=fixture([dateRow],[]);
 await rejects(()=>dateGuard.api.saveSnap({...a,lastImportedAt:'2026-12-09T00:00:00Z'}),/date would regress/);
 same(dateGuard.data.get(a.id),dateRow,'Regressed clock cannot rewrite import provenance');
 const countRow={...a,importCount:'corrupt'};
 const countGuard=fixture([countRow],[]);
 await rejects(()=>countGuard.api.saveSnap(a),/Invalid saved snapshot import count/);
 same(countGuard.data.get(a.id),countRow,'Malformed count remains available for owner reconciliation');
 const restoredFallback=fixture([], [a]);
 same(await restoredFallback.api.snapshotMergeRows([a]),[a.id],'Fallback-only restore returns verified identity');
 same([...restoredFallback.data.values()],[],'Identical fallback restore must not create redundant primary copy');
 same(JSON.parse(restoredFallback.state.raw),[a],'Restore preserves original fallback bytes');
 const continued=await restoredFallback.api.saveSnap(a);
 check(continued.importCount===2,'Fallback reimport after restore still advances import count');
 same([...restoredFallback.data.values()],[],'Reimport stays in the original store');
 const restoredPrimary=fixture([a],[]);
 same(await restoredPrimary.api.snapshotMergeRows([a]),[a.id],'Primary retry idempotent');
 same([...restoredPrimary.data.values()],[a],'Primary retry preserves bytes');
 await restoredPrimary.api.snapshotMergeRows([b]);
 same([...restoredPrimary.data.values()],[a,b],'Missing snapshot restored into primary');
 await rejects(()=>restoredPrimary.api.snapshotMergeRows([row('a',9)]),/Conflicting snapshot identity/);
 same([...restoredPrimary.data.values()],[a,b],'Conflicting restore cannot replace original');
 const restoreDrift=fixture([a],[]);
 restoreDrift.state.putHook=()=>restoreDrift.data.delete(a.id);
 await rejects(()=>restoreDrift.api.snapshotMergeRows([a]),/removed during restore/);
 check(!restoreDrift.data.has(a.id),'Concurrent removal not silently resurrected');
 const restoreAba=fixture([],[]);
 restoreAba.state.putHook=()=>restoreAba.p.generation+=2;
 await rejects(()=>restoreAba.api.snapshotMergeRows([a]),/workspace changed/);
 check(restoreAba.data.size===0,'Late restore cannot write into changed account');
 const restoreRefusal=fixture([],[]);
 restoreRefusal.state.failWrite=true;
 await rejects(()=>restoreRefusal.api.snapshotMergeRows([a]),/transaction refusal/);
 check(restoreRefusal.data.size===0,'Refused restore does not report success');
 const coverage=fixture([{...a,followersEvidence:'html_partial'}],[]);
 const full=await coverage.api.saveSnap({...a,followersEvidence:'complete_or_json'});
 check(full.id!==a.id,'Changing coverage creates distinct observation');
 same(coverage.data.get(a.id),{...a,followersEvidence:'html_partial'},'Original partial provenance is immutable');
 check(coverage.data.size===2,'Both coverage observations retained');
 const empty={...row('empty'),following:[],followers:[],pending:[],followersEvidence:'complete_or_json',
  listCoverage:{following:true,followers:true,pending:true}};
 const emptyLedger=fixture([],[]);
 const persistedEmpty=await emptyLedger.api.saveSnap(empty);
 check(persistedEmpty?.id===empty.id,'A verified empty observation must persist');
 same(emptyLedger.data.get(empty.id),persistedEmpty,'Verified empty readback');
 const unknownEmpty={...empty,id:'rel_unknown',followersEvidence:'unknown',listCoverage:{following:false,followers:false,pending:false}};
 check(await emptyLedger.api.saveSnap(unknownEmpty)===null,'Unproven empty lists must not become observations');
 const changedCoverage={...empty,listCoverage:{following:false,followers:true,pending:true}};
 const distinct=await emptyLedger.api.saveSnap(changedCoverage);
 check(distinct.id!==empty.id,'Per-list coverage changes require an independent observation ID');
 same(emptyLedger.data.get(empty.id),persistedEmpty,'Original per-list coverage remains immutable');
 console.log('PASS: shared local snapshot ledger, '+checks+' directed assertions');
 return checks;
}
testLocalSnapshotLedger(html).catch(e=>{console.error(e);process.exitCode=1});

async function testSnapshotComparisonAuthority(html){
 const start=html.indexOf('function syncCompare(a,b){'),end=html.indexOf('function showList(',start);
 const helperStart=html.indexOf('function snapshotCoverage(row){'),helperEnd=html.indexOf('function currentSnapshot(',helperStart);
 if(helperStart<0||helperEnd<0)throw Error('Missing canonical coverage helpers');
 const source=html.slice(helperStart,helperEnd)+html.slice(start,end);
 let checks=0;const check=(ok,msg)=>{checks++;if(!ok)throw Error(msg)};
 const row=(id,followersEvidence,followers)=>({id,savedAt:'2026-12-01T00:00:00Z',followersEvidence,followers:followers.map(x=>[x,1]),following:[['fixture_a',1],['fixture_b',1]],pending:[]});
 const a=row('rel_a','complete_or_json',['fixture_a']),b=row('rel_b','html_partial',['fixture_b']),legacy=row('rel_legacy','legacy',['fixture_b']);
 const state={scope:'scope-a',selection:['rel_a','rel_b'],logs:0,lists:[],waiting:[]};
 const H={snapshots:[a,b,legacy],snapshotScope:'scope-a',snapshotError:'',perf:{}};
 const window={};const host={textContent:'',innerHTML:''};
 const document={getElementById:id=>id==='igcV125SnapA'?{value:state.selection[0]}:id==='igcV125SnapB'?{value:state.selection[1]}:host};
 const worker=(a,b)=>new Promise(resolve=>state.waiting.push(()=>resolve(api.syncCompare(a,b))));
 const canonical=v=>JSON.stringify(v);
 const guard=s=>{if(s!==state.scope)throw Error('workspace changed')};
 // Override only asynchronous worker delivery. Difference and rendering
 // authority are the exact production implementations.
 const api=new Function('H','window','document','snapshotLedgerScope','snapshotLedgerCheck','snapshotLedgerCanonical','msg','logAction','snapLabel','showList','e','deferredWorker','igcFollowersComplete',source+';workerCompare=deferredWorker;return {syncCompare,snapshotComparisonPresentation,snapshotCoverage,invalidateSnapshotComparison,reconcileSnapshotComparison}')(
 H,window,document,()=>state.scope,guard,canonical,()=>{},()=>state.logs++,x=>x.id,(...v)=>state.lists.push(v),String,worker,v=>v==='complete_or_json'||v==='html');
 const res=api.syncCompare(a,b);check(res.followersLost[0]==='fixture_a'&&res.followersGained[0]==='fixture_b','Difference engine retains observed evidence');
 const presentation=api.snapshotComparisonPresentation(a,b);check(!presentation.known.followersLost&&!presentation.known.noBackAdded,'Partial posterior cannot certify a loss or non-followback');
 check(!api.snapshotComparisonPresentation(legacy,a).known.followersGained,'Unknown anterior cannot prove a gain');
 check(api.snapshotComparisonPresentation(legacy,b).note.includes('unknown'),'Incomplete evidence is explicitly explained');
 const fullCoverage={following:true,followers:true,pending:true};
 const verifiedA={...a,listCoverage:fullCoverage};
 const verifiedB={...b,id:'rel_verified',followersEvidence:'complete_or_json',listCoverage:fullCoverage};
 check(Object.values(api.snapshotComparisonPresentation(verifiedA,verifiedB).known).every(Boolean),'Two complete observations permit every relationship category');
 check(!api.snapshotComparisonPresentation(a,verifiedB).known.followingRemoved,'Legacy following coverage cannot certify absence');
 let pending=window.igcV125CompareSelected();state.selection=['rel_a','rel_legacy'];state.waiting.shift()();await pending;
 check(!H.comparison&&state.logs===0,'Changed selection rejects stale result and log');
 state.selection=['rel_a','rel_b'];pending=window.igcV125CompareSelected();api.invalidateSnapshotComparison();state.waiting.shift()();await pending;
 check(!H.comparison&&state.logs===0,'A-B-A selection epoch rejects stale result');
 pending=window.igcV125CompareSelected();state.scope='scope-b';state.waiting.shift()();await pending;
 check(!H.comparison&&state.logs===0,'Changed workspace rejects delayed result');
 state.scope='scope-a';pending=window.igcV125CompareSelected();H.snapshots=[a,{...b,importCount:2},legacy];state.waiting.shift()();await pending;
 check(!H.comparison&&state.logs===0,'Changed saved row rejects stale result');
 H.snapshots=[a,b,legacy];const first=window.igcV125CompareSelected(),second=window.igcV125CompareSelected();
 state.waiting.pop()();await second;state.waiting.shift()();await first;
 check(H.comparison?.b.id===b.id&&state.logs===1,'Only latest comparison may publish and log');
 check(host.innerHTML.includes('disabled')&&host.innerHTML.includes('not verifiable')&&host.innerHTML.includes('<b>—</b>'),'Real renderer represents uncertainty as unknown, not zero');
 window.igcV125ShowComparisonList('followersLost');
 check(state.lists.length===0,'Unknown drilldown must not offer actionable profiles');
 H.snapshots=[verifiedA,verifiedB,legacy];state.selection=[verifiedA.id,verifiedB.id];
 pending=window.igcV125CompareSelected();state.waiting.shift()();await pending;
 check(H.comparison?.b.id===verifiedB.id&&state.logs===2,'Verified observations still publish normally');
 window.igcV125ShowComparisonList('followersLost');
 check(state.lists.length===1&&state.lists[0][0]==='Followers no longer visible'&&state.lists[0][1][0]==='fixture_a','Verified drilldown uses actual lost profile evidence');
 state.scope='scope-b';window.igcV125ShowComparisonList('followersLost');
 check(state.lists.length===1&&!H.comparison,'Stale verified drilldown blocked');
 console.log('PASS: snapshot comparison authority, '+checks+' directed assertions');return checks;
}
testSnapshotComparisonAuthority(html).catch(e=>{console.error(e);process.exitCode=1});
