"use strict";
// GRANADA #360: real manual Reviewed commit and confirmation popup must be
// durable before advancing UI, statistics, and per-profile review ledgers.
const assert=require("node:assert/strict"),fs=require("node:fs"),
 path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function source(from,to){
 const start=html.indexOf(from),end=html.indexOf(to,start+from.length);
 assert(start>=0&&end>start,"Missing production source "+from);
 return html.slice(start,end);
}
const saved=new Map([["done",'["historic"]'],["meta",JSON.stringify({historic:{reviewedAt:17}})]]);
const oldSaved=Object.fromEntries(saved);
const originalMeta={historic:{reviewedAt:17}};
const msgs=[],stats={reviewed:0,reviewedGood:0,reviewedBad:0};
let attempts=0,failAt=2,queued=0,closed=0,rendered=0,recorded=0;
const rows=Array.from({length:30},(_,i)=>({username:"person"+i,relation:"No me sigue",relationGood:false}));
const ctx={
 Date,Set,Map,Object,JSON,Error,String,console,
 doneSet:new Set(["historic"]),reviewedMeta:{...originalMeta},
 LS_DONE:"done",LS_REVIEW_META:"meta",
 localStorage:{
  getItem:k=>saved.has(k)?saved.get(k):null,
  setItem(k,v){
   attempts++;
   if(attempts===failAt){const e=Error("QuotaExceededError");e.name="QuotaExceededError";throw e;}
   saved.set(k,v);
  },
  removeItem:k=>saved.delete(k)
 },
 window:{igcQueueStateSync:()=>queued++},
 msg:(message,kind)=>msgs.push({message,kind}),
 lastOpenedBatch:rows.map(r=>r.username),
 lastOpenedBatchMeta:{source:"focus",label:"Focus",count:30},
 lastVerifiedBatchForUndo:null,currentMode:"following",
 LS_PROFILE_HISTORY:"history",profileHistory:{},igcProfileHistoryLoadError:false,
 cleanUsername:u=>String(u||"").toLowerCase(),igcCompactHistoryText:JSON.stringify,
 igcObserveProfileHistory(raw,scope){ctx.igcProfileHistoryBaseline={raw,scope}},
 document:{getElementById:()=>({value:"reviewed"})},
 rowByUsername:username=>rows.find(r=>r.username===username),
 isDoneValid:row=>ctx.doneSet.has(row.username),
 makeReviewMeta:(row,reason,origin)=>({reviewedAt:123,mode:"following",reason,origin}),
 contextLabel:ctx=>ctx.label,
 sessionStats:stats,
 selected:new Set(rows.map(r=>r.username)),
 relationLabels:()=>({badShort:"bad",goodShort:"good"}),
 logAction:()=>recorded++,
 closeVerifyPopup(clear){closed++;if(clear)ctx.lastOpenedBatch=[]},
 renderAll:()=>rendered++,
 forceLiveRefresh(){}
};
vm.createContext(ctx);
vm.runInContext(source("function saveReviewedState(mutate){","function clearHiddenSelection(){"),ctx);
vm.runInContext(source("function igcStageHistoryEvents(","function igcReadCohortForMutation("),ctx);
vm.runInContext(source("function ensureProfileHistory(","function recordRowsHistory("),ctx);
vm.runInContext(source("function igcManualReviewIdentity(","function reopenLastOpenedBatch(){"),ctx);
vm.runInContext(source("function confirmOpenedVerified(){","// =====================================================================\n// MODO FOCO 20/30/40"),ctx);
function receipt(){ctx.lastOpenedBatchMeta={source:"focus",label:"Focus",count:ctx.lastOpenedBatch.length,
 scope:ctx.igcLocalLedgerScope(),mode:ctx.currentMode,identities:ctx.lastOpenedBatch.map(u=>ctx.igcManualReviewIdentity(ctx.rowByUsername(u))),reviews:ctx.lastOpenedBatch.map(u=>ctx.igcManualReviewState(u))};}
