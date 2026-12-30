"use strict";
/* GRANADA regression: a full backup must include per-account Pending Double
 * Check visit attempts, and restoring older data must never rewind the ledger.
 * No browser, account login, network or actual Instagram actions are used. */
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function section(from,to){
 const a=html.indexOf(from),b=html.indexOf(to,a+from.length);
 assert(a>=0&&b>a,"Missing source span "+from);return html.slice(a,b);
}
const rawStore=new Map(),notices=[];let savedBackup=null,renderedPending=0,writeHook=null,syncCount=0;
const ctx={
 console,Set,Map,Array,Object,Number,String,Date,Math,JSON,
 IGС_PENDING_DOUBLE_TEST_ONLY:true,
 IGC_INSTAGRAM_PROFILES:{active:"ig_account_a",accounts:[
   {account_key:"ig_account_a",username:"firstaccount"},
   {account_key:"ig_account_b",username:"secondaccount"}]},
 localStorage:{
   getItem(key){return rawStore.get(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key)||null},
   setItem(key,v){if(writeHook?.(key,String(v))===false)return;rawStore.set(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key,String(v))},
   removeItem(key){rawStore.delete(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key)}
 },
 cleanUsername:u=>/^[a-z0-9._]+$/.test(String(u||"").toLowerCase())?String(u).toLowerCase():"",
 protectedSet:new Set(["protected.one"]),doneSet:new Set(["reviewed.one"]),
 reviewedMeta:{"reviewed.one":{reviewedAt:101}},actionLog:[],snoozeMap:{},
 dailyGoal:30,pendingRequestsRaw:[],pendingOpenedSet:new Set(["pending.one"]),
 pendingReviewedMeta:{"pending.one":{reviewedAt:101,decision:"still_pending",
    previousReviews:[{reviewedAt:80,decision:"reviewed"}]}},
 pendingSnoozeMap:{},activeFocusBatch:null,profileHistory:{},
 guidedSession100:null,internalSnapshot:null,igcProfileHistoryLoadError:false,
 currentMode:"following",pageSize:100,
 document:{getElementById:()=>({value:"all",checked:false})},
 msg:(message,level)=>notices.push({message,level}),
 getMediumThreshold:()=>40,getHighThreshold:()=>75,
 downloadFile:(filename,bytes,kind)=>{savedBackup=JSON.parse(bytes)},
 saveActionLog:()=>{},saveSnoozeMap:()=>{},savePendingRequests:()=>{},
 savePendingOpened:()=>{},savePendingReviewedMeta:()=>{},
 savePendingSnoozeMap:()=>{},saveActiveFocusBatch:()=>{},
 saveProfileHistory:()=>{},saveGuidedSession100:()=>{},saveConfig:()=>{},
 saveSet:()=>{},buildRows:()=>{},applyFilters:()=>{},
 renderBackupStats:()=>{},renderActionLog:()=>{},
 renderPendingRequests:()=>{renderedPending++},
 logAction:()=>{},igcQueueStateSync:()=>{syncCount++},LS_ACTIVE_FOCUS_BATCH:"ig_v68_active_focus_batch",LS_DAILY_GOAL:"daily_goal",LS_INTERNAL_SNAPSHOT:"snapshot",
 LS_PROT:"prot",LS_DONE:"done",LS_REVIEW_META:"review_meta",
};
ctx.window=ctx;
ctx.FileReader=class{readAsText(file){this.result=file.text;this.onload()}};
vm.createContext(ctx);
vm.runInContext(section("function igcLocalLedgerScope(){","// Stage protection"),ctx);
vm.runInContext(section("const IGC_PENDING_DOUBLE_SEEN=","function igcPendingDoubleRenderStatus(){"),ctx);
vm.runInContext(section("function safeBatchRow(row){","function igcFocusStorageReady(){"),ctx);
vm.runInContext(section("function igcHistoryFieldNames(){","function saveProfileHistory(){"),ctx);
vm.runInContext(section("function exportFullBackup(){","function renderBackupStats(){"),ctx);
const importObj=data=>ctx.importFullBackup({files:[{text:JSON.stringify(data)}],value:"file"});
// 45 imported Pending requests; two separate verification cohorts 30 + 15.
ctx.igcPendingDoubleSaveSeen(new Set(Array.from({length:30},(_,i)=>"pending."+i)));
ctx.exportFullBackup();
assert.equal(savedBackup.instagramAccountKey,"ig_account_a");
assert.equal(savedBackup.pendingDoubleCheckSeen.length,30);
assert.equal(savedBackup.pendingReviewedMeta["pending.one"].previousReviews.length,1,
 "Historical decisions must still be in the full backup");
