"use strict";
// GRANADA P0 #360/#371: exercise production bulk-review codec and BOTH HTML
// entrypoints with simulated quota, second-key failure, dual owner profiles,
// 30 confirmed users, 789 prior Reviewed and legacy modal callbacks.
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");

for(const entry of [
  "desktop/ig_cleaner_pro_v120_27_synced_companion.html",
  "index.html"
]){
  const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  function extract(from,to){
    const a=html.indexOf(from),b=html.indexOf(to,a+from.length);
    assert(a>=0&&b>a,entry+": missing "+from);
    return html.slice(a,b);
  }
  // Under test: real production transactional helper, not a test copy.
  const helpers=extract("function igcCommitFocusDecision(","function confirmSafeFocusReviewed(){");
  const markedExtra=extract("function markExtraFocusNotReviewed(){","function confirmExtraFocusReviewed(");
  const confirmed=extract("function confirmSafeFocusReviewed(){","function snoozeSafeFocusBatch(");
  let active="A",failKey="",throwOnGet=false,writeHook=null,generation=0;
  const raw=new Map(),warnings=[],sync=[];
  const fullKey=k=>active+"::"+k;
  const localStorage={
    getItem(k){if(throwOnGet)throw Error("denied");return raw.get(fullKey(k))??null},
    setItem(k,v){
      if(k===failKey){const e=Error("quota");e.name="QuotaExceededError";throw e}
      if(writeHook?.(k,String(v))===false)return;
      raw.set(fullKey(k),String(v));
    },
    removeItem(k){if(k===failKey)throw Error("quota");if(writeHook?.(k,null)===false)return;raw.delete(fullKey(k))}
  };
  let cleared=0,hidden=0;
  const priorUsers=Array.from({length:789},(_,i)=>"prior."+i);
  const originalReviewed=Object.fromEntries(priorUsers.map(username=>[username,{reviewedAt:777,decision:"keep"}]));
  const state={
    Date,Math,Array,Set,JSON,Map,console,
    localStorage,window:{igcQueueStateSync:k=>sync.push(k),IGC_INSTAGRAM_PROFILES:{
      owner:"fixture_owner",get active(){return active},get generation(){return generation}}},
    LS_REVIEW_META:"review-meta",LS_DONE:"done",LS_PROT:"protected",
    LS_PENDING_REVIEW_META:"pending-meta",LS_PENDING_OPENED:"pending-opened",LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"cohort",
    profileHistory:{},igcProfileHistoryLoadError:false,
    igcCompactHistoryText:v=>JSON.stringify(v),
    igcObserveProfileHistory:(raw,scope)=>{state.igcProfileHistoryBaseline={raw,scope}},
    igcObserveFocusStorage:()=>{cleared++},
    recordProfileHistory(u,event,details){const h=state.profileHistory[u]||{};state.profileHistory[u]={...h,events:[...(h.events||[]),{event,details}]}},
    reviewedMeta:{...originalReviewed},doneSet:new Set(priorUsers),
    protectedSet:new Set(["protected.old"]),pendingReviewedMeta:{},
    pendingOpenedSet:new Set(),activeFocusBatch:null,activeExtraReviewBatch:null,
    currentMode:"following",
    makeReviewMeta:(row,decision,source)=>({mode:"following",reviewedAt:Date.now(),
      relation:"no",followsBack:false,isFollower:false,reviewReason:decision,reviewSource:source}),
    msg:(s,t)=>warnings.push({s,t}),recordRowsHistory:()=>{},
    confirm:()=>true,pendingDecisionLabel:x=>x,
    document:{getElementById:()=>({value:"reviewed"})},
    clearActiveFocusBatch:()=>{cleared++;state.activeFocusBatch=null;state.activeExtraReviewBatch=null},
    forceClearStuckFocusBatch:()=>{},closeExtraFocusModal:()=>{hidden++},
    closeSafeFocusPopup:()=>{hidden++},closeFocusDialogAfterDecision:()=>{hidden++},
    renderPendingRequests:()=>{},buildRows:()=>{},applyFilters:()=>{},
    renderFollowersAllWorkspace:()=>{},renderFollowersMutualTab:()=>{},
    renderModuleDashboard:()=>{},cleanupResolvedActiveBatch:()=>{},
    renderActiveBatchDock:()=>{},forceLiveRefresh:()=>{},
    logAction:()=>{},maybeContinueGuidedSession:()=>{}
  };
  vm.createContext(state);
  vm.runInContext(extract("function safeBatchRow(","// The saved raw cohort is the last version"),state);
  vm.runInContext(helpers,state);
  vm.runInContext(extract("function igcLocalLedgerScope(){","// Stage protection"),state);
  vm.runInContext(extract("function igcStageHistoryEvents(","function igcCommitSnoozeRows("),state);
  vm.runInContext(confirmed,state);
  function seed(){
    raw.set(fullKey("review-meta"),JSON.stringify(state.reviewedMeta));
    raw.set(fullKey("done"),JSON.stringify([...state.doneSet]));
    raw.set(fullKey("protected"),JSON.stringify([...state.protectedSet]));
    raw.set(fullKey("pending-meta"),JSON.stringify(state.pendingReviewedMeta));
    raw.set(fullKey("pending-opened"),JSON.stringify([...state.pendingOpenedSet]));
  }
  seed();
  const rows=Array.from({length:30},(_,n)=>({username:"target."+n,riskScore:n,riskLevel:"alto"}));
  const batch={kind:"main",label:"Focus 30",rows};
  state.activeFocusBatch=batch;state.activeExtraReviewBatch=batch;
  raw.set(fullKey("cohort"),JSON.stringify(batch));
  const before=Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::")));
  // A stale overlay or ABA transition inside the native confirmation must not commit.
  state.activeExtraReviewBatch={...batch};
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),before);
  state.activeExtraReviewBatch=batch;
  state.confirm=()=>{generation+=2;return true};
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),before);
  assert.equal(sync.length,0);assert.equal(cleared,0);
  state.confirm=()=>true;
  for(const change of [{openedAt:123},{reviewMode:"double"},{rows:[...rows.slice(0,-1),{username:"rival"}]},
    {rows:[{...rows[0],iFollow:true},...rows.slice(1)]}]){
    raw.set(fullKey("cohort"),JSON.stringify({...batch,...change}));
    const rival=Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::")));
    assert.equal(state.confirmSafeFocusReviewed(),false,entry+": saved cohort evidence differs");
    assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),rival);
    assert.equal(state.doneSet.size,789);assert.equal(cleared,0);
  }
  raw.set(fullKey("cohort"),before["A::cohort"]);
  failKey="done";
  assert.equal(state.confirmSafeFocusReviewed(),false,entry+": failure must not announce confirmation");
  assert.equal(cleared,0,entry+": never clear cohort on failed second write");
  assert.equal(hidden,0,entry+": never close modal on failed persistence");
  assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),before,
    entry+": second-write rejection restores every durable byte");
  assert.equal(state.doneSet.size,789);
  assert.equal(Object.keys(state.reviewedMeta).length,789);
  assert.equal(sync.length,0);
  failKey="";
  writeHook=k=>k==="done"?false:undefined;
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),before);
  assert.equal(state.doneSet.size,789);assert.equal(sync.length,0);assert.equal(cleared,0);
  writeHook=k=>{if(k==="done"){raw.set("A::review-meta",JSON.stringify({competitor:{reviewedAt:1}}));return false;}};
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.deepEqual(JSON.parse(raw.get("A::review-meta")),{competitor:{reviewedAt:1}});
  assert.equal(state.doneSet.size,789);assert.equal(sync.length,0);
  raw.set("A::review-meta",before["A::review-meta"]);
  const bOriginal='["other.account"]';raw.set("B::done",bOriginal);
  writeHook=k=>{if(k==="done"){active="B";generation++;return false;}};
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.equal(raw.get("B::done"),bOriginal);assert.equal(raw.has("B::review-meta"),false);
  assert.equal(state.doneSet.size,789);assert.equal(sync.length,0);
  active="A";generation++;raw.set("A::review-meta",before["A::review-meta"]);writeHook=null;
  state.igcFocusStorageBaseline={raw:"fixture"};state.igcFocusStorageReady=()=>true;
  state.igcAssertFocusStorageCurrent=()=>{};
  raw.set("A::done",JSON.stringify([...priorUsers,"other.window"]));
  const external=raw.get("A::done");
  assert.equal(state.confirmSafeFocusReviewed(),false);
  assert.equal(raw.get("A::done"),external);assert.equal(state.doneSet.size,789);
  raw.set("A::done",before["A::done"]);state.igcFocusStorageBaseline=null;
  for(const key of ["history","cohort"]){
    for(const silent of [false,true]){
      failKey=silent?"":key;writeHook=silent?k=>k!==key:null;
      assert.equal(state.confirmSafeFocusReviewed(),false,entry+" "+key+" "+silent);
      assert.deepEqual(Object.fromEntries([...raw].filter(([k])=>k.startsWith("A::"))),before);
      assert.equal(state.doneSet.size,789);assert.equal(state.activeFocusBatch,batch);
      assert.equal(Object.keys(state.profileHistory).length,0);assert.equal(cleared,0);
    }
  }
  failKey="";writeHook=null;
  assert.equal(state.confirmSafeFocusReviewed(),true,entry+": retry successfully commits exact 30");
  assert.equal(state.doneSet.size,819);
  assert.equal(JSON.parse(raw.get("A::done")).length,819);
  assert.equal(Object.keys(JSON.parse(raw.get("A::review-meta"))).length,819);
  assert.equal(cleared,1);
  assert.equal(raw.has("A::cohort"),false);
  assert.equal(JSON.parse(raw.get("A::history"))["target.0"].events.length,1);
  assert.equal(sync.length,1);
  assert.equal(state.reviewedMeta["target.0"].mode,"following");
  assert.equal(state.reviewedMeta["target.0"].iFollow,true);
  for(const user of priorUsers){
    assert(state.doneSet.has(user),"An earlier reviewed account must remain confirmed: "+user);
    assert.equal(state.reviewedMeta[user].reviewedAt,777,
      "An earlier review timestamp must be preserved: "+user);
  }
  // Simulated refresh: committed 789+30 must restore from the exact saved bytes.
  const beforeRefresh=JSON.stringify([...state.doneSet].sort());
  state.doneSet=new Set(JSON.parse(raw.get("A::done")));
  state.reviewedMeta=JSON.parse(raw.get("A::review-meta"));
  assert.equal(JSON.stringify([...state.doneSet].sort()),beforeRefresh);
  assert.equal(Object.keys(state.reviewedMeta).length,819);
  // Genuine new B user may add to B without causing a rebound in A.
  active="B";state.doneSet=new Set();state.reviewedMeta={};
  state.protectedSet=new Set();seed();
  assert.equal(state.igcCommitFocusDecision({kind:"main",rows:[{username:"b.user"}],label:"B"},"reviewed"),true);
  assert.deepEqual(JSON.parse(raw.get("B::done")),["b.user"]);
  assert.equal(JSON.parse(raw.get("A::done")).length,819,"Switch A-B-A must preserve 789 earlier + 30 new decisions");
  active="A";
  state.doneSet=new Set(JSON.parse(raw.get("A::done")));
  state.reviewedMeta=JSON.parse(raw.get("A::review-meta"));
  state.protectedSet=new Set(JSON.parse(raw.get("A::protected")));
  // Keep on mutual must add protections ONLY if all three keys commit.
  const mutual={kind:"mutual",rows:[{username:"mutual.new"}],label:"Mutuals"};
  const prior=[...raw];
  failKey="protected";
  assert.equal(state.igcCommitFocusDecision(mutual,"keep"),false);
  assert.deepEqual([...raw],prior,"Third-key protection rejection must restore meta+done");
  assert(!state.doneSet.has("mutual.new"));
  assert(!state.protectedSet.has("mutual.new"));
  failKey="";
  assert.equal(state.igcCommitFocusDecision(mutual,"keep"),true);
  assert(state.protectedSet.has("mutual.new"));
  assert.deepEqual(JSON.parse(raw.get("A::protected")).sort(),["mutual.new","protected.old"]);
  // Pending double-check must archive earlier verdict and never partially
  // write reviewed metadata if its opened ledger is full.
  state.pendingReviewedMeta={"pending.old":{reviewedAt:11,decision:"keep",label:"old"}};
  state.pendingOpenedSet=new Set(["pending.old"]);seed();
  const pending={kind:"pending",reviewMode:"double",rows:[{username:"pending.old",riskScore:4},
    {username:"pending.new",riskScore:2}],label:"Pending Double Check"};
  const priorPendingMeta=raw.get("A::pending-meta"),priorOpened=raw.get("A::pending-opened");
  failKey="pending-opened";
  assert.equal(state.igcCommitFocusDecision(pending,"reviewed"),false);
  assert.equal(raw.get("A::pending-meta"),priorPendingMeta);
  assert.equal(raw.get("A::pending-opened"),priorOpened);
  assert.equal(state.pendingReviewedMeta["pending.old"].decision,"keep");
  failKey="";
  assert.equal(state.igcCommitFocusDecision(pending,"reviewed"),true);
  const saved=JSON.parse(raw.get("A::pending-meta"));
  assert.equal(saved["pending.old"].previousReviews[0].decision,"keep");
  assert.equal(saved["pending.new"].reviewSource,"pending_double_check");
  assert.deepEqual(JSON.parse(raw.get("A::pending-opened")).sort(),["pending.new","pending.old"]);
  // Legacy "Couldn't review yet" must not ERASE prior reviewed/follow decisions.
  state.pendingOpenedSet.add("fresh.unreviewed");
  state.pendingReviewedMeta["pending.old"]={reviewedAt:99,decision:"keep"};
  seed();
  const decisionBefore=JSON.stringify(state.pendingReviewedMeta);
  state.igcCommitFocusUnconfirmed({kind:"pending",label:"Focus",rows:[
    {username:"pending.old"},{username:"fresh.unreviewed"}]});
  assert.equal(JSON.stringify(state.pendingReviewedMeta),decisionBefore);
  assert(state.pendingOpenedSet.has("pending.old"));
  assert(!state.pendingOpenedSet.has("fresh.unreviewed"));
  // A refused retry cannot release a cohort or record history.
  state.pendingOpenedSet.add("retry.target");seed();
  const retry={kind:"pending",label:"Focus",rows:[{username:"retry.target"}]};
  const originalRetry=raw.get("A::pending-opened");
  const historyBefore=JSON.stringify(state.profileHistory);
  writeHook=k=>k==="pending-opened"?false:undefined;
  assert.equal(state.igcCommitFocusUnconfirmed(retry),false);
  assert.equal(JSON.stringify(state.profileHistory),historyBefore);assert(state.pendingOpenedSet.has("retry.target"));
  assert.equal(raw.get("A::pending-opened"),originalRetry);
  writeHook=k=>{if(k==="history"){raw.set("A::pending-opened",JSON.stringify(["new.window"]));return false}};
  assert.equal(state.igcCommitFocusUnconfirmed(retry),false);
  assert.deepEqual(JSON.parse(raw.get("A::pending-opened")),["new.window"]);
  assert(state.pendingOpenedSet.has("retry.target"));
  raw.set("A::pending-opened",originalRetry);
  writeHook=k=>{if(k==="history"){active="B";generation++;return false}};
  const bBefore=raw.get("B::pending-opened");
  assert.equal(state.igcCommitFocusUnconfirmed(retry),false);
  assert.equal(raw.get("B::pending-opened"),bBefore);
  active="A";generation++;raw.set("A::pending-opened",originalRetry);writeHook=null;
  state.igcProfileHistoryBaseline={raw:raw.get("A::history"),scope:state.igcLocalLedgerScope()};
  state.igcFocusStorageBaseline={raw:"fixture"};
  raw.set("A::pending-meta",JSON.stringify({...state.pendingReviewedMeta,"retry.target":{reviewedAt:999}}));
  assert.equal(state.igcCommitFocusUnconfirmed(retry),false);
  assert.equal(raw.get("A::pending-opened"),originalRetry);assert.equal(JSON.stringify(state.profileHistory),historyBefore);
  seed();state.igcFocusStorageBaseline=null;
  assert.equal(state.igcCommitFocusUnconfirmed(retry),true);
  assert(!state.pendingOpenedSet.has("retry.target"));
  assert.equal(state.profileHistory["retry.target"].events.length,1);
  // The older extra Focus dialog delegates, never reimplements destructive deletions.
  vm.runInContext(markedExtra,state);
  let delegated=0;
  state.markSafeFocusNotReviewed=()=>{delegated++;return true};
  state.activeExtraReviewBatch=mutual;
  assert.equal(state.markExtraFocusNotReviewed(),true);
  assert.equal(delegated,1);
  // A denied read is as safe as a denied write: no false change to RAM.
  throwOnGet=true;
  const beforeDone=JSON.stringify([...state.doneSet]);
  assert.equal(state.igcCommitFocusDecision({kind:"main",rows:[{username:"fail.read"}]},"reviewed"),false);
  assert.equal(JSON.stringify([...state.doneSet]),beforeDone);
  throwOnGet=false;
  assert(warnings.some(x=>x.s.includes("NO confirmé")));
  console.log("PASS "+entry+": 789 prior+30-person atomic Focus commit, refresh, A-B-A, Pending double, protected, denial and legacy no-undo");
}