receipt();
const doneReference=ctx.doneSet,metaReference=ctx.reviewedMeta;
assert.equal(ctx.confirmOpenedVerified(),undefined);
assert.equal(queued,0,"Rejected writes must not initiate cloud push");
assert.equal(closed,0,"Rejected Reviewed write must preserve open confirmation popup");
assert.equal(rendered,0,"Never render a phantom completed batch");
assert.equal(recorded,0,"No successful action log before commit");
assert.equal(stats.reviewed,0,"No false +30 reviews in session counters");
assert.equal(ctx.lastOpenedBatch.length,30,"The original cohort stays available for retry");
assert.deepEqual([...ctx.doneSet],["historic"]);
assert.deepEqual(Object.keys(ctx.reviewedMeta),["historic"]);
assert.deepEqual(Object.fromEntries(saved),oldSaved,"Second-key failure rolls back first write");
assert.equal(ctx.doneSet,doneReference,"Keep the canonical review Set reference");
assert.equal(ctx.reviewedMeta,metaReference,"Keep the canonical metadata reference");
assert(msgs.some(m=>m.kind==="w"&&m.message.includes("historial anterior")),
 "User must see a truthful storage warning instead of a success message");
attempts=0;failAt=3; // history write fails after both review keys
ctx.confirmOpenedVerified();
assert.deepEqual(Object.fromEntries(saved),oldSaved,"History failure rolls back both review keys");
assert.equal(stats.reviewed,0);assert.equal(queued,0);assert.equal(closed,0);
assert.deepEqual(Object.keys(ctx.profileHistory),[]);
attempts=0;failAt=0;
ctx.confirmOpenedVerified();
assert.equal(ctx.doneSet.size,31,"Exactly 30 confirmed profiles plus prior history");
assert.equal(Object.keys(ctx.reviewedMeta).length,31);
assert.equal(JSON.parse(saved.get("done")).length,31,"All 30 confirmed reviews persisted");
assert.equal(Object.keys(JSON.parse(saved.get("meta"))).length,31);
assert.equal(Object.keys(JSON.parse(saved.get("history"))).length,30,"Every review is recorded in the same durable transaction");
assert.equal(JSON.parse(saved.get("history")).person0.events.at(-1).event,"review");
assert.equal(queued,1,"Cloud sync runs only after all three keys are durable");
assert.equal(closed,1,"The confirmation popup closes only after durable success");
assert.equal(rendered,1);
assert.equal(recorded,1);
assert.equal(stats.reviewed,30);
assert.equal(ctx.lastOpenedBatch.length,0);
assert.equal(ctx.doneSet,doneReference);
assert.equal(ctx.reviewedMeta,metaReference);
// Storage-denied read: never start any mutation or queue a sync.
const preceding=JSON.stringify(Object.fromEntries(saved));
rows.push({username:"another",relation:"No me sigue",relationGood:false});
ctx.lastOpenedBatch=["another"];receipt();
const firstGet=ctx.localStorage.getItem;
ctx.localStorage.getItem=()=>{throw Error("SecurityError")};
ctx.confirmOpenedVerified();
ctx.localStorage.getItem=firstGet;
assert.equal(JSON.stringify(Object.fromEntries(saved)),preceding);
assert.equal(queued,1);assert.equal(closed,1);assert.equal(stats.reviewed,30);
console.log("PASS: 30 Reviewed confirmations survive quota/retry; never inflate counts or close popup on failures");

 
// Production parity and regression: stale RAM, silent refusal, pause cohort
// and history must remain unchanged until the final durable readback.
{
 const standalone=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
 const part=(s,a,b)=>s.slice(s.indexOf(a),s.indexOf(b,s.indexOf(a)+a.length));
 for(const [a,b] of [["function saveReviewedState(","function clearHiddenSelection(){"],["function igcStageHistoryEvents(","function clearExpiredSnoozes(){"]])
  assert.equal(part(standalone,a,b),part(html,a,b));
 assert.equal(part(standalone,"function activeBatchRowResolved(","function pruneResolvedActiveFocusBatch(){"),part(html,"function activeBatchRowResolved(","function pruneResolvedActiveFocusBatch(){"));
 for(const [surface,src] of [["standalone",standalone],["desktop",html]]){
  const store=new Map([["done",'["historic"]'],["meta",'{"historic":{"reviewedAt":17}}'],["cohort",'{"fixture":true}']]);
  const notices=[];let reject=null,silent=false,sync=0,writes=0;
  const c={Date,JSON,Set,Map,Object,Number,Error,String,console,
   doneSet:new Set(["historic"]),reviewedMeta:{historic:{reviewedAt:17}},
   snoozeMap:{},pendingSnoozeMap:{},profileHistory:{},igcProfileHistoryLoadError:false,
   activeFocusBatch:{kind:"main",rows:[{username:"one"},{username:"two"}]},activeExtraReviewBatch:null,
   pendingOpenedSet:new Set(),pendingReviewedMeta:{},pendingRows:()=>[],LS_PENDING_OPENED:"pendingOpened",LS_PENDING_REVIEW_META:"pendingMeta",
   LS_DONE:"done",LS_REVIEW_META:"meta",LS_SNOOZE:"pause",LS_PENDING_SNOOZE:"pendingPause",LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"cohort",
   localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){writes++;if(k===reject){if(silent)return;throw Error("quota")}store.set(k,String(v))},removeItem(k){writes++;if(k===reject){if(silent)return;throw Error("quota")}store.delete(k)}},
   cleanUsername:u=>String(u||"").toLowerCase(),
   igcCompactHistoryText:v=>JSON.stringify(v),igcObserveProfileHistory(raw,scope){c.igcProfileHistoryBaseline={raw,scope}},
   igcObserveFocusStorage(){},igcFocusStorageReady:()=>true,igcAssertFocusStorageCurrent(){},
   recordProfileHistory(u,event,details){const h=c.profileHistory[u]||{};const field=event==="snooze"?"snoozed":"unconfirmed";c.profileHistory[u]={...h,[field]:(h[field]||0)+1}},
   msg:(message,level)=>notices.push({message,level}),igcQueueStateSync(){sync++},
  };
  c.window=c;c.IGC_INSTAGRAM_PROFILES={active:"fixture_a",generation:0};
  vm.createContext(c);
  vm.runInContext(part(src,"function saveReviewedState(","function clearHiddenSelection(){"),c);
  vm.runInContext(part(src,"function igcStageHistoryEvents(","function clearExpiredSnoozes(){"),c);
  const mutate=()=>{c.doneSet.add("new");c.reviewedMeta.new={reviewedAt:20}};
  const bytes=()=>JSON.stringify([...store].sort(([a],[b])=>a.localeCompare(b)));
  const before=bytes();
  store.set("done",'["historic","rival"]');
  assert.equal(c.saveReviewedState(mutate),false);assert(!c.doneSet.has("new"));assert.equal(writes,0);
  store.set("done",'["historic"]');
  reject="done";silent=true;assert.equal(c.saveReviewedState(mutate),false);
  assert.equal(bytes(),before);assert(!c.doneSet.has("new"));assert.equal(sync,0);
  reject=null;assert.equal(c.saveReviewedState(mutate),true);assert(c.doneSet.has("new"));assert.equal(sync,1);
  const rows=[{username:"one"},{username:"two"}];
  vm.runInContext(part(src,"function safeBatchRow(","// The saved raw cohort is the last version"),c);
  store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch(c.activeFocusBatch)));
  const pauseBefore=bytes(),original=c.profileHistory;
  assert.equal(c.igcCommitSnoozeRows([{username:"other"}],"main",7,"wrong",true),false);
  assert.equal(bytes(),pauseBefore);
  for(const key of ["pause","history","cohort"]){
   for(const refusal of [false,true]){
    reject=key;silent=refusal;
    assert.equal(c.igcCommitSnoozeRows(rows,"main",7,"focus",true),false,surface+key);
    assert.equal(bytes(),pauseBefore);assert.equal(c.profileHistory,original);assert.deepEqual(Object.keys(c.snoozeMap),[]);
    assert(c.activeFocusBatch);assert.equal(sync,1);
   }
  }
  reject=null;
  assert.equal(c.igcCommitSnoozeRows(rows,"main",7,"focus",true),true);
  assert.equal(c.activeFocusBatch,null);assert.equal(store.has("cohort"),false);
  assert.equal(JSON.parse(store.get("history")).one.snoozed,1);assert.equal(Object.keys(c.snoozeMap).length,2);
  assert.equal(sync,2);
  assert.equal(c.igcCommitSnoozeRows([{username:"pending"}],"pending",7,"fixture",false),true);
  assert.equal(JSON.parse(store.get("pendingPause")).pending,c.pendingSnoozeMap.pending);
  assert.equal(c.profileHistory.pending.snoozed,1);
  // Recover a pending cohort and legacy opened attempts; overlap is one
  // history event, prior confirmed reviews must not be undone.
  c.activeFocusBatch={kind:"pending",rows:[{username:"legacy"},{username:"confirmed"}],label:"Focus",openedAt:10};
  const actual=c.activeFocusBatch;
  // A stale displayed modal after partial pruning is not a second ledger.
  const staleModal={...actual,rows:[...actual.rows,{username:"stale.modal"}]};
  c.pendingOpenedSet=new Set(["legacy","confirmed","another"]);
  c.pendingReviewedMeta={confirmed:{reviewedAt:30}};
  c.pendingRows=()=>[{username:"legacy",opened:true},{username:"confirmed",opened:true,reviewed:true},{username:"another",opened:true}];
  store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch(actual)));
  store.set("pendingOpened",'["legacy","confirmed","another"]');
  store.set("pendingMeta",'{"confirmed":{"reviewedAt":30}}');
  const recoveryBefore=bytes(),historyBefore=c.profileHistory,priorWrites=writes;
  // Same usernames and label but a different saved session must not be deleted.
  for(const change of [{openedAt:11},{reviewMode:"double"},{rows:[{username:"rival"}]}]){
    store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch({...actual,...change})));
    const rivalBytes=bytes();assert.equal(c.igcCommitUnconfirmedRecovery(),false);
    assert.equal(bytes(),rivalBytes);assert.equal(c.activeFocusBatch,actual);assert.equal(writes,priorWrites);
  }
  store.delete("cohort");assert.equal(c.igcCommitUnconfirmedRecovery(),false);assert.equal(writes,priorWrites);
  store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch(actual)));
  assert.equal(bytes(),recoveryBefore);
  c.activeExtraReviewBatch=staleModal;
  reject="cohort";silent=true;
  assert.equal(c.igcCommitUnconfirmedRecovery(),false);
  assert.equal(bytes(),recoveryBefore);assert.equal(c.profileHistory,historyBefore);assert.equal(c.pendingOpenedSet.size,3);
  reject=null;
  assert.equal(c.igcCommitUnconfirmedRecovery(),2);
  assert.deepEqual([...c.pendingOpenedSet],["confirmed"]);
  assert.equal(c.profileHistory.legacy.unconfirmed,1);
  assert.equal(c.profileHistory.another.unconfirmed,1);
  assert.equal(c.profileHistory.confirmed,undefined);
  assert.equal(c.profileHistory["stale.modal"],undefined);
  // A leftover modal alone cannot invent an unconfirmed event.
  c.activeExtraReviewBatch=staleModal;
  const afterRecovery=bytes();assert.equal(c.igcCommitUnconfirmedRecovery(),0);
  assert.equal(bytes(),afterRecovery);assert.equal(c.profileHistory["stale.modal"],undefined);
  console.log("PASS "+surface+": stale/manual rejection, pause and recovery history/cohort compensation, deduplicated Pending restoration");
 }
}