const oldBackup=structuredClone(savedBackup);
const new15=Array.from({length:15},(_,i)=>"pending."+(i+30));
ctx.igcPendingDoubleSaveSeen(new Set(new15));
importObj(oldBackup);
assert.equal(ctx.igcPendingDoubleSeen().size,45,
 "Restoring previous backup must UNION with newer attempted visits, never rewind");
assert(ctx.igcPendingDoubleSeen().has("pending.44"));
assert(ctx.igcPendingDoubleSeen().has("pending.0"));
importObj(oldBackup);
assert.equal(ctx.igcPendingDoubleSeen().size,45,"Repeated imports must be idempotent");
assert(renderedPending>=2,"New cycle counters must refresh after import");
// Older backup has no Double Check key; retain current progress untouched.
const legacy={...oldBackup};delete legacy.pendingDoubleCheckSeen;
importObj(legacy);
assert.equal(ctx.igcPendingDoubleSeen().size,45);
// Malformed payloads may not overwrite the legitimate set.
const malformed={...oldBackup,pendingDoubleCheckSeen:"everything"};
importObj(malformed);
assert.equal(ctx.igcPendingDoubleSeen().size,45);
// Cross-account backup MUST be rejected, even when it includes valid mark names.
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_b";
ctx.igcPendingDoubleSaveSeen(new Set(["another.1"]));
const beforeB=[...ctx.igcPendingDoubleSeen()];
importObj(oldBackup);
assert.deepEqual([...ctx.igcPendingDoubleSeen()],beforeB);
assert(notices.some(x=>x.level==="e"&&x.message.includes("otro Instagram")));
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_a";
assert.equal(ctx.igcPendingDoubleSeen().size,45);
assert.equal(ctx.pendingReviewedMeta["pending.one"].decision,"still_pending");
assert.equal(ctx.pendingReviewedMeta["pending.one"].previousReviews.length,1);
assert.match(html,/localStorage\.removeItem\(IGC_PENDING_DOUBLE_SEEN\);\s*igcPendingDoubleSelected\.clear\(\);\s*applyFilters\(\)/,
 "Explicit user-confirmed clear-all must also clear the independent review cycle");
console.log("PASS: Pending Double Check full backup 45 marks, monotonic same-account restore, old/malformed backups and cross-account isolation");