// Actual protection/reset/individual Focus handlers, not a duplicate implementation.
{
 const standalone=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
 const part=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+a.length);assert(i>=0&&j>i);return s.slice(i,j)};
 for(const [surface,src] of [["desktop",html],["standalone",standalone]]){
  const store=new Map([["protected",'["historic"]'],["opened",'["old","confirmed"]'],["pendingMeta",'{"confirmed":{"reviewedAt":2}}'],["cohort",'{"fixture":true}']]);
  let reject=null,silent=false,sync=0,renders=0,logs=0;
  const rows=[{username:"one"},{username:"two"}];
  const c={Date,JSON,Set,Map,Object,Number,Error,String,console,
   protectedSet:new Set(["historic"]),pendingOpenedSet:new Set(["old","confirmed"]),pendingReviewedMeta:{confirmed:{reviewedAt:2}},
   reviewedMeta:{},doneSet:new Set(),profileHistory:{},igcProfileHistoryLoadError:false,
   activeFocusBatch:{kind:"main",rows,label:"fixture",openedAt:5},activeExtraReviewBatch:null,
   sessionStats:{protected:0,unprotected:0},selected:new Set(["one","two"]),visibleSelectedRows:()=>rows,allRows:rows,dateMatches:()=>true,
   LS_PROT:"protected",LS_PENDING_OPENED:"opened",LS_PENDING_REVIEW_META:"pendingMeta",LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"cohort",LS_DONE:"done",LS_REVIEW_META:"meta",
   localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){if(k===reject){if(silent)return;throw Error("quota")}store.set(k,String(v))},removeItem(k){if(k===reject){if(silent)return;throw Error("quota")}store.delete(k)}},
   igcCompactHistoryText:v=>JSON.stringify(v),igcObserveProfileHistory(raw,scope){c.igcProfileHistoryBaseline={raw,scope}},
   igcObserveFocusStorage(){},igcFocusStorageReady:()=>true,igcAssertFocusStorageCurrent(){},
   recordProfileHistory(user,event){const h=c.profileHistory[user]||{};c.profileHistory[user]={...h,[event]:(h[event]||0)+1}},
   msg(){},igcQueueStateSync(){sync++},applyFilters(){renders++},logAction(){logs++},
   currentMode:"following",makeReviewMeta:(row,decision,source)=>({reviewedAt:3,decision,reviewSource:source}),moduleLabel19:k=>k,
   FS:{active:true,kind:"main",label:"fixture",cohortOpenedAt:5},focusFunnelData:()=>({}),confirm:()=>true,
   renderPendingRequests(){},renderModuleDashboard(){},clearActiveFocusBatch(){c.activeFocusBatch=null;store.delete("cohort")}
  };
  c.window=c;c.IGC_INSTAGRAM_PROFILES={owner:"fixture-owner",active:"a",generation:1};
  vm.createContext(c);
  vm.runInContext(part(src,"function saveReviewedState(","function clearHiddenSelection(){"),c);
  vm.runInContext(part(src,"function igcStageHistoryEvents(","function clearExpiredSnoozes(){"),c);
  vm.runInContext(part(src,"function toggleProtected(username){","function exportCSV(mode){"),c);
  vm.runInContext(part(src,"function protectCurrentRange(){","\n}")+"\n}",c);
  const bytes=()=>JSON.stringify([...store].sort(([a],[b])=>a.localeCompare(b)));
  const before=bytes();
  for(const refusal of [false,true]){
   reject="protected";silent=refusal;
   c.toggleProtected("one");c.protectSelected();c.protectCurrentRange();c.unprotectSelected();
   assert.equal(bytes(),before);assert.deepEqual([...c.protectedSet],["historic"]);assert.equal(c.selected.size,2);
   assert.equal(c.sessionStats.protected,0);assert.equal(c.sessionStats.unprotected,0);assert.equal(renders,0);assert.equal(logs,0);assert.equal(sync,0);
  }
  reject=null;store.set("protected",'["historic","rival"]');
  c.protectSelected();assert.deepEqual([...c.protectedSet],["historic"]);assert.equal(store.get("protected"),'["historic","rival"]');
  store.set("protected",'["historic"]');
  c.protectSelected();assert.deepEqual([...c.protectedSet],["historic","one","two"]);assert.equal(c.selected.size,0);assert.equal(c.sessionStats.protected,2);assert.equal(sync,1);
  c.unprotectSelected();assert.deepEqual([...c.protectedSet],["historic"]);assert.equal(c.sessionStats.unprotected,2);
  const b=c.activeFocusBatch;
  vm.runInContext(part(src,"function safeBatchRow(","// The saved raw cohort is the last version"),c);
  const durableMain=JSON.stringify(c.igcEncodeActiveFocusBatch(b));store.set("cohort",durableMain);
  c.activeExtraReviewBatch={...b,rows:[{username:"obsolete"}]};
  vm.runInContext(part(src,"function clearPendingOpened(){","function exportPendingCSV("),c);
  const identity=c.IGC_INSTAGRAM_PROFILES;
  const preConfirm=bytes();c.confirm=()=>{identity.active="b";identity.generation++;return true};
  assert.equal(c.clearPendingOpened(),false,"Account changed while owner confirmed");assert.equal(bytes(),preConfirm);
  identity.active="a";identity.generation=1;
  c.confirm=()=>{store.set("opened",'["old","confirmed","rival"]');return true};
  assert.equal(c.clearPendingOpened(),false,"A competing Pending writer invalidates confirmation");
  assert.equal(store.get("opened"),'["old","confirmed","rival"]');assert(c.pendingOpenedSet.has("old"));
  store.set("opened",'["old","confirmed"]');c.confirm=()=>true;
  const pBefore=bytes();reject="history";silent=true;
  assert.equal(c.igcCommitPendingOpenedReset(),false);assert.equal(bytes(),pBefore);assert.equal(c.activeFocusBatch,b);
  reject=null;assert.equal(c.igcCommitPendingOpenedReset(),true);assert.deepEqual([...c.pendingOpenedSet],["confirmed"]);assert.equal(c.activeFocusBatch,b);assert.equal(c.profileHistory.old.unconfirmed,1);
  c.activeFocusBatch={kind:"pending",rows:[{username:"new"}],label:"pending",openedAt:6};
  c.pendingOpenedSet.add("new");store.set("opened",'["confirmed","new"]');
  const pending=c.activeFocusBatch;
  store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch({...pending,openedAt:7})));
  const rival=bytes();assert.equal(c.igcCommitPendingOpenedReset(),false,"Do not delete a replacement cohort");assert.equal(bytes(),rival);
  store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch(pending)));
  const p2=bytes();reject="cohort";silent=true;
  assert.equal(c.igcCommitPendingOpenedReset(),false);assert.equal(bytes(),p2);assert(c.pendingOpenedSet.has("new"));assert(c.activeFocusBatch);
  reject=null;assert.equal(c.igcCommitPendingOpenedReset(),true);assert.equal(c.activeFocusBatch,null);assert.deepEqual([...c.pendingOpenedSet],["confirmed"]);
  const u=part(src,"function unlockModule(kind){","\n  const text=\x60Destrabar Seguidores")+"}";
  vm.runInContext(u,c);c.pendingOpenedSet.add("opened");c.unlockModule("pending");assert(c.pendingOpenedSet.has("opened"));
  if(surface==="standalone"){
   vm.runInContext(part(src,"function fsCurrentCohort(row){","function pauseSingle(row,days=7)"),c);
   vm.runInContext(part(src,"function igcCommitFocusDecision(","function confirmSafeFocusReviewed("),c);
   c.activeBatchRowResolved=()=>false;
   c.activeFocusBatch=b;c.activeExtraReviewBatch=b;c.FS.cohort=b;
   const encoded=c.igcEncodeFocusBatchDictionary(b);store.set("cohort",JSON.stringify(encoded));c.FS.scope=c.igcLocalLedgerScope();
   const sBefore=bytes();reject="history";silent=true;
   assert.equal(c.saveSingleReview(rows[0],"keep"),false);assert.equal(bytes(),sBefore);assert(!c.doneSet.has("one"));assert(!c.protectedSet.has("one"));
   reject=null;c.IGC_INSTAGRAM_PROFILES.generation=3;
   assert.equal(c.saveSingleReview(rows[0],"keep"),false);assert.equal(bytes(),sBefore);
   c.FS.scope=c.igcLocalLedgerScope();c.igcProfileHistoryBaseline.scope=c.FS.scope;
   c.FS.cohort={...b};assert.equal(c.saveSingleReview(rows[0],"keep"),false);assert.equal(bytes(),sBefore);
   c.FS.cohort=b;assert.equal(c.saveSingleReview(rows[0],"keep"),true);assert(c.doneSet.has("one"));assert(c.protectedSet.has("one"));assert.equal(c.profileHistory.one.review,1);
  }
  // The new automation lane uses the same durable Following review ledger,
  // with explicit provenance for single and bulk confirmations.
  vm.runInContext(part(src,"function igcCommitFocusDecision(","function confirmSafeFocusReviewed("),c);
  const active={kind:"automation-active",label:"available",openedAt:20,rows:[{username:"autoone"},{username:"autotwo"}]};
  c.activeFocusBatch=c.activeExtraReviewBatch=active;store.set("cohort",JSON.stringify(c.igcEncodeActiveFocusBatch(active)));
  const autoBefore=bytes();reject="history";silent=true;
  assert.equal(c.igcCommitFocusDecision(active,"reviewed",true,"autoone"),false);assert.equal(bytes(),autoBefore);
  reject=null;assert.equal(c.igcCommitFocusDecision(active,"reviewed",true,"autoone"),true);
  assert.equal(c.reviewedMeta.autoone.mode,"following");assert.equal(c.reviewedMeta.autoone.reviewSource,"automation_active_review");
  assert(c.reviewedMeta.autoone.automationActiveReviewedAt>0);
  const remaining=c.activeFocusBatch;assert.equal(remaining.rows.length,1);assert.equal(remaining.rows[0].username,"autotwo");
  assert.equal(c.igcCommitFocusDecision(remaining,"reviewed",true),true);
  assert.equal(c.reviewedMeta.autotwo.mode,"following");assert.equal(c.reviewedMeta.autotwo.reviewSource,"automation_active_review");
  assert.equal(c.activeFocusBatch,null);
  console.log("PASS "+surface+": durable protection, scoped Pending reset, non-destructive Unlock, individual Focus");
 }
}