// Deferred FileReader: capture account owner/generation before any await,
// including an A -> B -> A transition with identical final account key.
ctx.IGC_INSTAGRAM_PROFILES.owner="u_fixture_17";
ctx.IGC_INSTAGRAM_PROFILES.generation=0;
ctx.exportFullBackup();
const bound=structuredClone(savedBackup);
assert.equal(bound.instagramOwnerFingerprint,"u_fixture_17");
let deferred;
ctx.FileReader=class{readAsText(file){this.result=file.text;deferred=this}};
const beforeRaw=JSON.stringify([...rawStore]);
const beforeReviews=JSON.stringify([...ctx.doneSet]);
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_b";
ctx.IGC_INSTAGRAM_PROFILES.generation++;
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_a";
ctx.IGC_INSTAGRAM_PROFILES.generation++;
deferred.onload();
assert.equal(JSON.stringify([...rawStore]),beforeRaw);
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
assert(notices.some(x=>x.level==="e"&&x.message.includes("workspace changed")));
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.IGC_INSTAGRAM_PROFILES.owner="u_other_7";
deferred.onload();
assert.equal(JSON.stringify([...rawStore]),beforeRaw);
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
importObj({...bound,reviewed:["foreign.replacement"]});
deferred.onload();
assert(notices.some(x=>x.level==="e"&&x.message.includes("otro propietario")));
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
ctx.IGC_INSTAGRAM_PROFILES.owner="u_fixture_17";
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.localStorage.setItem("ig_v13_done",'["newer.review"]');
deferred.onload();
assert.equal(ctx.localStorage.getItem("ig_v13_done"),'["newer.review"]');
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
importObj({...bound,reviewed:["foreign.replacement"]});
deferred.onload();
assert(notices.some(x=>x.level==="e"&&x.message.includes("would remove saved")));
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);

 
// Fresh synchronous fixture after the deferred-reader/ABA cases.
ctx.FileReader=class{readAsText(file){this.result=file.text;this.onload()}};
ctx.localStorage.removeItem("ig_v13_done");
const rejectWithoutWrites=(data,message)=>{
  const bytes=JSON.stringify([...rawStore]),reviews=JSON.stringify(ctx.pendingReviewedMeta);
  const opened=JSON.stringify([...ctx.pendingOpenedSet]),pending=JSON.stringify(ctx.pendingRequestsRaw);
  const history=JSON.stringify(ctx.profileHistory),done=JSON.stringify([...ctx.doneSet]);
  const renders=renderedPending;
  importObj(data);
  assert.equal(notices.at(-1).level,"e");
  assert.match(notices.at(-1).message,message);
  assert.equal(JSON.stringify([...rawStore]),bytes);
  assert.equal(JSON.stringify(ctx.pendingReviewedMeta),reviews);
  assert.equal(JSON.stringify([...ctx.pendingOpenedSet]),opened);
  assert.equal(JSON.stringify(ctx.pendingRequestsRaw),pending);
  assert.equal(JSON.stringify(ctx.profileHistory),history);
  assert.equal(JSON.stringify([...ctx.doneSet]),done);
  assert.equal(renderedPending,renders);
};
ctx.localStorage.setItem("ig_v47_pending_requests","[]");
rejectWithoutWrites({...bound,pendingRequestsRaw:[{username:"resolved.one"}]},/existing Pending snapshot/);
ctx.pendingRequestsRaw=[{username:"current.one",timestamp:42}];
ctx.localStorage.setItem("ig_v47_pending_requests",JSON.stringify(ctx.pendingRequestsRaw));
rejectWithoutWrites({...bound,pendingRequestsRaw:[]},/existing Pending snapshot/);
importObj({...bound,pendingRequestsRaw:structuredClone(ctx.pendingRequestsRaw)});
assert.equal(notices.at(-1).level,"s");
ctx.localStorage.setItem("ig_v13_done",'["newer.review"]');
rejectWithoutWrites({...bound,pendingRequestsRaw:ctx.pendingRequestsRaw},/differs from memory/);
ctx.localStorage.removeItem("ig_v13_done");
const matching={...bound,pendingRequestsRaw:ctx.pendingRequestsRaw};
rejectWithoutWrites({...matching,pendingOpened:[]},/remove saved decision/);
rejectWithoutWrites({...matching,pendingReviewedMeta:{"pending.one":{...ctx.pendingReviewedMeta["pending.one"],decision:"accepted"}}},/same timestamp/);
rejectWithoutWrites({...matching,pendingReviewedMeta:{"pending.one":{reviewedAt:200,decision:"accepted",previousReviews:[]}}},/rewrite saved review history/);
ctx.profileHistory={"reviewed.one":{opened:3,reviewed:2,lastReviewed:101,lastDecision:"reviewed",events:[{at:101,kind:"review"}]}};
ctx.localStorage.setItem("ig_v69_profile_history",ctx.igcCompactHistoryText(ctx.profileHistory));
rejectWithoutWrites({...matching,profileHistory:{"reviewed.one":{...ctx.profileHistory["reviewed.one"],opened:1}}},/reduce saved profile history/);
rejectWithoutWrites({...matching,profileHistory:{"reviewed.one":{...ctx.profileHistory["reviewed.one"],events:[]}}},/rewrite saved profile events/);
const currentSeen=ctx.localStorage.getItem("igc_pending_double_check_seen_v1");
ctx.localStorage.setItem("igc_pending_double_check_seen_v1","{}");
rejectWithoutWrites({...matching,profileHistory:ctx.profileHistory},/Invalid backup decision ledger/);
ctx.localStorage.setItem("igc_pending_double_check_seen_v1",currentSeen);
// A truly absent snapshot may be restored (not a claim of current Instagram state).
ctx.pendingRequestsRaw=[];
ctx.localStorage.removeItem("ig_v47_pending_requests");
importObj({...matching,profileHistory:ctx.profileHistory,pendingRequestsRaw:[{username:"backup.one",timestamp:1}]});
assert.equal(notices.at(-1).level,"s");
assert.equal(ctx.pendingRequestsRaw[0].username,"backup.one");
console.log("PASS: manual backup rejects stale/empty Pending conflicts, durable/RAM divergence, lost attempts, same-time review rewrite, history regression and corrupt cycle without writes; absent snapshot recovery works");