{
 const src=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
 const part=(a,b)=>{const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i);return src.slice(i,j)};
 const row={username:"fixture",href:"https://www.instagram.com/fixture/"};
 const other={username:"other",href:"https://www.instagram.com/other/"};
 let opened=0,rendered=0,scheduled=null;
 const c={Set,Map,Date,JSON,FS:{active:false,results:{}},activeFocusBatch:{kind:"main",label:"fixture",openedAt:42,rows:[row]},
  IGC_INSTAGRAM_PROFILES:{owner:"owner",active:"a",generation:1},
  igcLocalLedgerScope(){return JSON.stringify(c.IGC_INSTAGRAM_PROFILES)},
  igcFocusStorageReady:()=>true,activeBatchRowResolved:()=>false,closeSafeFocusPopup(){},
  document:{getElementById:()=>null},renderFs(){rendered++},fsCurrent(){return c.FS.rows[c.FS.index]},
  recordProfileHistory(){},saveProfileHistory(){},logAction(){},recordRowsHistory(){},msg(){},
  open(){opened++},setTimeout(fn){scheduled=fn},classicShowSafeFocus(){c.activeExtraReviewBatch=c.activeFocusBatch;return true}
 };
 c.window=c;vm.createContext(c);
 vm.runInContext(part("window.igcStartFocusSession=function","function saveSingleReview("),c);
 vm.runInContext(part("  window.showSafeFocusPopup=function","\n}"),c);
 const scope=c.igcLocalLedgerScope();
 c.showSafeFocusPopup("main",[row],"fixture");
 c.IGC_INSTAGRAM_PROFILES.generation=3; // A→B→A
 scheduled();assert.equal(c.FS.active,false);assert.equal(rendered,0);
 c.showSafeFocusPopup("main",[row],"fixture");c.activeFocusBatch={...c.activeFocusBatch};c.activeExtraReviewBatch=c.activeFocusBatch;
 scheduled();assert.equal(c.FS.active,false);assert.equal(rendered,0);
 assert.equal(c.igcStartFocusSession("main",[row],"fixture",scope,42),false);
 assert.equal(c.igcStartFocusSession("main",[other],"fixture"),false);
 assert.equal(c.igcStartFocusSession("main",[row],"fixture"),true);
 assert.equal(rendered,1);assert.equal(c.FS.rows[0].username,"fixture");
 c.IGC_INSTAGRAM_PROFILES.generation=4;
 c.igcFocusOpenCurrent();c.igcFocusReopenRemaining();assert.equal(opened,0);
 c.FS.scope=c.igcLocalLedgerScope();c.activeFocusBatch={kind:"main",openedAt:43,rows:[row]};
 c.igcFocusOpenCurrent();c.igcFocusReopenRemaining();assert.equal(opened,0);
 console.log("PASS: late standalone Focus overlay and stale manual navigation cannot reopen another account/cohort");
}