// Exercise the owning importer, not a duplicate transaction implementation.
// Fail each target write in turn; all old bytes and RAM references must survive.
const stableBackup=()=>{ctx.exportFullBackup();return structuredClone(savedBackup)};
const state=()=>JSON.stringify({protected:[...ctx.protectedSet],reviewed:[...ctx.doneSet],reviewedMeta:ctx.reviewedMeta,
  pending:ctx.pendingRequestsRaw,opened:[...ctx.pendingOpenedSet],pendingMeta:ctx.pendingReviewedMeta,history:ctx.profileHistory,
  action:ctx.actionLog,focus:ctx.activeFocusBatch,goal:ctx.dailyGoal,pageSize:ctx.pageSize});
const bytes=()=>JSON.stringify([...rawStore].sort(([a],[b])=>a.localeCompare(b)));
const prior=stableBackup(),expanded={...prior,protected:[...prior.protected,"new.protected"],
 reviewed:[...prior.reviewed,"new.review"],reviewedMeta:{...prior.reviewedMeta,"new.review":{reviewedAt:400}},
 pendingOpened:[...prior.pendingOpened,"new.opened"],pendingReviewedMeta:{...prior.pendingReviewedMeta,"new.opened":{reviewedAt:401}},
 profileHistory:{...prior.profileHistory,"new.review":{opened:1,reviewed:1,lastReviewed:400}},
 pendingDoubleCheckSeen:[...prior.pendingDoubleCheckSeen,"new.opened"],dailyGoal:60,
 config:{...prior.config,pageSize:50}};
const failingKeys=["ig_v13_protected","ig_v13_done","ig_v15_review_meta","ig_v43_daily_goal","ig_v47_pending_opened",
 "ig_v50_pending_review_meta","igc_pending_double_check_seen_v1","ig_v69_profile_history","ig_v13_config","ig_v39_action_log"];
for(const key of failingKeys){
 const oldBytes=bytes(),oldState=state(),oldSync=syncCount,oldRender=renderedPending;
 writeHook=(k,v)=>{if(k===key)throw Error("synthetic quota failure");};
 importObj(expanded);writeHook=null;
 assert.equal(notices.at(-1).level,"e",key);assert.match(notices.at(-1).message,/original written ledgers restored/,key);
 assert.equal(bytes(),oldBytes,key);assert.equal(state(),oldState,key);
 assert.equal(syncCount,oldSync,key);assert.equal(renderedPending,oldRender,key);
}
// Silent rejected write must fail readback and roll back prior writes.
{
 const oldBytes=bytes(),oldState=state(),oldSync=syncCount;
 writeHook=k=>k==="ig_v50_pending_review_meta"?false:undefined;
 importObj(expanded);writeHook=null;
 assert.match(notices.at(-1).message,/readback differs/);
 assert.equal(bytes(),oldBytes);assert.equal(state(),oldState);assert.equal(syncCount,oldSync);
}
// The old importer would replace action history. Keep current import receipts,
// and reject a modified event with the same id before any write.
{
 const old=stableBackup();
 const mutated=structuredClone(old);mutated.actionLog[0].description="rewritten";
 rejectWithoutWrites(mutated,/rewrite a saved action event/);
 const oldSync=syncCount;
 writeHook=()=>{assert.equal(syncCount,oldSync,"no sync before readback")};
 importObj(expanded);writeHook=null;
 assert.equal(notices.at(-1).level,"s");assert.equal(syncCount,oldSync+1);
 assert(ctx.doneSet.has("new.review"));assert(ctx.pendingOpenedSet.has("new.opened"));
 assert(JSON.parse(ctx.localStorage.getItem("ig_v13_done")).includes("new.review"));
 assert.deepEqual(JSON.parse(JSON.stringify(ctx.igcUnpackProfileHistory(JSON.parse(ctx.localStorage.getItem("ig_v69_profile_history"))))),JSON.parse(JSON.stringify(ctx.profileHistory)));
 assert.equal(JSON.parse(ctx.localStorage.getItem("ig_v39_action_log"))[0].type,"import");
 assert(old.actionLog.every(row=>ctx.actionLog.some(next=>next.id===row.id)));
}
// Successful commit plus failed rendering is a persisted import, not a
// reported failed write. A new scope must never receive rollback writes.
{
 const old=stableBackup(),next={...old,protected:[...old.protected,"render.fixture"]};
 const render=ctx.buildRows;ctx.buildRows=()=>{throw Error("fixture render")};
 importObj(next);ctx.buildRows=render;
 assert.equal(notices.at(-1).level,"w");assert.match(notices.at(-1).message,/saved and verified/);
 assert(ctx.protectedSet.has("render.fixture"));
 const another=stableBackup(),cross={...another,protected:[...another.protected,"scope.fixture"],reviewed:[...another.reviewed,"scope.review"]};
 const oldState=state(),oldSync=syncCount;
 const account=ctx.IGC_INSTAGRAM_PROFILES.active;let switched=false;
 writeHook=(k,v)=>{if(!switched&&k==="ig_v13_done"){switched=true;ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_b";ctx.IGC_INSTAGRAM_PROFILES.generation++;return false}};
 const bBefore=JSON.stringify([...rawStore].filter(([k])=>k.startsWith("ig_account_b::")));
 importObj(cross);writeHook=null;
 assert.match(notices.at(-1).message,/rollback incomplete/);
 assert.equal(JSON.stringify([...rawStore].filter(([k])=>k.startsWith("ig_account_b::"))),bBefore);
 assert.equal(state(),oldState);assert.equal(syncCount,oldSync);
 ctx.IGC_INSTAGRAM_PROFILES.active=account;ctx.IGC_INSTAGRAM_PROFILES.generation++;
}
// Fresh Focus import uses the existing codecs and rolls back on a later
// ledger rejection. Restore synthetic state from the last scope test first.
{
 const raw=ctx.localStorage.getItem("ig_v13_protected");
 assert(JSON.parse(raw).includes("scope.fixture"),"uncertain prior-scope write remains for reconciliation");
 ctx.localStorage.setItem("ig_v13_protected",JSON.stringify([...ctx.protectedSet]));
 const old=stableBackup(),cohort={kind:"main",openedAt:100,rows:[{username:"focus.fixture",href:null},{username:"focus.second",href:"https://www.instagram.com/focus.second/"}]};
 const next={...old,activeFocusBatch:cohort,profileHistory:{...old.profileHistory,"focus.fixture":{opened:1}}};
 const oldBytes=bytes(),oldState=state(),oldSync=syncCount;
 writeHook=k=>{if(k==="ig_v69_profile_history")throw Error("fixture late quota")};
 importObj(next);writeHook=null;
 assert.match(notices.at(-1).message,/original written ledgers restored/);
 assert.equal(bytes(),oldBytes);assert.equal(state(),oldState);assert.equal(syncCount,oldSync);
 importObj(next);assert.equal(notices.at(-1).level,"s",notices.at(-1).message);
 assert.equal(ctx.activeFocusBatch.rows[0].href,null);
 assert.equal(ctx.activeFocusBatch.rows[1].href,"https://www.instagram.com/focus.second/");
 assert.equal(ctx.activeFocusBatch.rows.length,2);
 assert(ctx.localStorage.getItem("ig_v68_active_focus_batch"));
}
console.log("PASS: staged manual backup writes, ten quota boundaries, silent readback rejection, one post-commit sync, action-history preservation, UI failure, scope-change rollback fence and Focus codec rollback/retry");

 
// Both distributable HTML surfaces must execute the identical import engine.
// The standalone legacy workspace formerly published RAM and ledgers before
// checking history, quota, scope or existing Pending data.
{
 const standalone=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
 const importer=source=>source.slice(source.indexOf("function importFullBackup("),source.indexOf("function renderBackupStats(",source.indexOf("function importFullBackup(")));
 assert.equal(importer(standalone),importer(html),"Both HTML products must use the same staged import contract");
 for(const [surface,source] of [["standalone",standalone],["desktop",html]]){
  const raw=new Map([
   ["ig_v13_protected",'["old.user"]'],["ig_v13_done",'["old.review"]'],
   ["ig_v15_review_meta",'{"old.review":{"reviewedAt":10}}'],["ig_v47_pending_requests","[]"]
  ]);
  const notices=[];let fail=null,silent=false,sync=0,reader=null,defer=false;
  const c={JSON,Date,Math,Map,Set,Array,Object,Number,String,
   localStorage:{getItem:k=>raw.get(k)??null,setItem(k,v){if(k===fail){if(silent)return;throw Error("quota fixture")}raw.set(k,String(v))},removeItem:k=>raw.delete(k)},
   protectedSet:new Set(["old.user"]),doneSet:new Set(["old.review"]),reviewedMeta:{"old.review":{reviewedAt:10}},
   actionLog:[],snoozeMap:{},dailyGoal:0,pendingRequestsRaw:[],pendingOpenedSet:new Set(),pendingReviewedMeta:{},pendingSnoozeMap:{},
   activeFocusBatch:null,profileHistory:{},guidedSession100:null,internalSnapshot:null,igcProfileHistoryLoadError:false,currentMode:"following",pageSize:100,
   cleanUsername:u=>String(u||"").trim().toLowerCase(),msg:(message,level)=>notices.push({message,level}),
   buildRows(){},applyFilters(){},renderBackupStats(){},renderActionLog(){},renderPendingRequests(){},
   igcQueueStateSync(){sync++},FileReader:class{readAsText(file){this.result=file.text;reader=this;if(!defer)this.onload()}},
  };
  c.window=c;
  if(surface==="desktop")c.IGC_INSTAGRAM_PROFILES={owner:"signed_out",active:"legacy",generation:0};
  vm.createContext(c);vm.runInContext(importer(source),c);
  const restore=data=>c.importFullBackup({files:[{text:JSON.stringify(data)}],value:"fixture"});
  const snapshot=()=>JSON.stringify([...raw].sort(([a],[b])=>a.localeCompare(b)));
  const state=()=>JSON.stringify({protected:[...c.protectedSet],done:[...c.doneSet],reviewedMeta:c.reviewedMeta,actionLog:c.actionLog});
  const old=snapshot(),ram=state();
  const good={version:"v13",protected:["old.user","new.user"],reviewed:["old.review","new.review"],
   reviewedMeta:{"old.review":{reviewedAt:10},"new.review":{reviewedAt:20}}};
  for(const bad of [
    {...good,reviewed:["new.review"]},
    {...good,protected:["old.user","OLD.USER"]},
    {...good,protected:["old.user","https://www.instagram.com/new.user/"]},
    {...good,reviewedMeta:{...good.reviewedMeta,"NEW.REVIEW":{reviewedAt:20}}},
    {...good,reviewedMeta:{...good.reviewedMeta,"invalid user":{reviewedAt:20}}},
    {...good,pendingOpened:["duplicate","DUPLICATE"]},
    {...good,pendingRequestsRaw:[{username:"one"},{username:"ONE"}]},
    {...good,snoozeMap:{"fixture":1,"FIXTURE":2}},
    {...good,instagramAccountKey:"ig_foreign_a"},
    {...good,instagramOwnerFingerprint:"u_other_7"},
    {...good,pendingRequestsRaw:[{username:"already.changed"}]},
    {...good,pendingReviewedMeta:{"new.pending":{reviewedAt:20,previousReviews:[{reviewedAt:21}]}}},
    {...good,pendingReviewedMeta:{"new.pending":{reviewedAt:20,previousReviews:{}}}},
    {...good,pendingReviewedMeta:{"new.pending":{reviewedAt:20,previousReviews:[{reviewedAt:5},{reviewedAt:4}]}}},
  ]){
    restore(bad);assert.equal(notices.at(-1).level,"e",surface);
    assert.equal(snapshot(),old);assert.equal(state(),ram);assert.equal(sync,0);
  }
  for(const key of ["ig_v13_protected","ig_v13_done","ig_v15_review_meta","ig_v39_action_log"]){
    for(const refusal of [false,true]){
      fail=key;silent=refusal;restore(good);fail=null;
      assert.equal(notices.at(-1).level,"e");assert.match(notices.at(-1).message,/original written ledgers restored/);
      assert.equal(snapshot(),old);assert.equal(state(),ram);assert.equal(sync,0);
    }
  }
  defer=true;restore(good);raw.set("ig_v13_done",'["old.review","rival.review"]');reader.onload();defer=false;
  assert.match(notices.at(-1).message,/workspace changed/);assert.equal(state(),ram);
  assert.equal(raw.get("ig_v13_done"),'["old.review","rival.review"]');assert.equal(sync,0);
  raw.set("ig_v13_done",'["old.review"]');
  restore(good);
  assert.equal(notices.at(-1).level,"s",notices.at(-1).message);
  assert(c.doneSet.has("new.review"));assert(JSON.parse(raw.get("ig_v13_done")).includes("new.review"));assert.equal(sync,1);
  console.log("PASS "+surface+": one backup engine, scope/stale/malformed ingress, quota and silent refusal rollback, deferred reader conflict and successful retry");
 }
}


// Full backup is portable, not a copy of the compact on-disk envelope.
{
 const records={"portable.fixture":{username:"portable.fixture",opened:1,reviewed:1,events:[{ts:123,event:"review",details:{decision:"keep"}}]}};
 const guarded=JSON.stringify(ctx.igcPackProfileHistoryV4(records));
 ctx.localStorage.setItem("ig_v69_profile_history",guarded);
 ctx.profileHistory=ctx.igcUnpackProfileHistory(JSON.parse(guarded));
 ctx.igcProfileHistoryLoadError=false;ctx.exportFullBackup();
 assert.equal(JSON.stringify(savedBackup.profileHistory),JSON.stringify(records));
 assert(!Object.hasOwn(savedBackup.profileHistory,"__igcHistorySparse"));
 const good=savedBackup;
 ctx.igcProfileHistoryLoadError=true;ctx.profileHistory={};
 assert.equal(ctx.exportFullBackup(),false);assert.equal(savedBackup,good);
 assert.equal(ctx.localStorage.getItem("ig_v69_profile_history"),guarded);
 ctx.igcProfileHistoryLoadError=false;
 console.log("PASS: guarded v4 exports plain portable history; unreadable history cannot produce a misleading complete backup");
}