;(async()=>{
 const standalone=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
 const part=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+a.length);assert(i>=0&&j>i);return s.slice(i,j)};
 const ledger=s=>part(s,"// One Pending snapshot admission path","function pendingLabelMap(item){");
 assert.equal(ledger(html),ledger(standalone));
 assert.equal(part(html,"function pendingLabelMap(item){","function pendingAgeDays(row){"),part(standalone,"function pendingLabelMap(item){","function pendingAgeDays(row){"));
 assert.equal(part(html,"async function parseZipPending(items,zipName=","async function parseZipExtras(groups){"),part(standalone,"async function parseZipPending(items,zipName=","async function parseZipExtras(groups){"));
 for(const [surface,src] of [["desktop",html],["standalone",standalone]]){
  const initial=[{username:"saved",timestamp:1}],next=[{username:"fresh",timestamp:2}];
  const store=new Map([["pending",JSON.stringify(initial)],["review",'{"saved":{"reviewedAt":1}}'],["opened",'["saved"]']]);
  let writes=0,reject=false,silent=false,rendered=0;
  const messages=[],data={relationships_follow_requests_sent:[{string_list_data:[{value:"fresh",timestamp:2}]}]};
  const ctx={Date,Set,Map,Object,JSON,Error,String,Number,console,LS_PENDING_REQUESTS:"pending",
   pendingRequestsRaw:initial,IGC_INSTAGRAM_PROFILES:{owner:"fixture-owner",active:"a",generation:1,verified:true},
   localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){writes++;if(reject){if(silent)return;throw Error("quota")}store.set(k,v)},removeItem:k=>store.delete(k)},
   msg:m=>messages.push(m),document:{getElementById:id=>id==="pendingInput"?{files:[{name:"pending_follow_requests.json"}]}:null},
   extractPendingRequestsFromJSON:()=>next,pendingUnreadableEntries:()=>0,dedupePending:rows=>rows,
   readFile:async()=>JSON.stringify(data),renderPendingRequests(){rendered++},logAction(){}
  };
  ctx.window=ctx;vm.createContext(ctx);
  vm.runInContext(part(src,"function saveReviewedState(","function clearHiddenSelection(){"),ctx);
  vm.runInContext(ledger(src),ctx);
  // Production global manual importer must not require a ZIP-private name.
  vm.runInContext(part(src,"async function processPendingFiles(){","function pendingAgeDays(row){"),ctx);
  const before=JSON.stringify([...store]),old=ctx.igcCapturePendingSnapshot();
  for(const refusal of [false,true]){
   reject=true;silent=refusal;
   assert.equal(ctx.igcCommitPendingSnapshot(next,old),false);assert.equal(JSON.stringify([...store]),before);assert.equal(ctx.pendingRequestsRaw,initial);
  }
  reject=false;ctx.IGC_INSTAGRAM_PROFILES.generation=3;
  assert.equal(ctx.igcCommitPendingSnapshot(next,old),false);
  assert.equal(JSON.stringify([...store]),before);
  const observed=ctx.igcCapturePendingSnapshot();
  assert.equal(ctx.igcCommitPendingSnapshot([{username:"fresh"},{username:"FRESH"}],observed),false);
  assert.equal(ctx.igcCommitPendingSnapshot(next,observed),true);
  assert.equal(store.get("pending"),JSON.stringify(next));
  assert.equal(store.get("opened"),'["saved"]');assert.equal(store.get("review"),'{"saved":{"reviewedAt":1}}');
  assert.equal(ctx.igcCommitPendingSnapshot(initial,observed),false);
  const n=rendered;
  ctx.readFile=async()=>{ctx.IGC_INSTAGRAM_PROFILES.generation+=2;return JSON.stringify(data)};
  assert.equal(await ctx.processPendingFiles(),false);assert.equal(rendered,n);
  ctx.readFile=async()=>JSON.stringify(data);
  assert.equal(await ctx.processPendingFiles(),true);assert.equal(rendered,n+1);
  console.log("PASS "+surface+": Pending import actual ledger; stale scope, silent refusal, no private ZIP dependency");
 }
})().catch(error=>{console.error(error);process.exitCode=1});
