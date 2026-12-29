"use strict";
// P0 #371/#360 - evaluate actual production Focus persistence and recovery.
// A malformed saved cohort must NEVER be overwritten as an apparently empty
// queue, even after retries, account switching, rejected removal or reload.
const assert=require("node:assert/strict"),fs=require("node:fs");
const path=require("node:path"),vm=require("node:vm");
for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
  const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  function part(a,b){
    const x=html.indexOf(a),y=html.indexOf(b,x+a.length);
    assert(x>=0&&y>x,entry+": missing production function "+a);
    return html.slice(x,y);
  }
  const storage=new Map(), alerts=[],seen=[];
  let current="A",denyRead=false,denyWrite=false,denyRemove=false,approve=false;
  let writes=0,silentWrite=false,silentRemove=false;
  const key=k=>current+"::"+k;
  const store={
    getItem(k){if(denyRead)throw Error("SecurityError: denied read");return storage.get(key(k))??null},
    setItem(k,v){writes++;if(denyWrite)throw Error("QuotaExceededError: denied write");if(!silentWrite)storage.set(key(k),String(v))},
    removeItem(k){if(denyRemove)throw Error("SecurityError: denied remove");if(!silentRemove)storage.delete(key(k))}
  };
  const ctx={
    localStorage:store,console:{error(){},warn(){}},window:{},JSON,Date,Map,Set,Array,Math,Object,Number,
    LS_ACTIVE_FOCUS_BATCH:"activeFocus",activeFocusBatch:null,activeExtraReviewBatch:null,
    recordRowsHistory:()=>seen.push("history"),renderActiveBatchDock:()=>seen.push("render"),
    renderPendingRequests:()=>{},renderFollowersMutualTab:()=>{},renderModuleDashboard:()=>{},
    msg:(m,t)=>alerts.push([m,t]),confirm:()=>approve
  };
  vm.createContext(ctx);
  vm.runInContext(part("function safeBatchRow(","function activeBatchUserSet("),ctx);
  // Load the real production persistence/recovery functions into this VM.
  // Without this segment, setActiveFocusBatch can accidentally exercise an
  // incomplete harness rather than the verified storage implementation.
  vm.runInContext(part("function igcFocusStorageScope(","function activeBatchUserSet("),ctx);
  vm.runInContext(part("function setActiveFocusBatch(","function clearActiveFocusBatch("),ctx);
  vm.runInContext(part("function clearActiveFocusBatch(","function activeBatchRowResolved("),ctx);
  vm.runInContext(part("function forceClearStuckFocusBatch(","function recoverActiveFocusBatch("),ctx);
  const cohort={kind:"main",label:"owner-approved-focus-30",openedAt:5555,status:"opened_unconfirmed",
    rows:Array.from({length:30},(_,i)=>ctx.safeBatchRow({
      username:"person."+i,href:"https://www.instagram.com/person."+i+"/",
      name:"Person "+i,relation:"no_followback",riskScore:i,
      riskLevel:"high",riskReasons:["repeated reason","second reason"],
      iFollow:true,isFollower:i%2===0,followsBack:false
    }))};
  ctx.loadActiveFocusBatch();silentWrite=true;
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"silent save"),false);
  assert.equal(ctx.activeFocusBatch,null);assert.equal(storage.has("A::activeFocus"),false);
  assert.equal(seen.includes("history"),false);
  silentWrite=false;
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"verified save","",true),true);
  const verified=storage.get("A::activeFocus"),ref=ctx.activeFocusBatch;
  silentRemove=true;
  assert.throws(()=>ctx.clearActiveFocusBatch(),/readback differs/);
  assert.equal(ctx.activeFocusBatch,ref);assert.equal(storage.get("A::activeFocus"),verified);
  approve=true;assert.equal(ctx.forceClearStuckFocusBatch(),false);
  assert.equal(ctx.activeFocusBatch,ref);assert.equal(storage.get("A::activeFocus"),verified);
  silentRemove=false;ctx.clearActiveFocusBatch();approve=false;seen.length=0;writes=0;
  const originalHistory="UNCHANGED-CHRONOLOGY-789",originalReviews="789-previous-decisions";
  storage.set("A::activeFocus",'{invalid-json-saved-original');
  storage.set("A::reviewed",originalReviews);
  storage.set("A::pending","PENDING-ORIGINAL");
  storage.set("A::protected","PROTECTED-ORIGINAL");
  storage.set("A::history",originalHistory);
  const damaged=storage.get("A::activeFocus");
  ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,true,entry+": corrupt cohort is detected");
  ctx.activeFocusBatch=null;
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"declined"),false);
  assert.equal(storage.get("A::activeFocus"),damaged);
  assert.throws(()=>ctx.saveActiveFocusBatch(cohort),/explicit owner recovery/);
  assert.throws(()=>ctx.saveActiveFocusBatch(null),/explicit owner recovery/);
  approve=true;
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"new batch","",true),true,
    entry+": unreadable cohort must not block the next batch");
  assert.equal(ctx.activeFocusBatch.rows.length,30);
  const rebuiltRaw=storage.get("A::activeFocus");
  assert.notEqual(rebuiltRaw,damaged,"a successful explicit batch start commits its verified replacement");
  assert.equal(JSON.parse(rebuiltRaw).rows.length,30);
  assert.equal(ctx.igcFocusUnreadableBatch,false,"the unreadable flag clears only after verified replacement");
  assert.equal(seen.includes("history"),false);
  approve=false;
  // Recreate the orphan to verify that deletion still requires explicit owner recovery.
  storage.set("A::activeFocus",damaged);
  ctx.loadActiveFocusBatch();
  ctx.activeFocusBatch=null;
  assert.throws(()=>ctx.clearActiveFocusBatch(),/explicit owner recovery/);
  assert.equal(storage.get("A::activeFocus"),damaged);
  assert.equal(ctx.forceClearStuckFocusBatch(),false,"Deleting damaged evidence needs approval");
  assert.equal(storage.get("A::activeFocus"),damaged);
  approve=true;denyRemove=true;
  assert.equal(ctx.forceClearStuckFocusBatch(),false,
    "Denied disk removal never clears the unreadable saved batch");
  assert.equal(storage.get("A::activeFocus"),damaged);
  assert.equal(ctx.igcFocusUnreadableBatch,true);
  denyRemove=false;approve=false;
  // An independent second account must still operate, without modifying A.
  current="B";ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,false,"B must start with an independent empty cohort");
  ctx.activeFocusBatch=cohort;ctx.saveActiveFocusBatch();
  const exactB=storage.get("B::activeFocus");
  ctx.activeFocusBatch=null;ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,false,entry+": B must not inherit A's guard");
  assert.equal(ctx.activeFocusBatch.rows.length,30);
  assert.equal(storage.get("A::activeFocus"),damaged);
  // Returning A re-reads its actual saved record; B cannot mask the corruption.
  current="A";ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,true);
  assert.equal(ctx.activeFocusBatch,null);
  // The owner can replace the orphan with a newly built, verified cohort.
  approve=true;current="A";ctx.loadActiveFocusBatch();
  const beforeRecovery=storage.get("A::activeFocus");
  ctx.confirm=()=>{storage.set("A::activeFocus",beforeRecovery+' changed');return true};
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"raced","",true),false);
  assert.equal(storage.get("A::activeFocus"),beforeRecovery+' changed');
  storage.set("A::activeFocus",beforeRecovery);ctx.loadActiveFocusBatch();ctx.confirm=()=>approve;
  assert.equal(ctx.setActiveFocusBatch("main",cohort.rows,"confirmed replacement","",true),true);
  assert.equal(ctx.igcFocusUnreadableBatch,false);
  assert.equal(ctx.activeFocusBatch.rows.length,30);
  assert.equal(storage.get("A::reviewed"),originalReviews);
  assert.equal(storage.get("A::pending"),"PENDING-ORIGINAL");
  assert.equal(storage.get("A::protected"),"PROTECTED-ORIGINAL");
  assert.equal(storage.get("A::history"),originalHistory);
  assert.equal(storage.get("B::activeFocus"),exactB);
  // After successful explicit cleanup, normal saves and reloads work again.
  ctx.activeFocusBatch=cohort;ctx.saveActiveFocusBatch();
  ctx.activeFocusBatch=null;ctx.loadActiveFocusBatch();
  assert.equal(ctx.activeFocusBatch.rows.length,30);
  assert.equal(ctx.igcFocusUnreadableBatch,false);
  // Read permission errors are also fail-closed and never treated as empty.
  denyRead=true;ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,true);
  assert.throws(()=>ctx.saveActiveFocusBatch(),/explicit owner recovery/);
  denyRead=false;
  const safe=storage.get("A::activeFocus");
  assert.equal(safe!==null,true);
  ctx.loadActiveFocusBatch();assert.equal(ctx.igcFocusUnreadableBatch,false);
  current="C";ctx.loadActiveFocusBatch();
  assert.equal(ctx.igcFocusUnreadableBatch,false);
  assert.equal(ctx.activeFocusBatch,null,"Genuinely missing C cohort is not corruption");
  assert(alerts.some(([m])=>m.includes("rechazó eliminar la tanda")));
  // Valid JSON is not necessarily valid recovery evidence. An unknown codec,
  // malformed legacy rows or repeated case variants must not be rewritten.
  current="A";
  const invalidCohorts=[
    {...cohort,storageFormat:99},
    {...cohort,storageFormat:null},
    {...cohort,rows:[null]},
    {...cohort,rows:[{username:"bad/target"}]},
    {...cohort,rows:[{username:"person.0"},{username:"PERSON.0"}]},
    {...cohort,rows:[{username:"valid",href:{invalid:true}}]},
    {...ctx.igcEncodeActiveFocusBatch(cohort),rows:[
      ctx.igcEncodeActiveFocusBatch(cohort).rows[0],
      [...ctx.igcEncodeActiveFocusBatch(cohort).rows[0]]
    ]}
  ];
  for(const malformed of invalidCohorts){
    const raw=JSON.stringify(malformed);
    storage.set("A::activeFocus",raw);
    ctx.loadActiveFocusBatch();
    assert.equal(ctx.igcFocusUnreadableBatch,true,entry+": malformed JSON-shaped cohort must block recovery");
    assert.equal(ctx.activeFocusBatch,null);
    ctx.activeFocusBatch=cohort;
    assert.throws(()=>ctx.saveActiveFocusBatch(),/explicit owner recovery/);
    assert.equal(storage.get("A::activeFocus"),raw);
    assert.equal(storage.get("A::reviewed"),originalReviews);
    assert.equal(storage.get("A::history"),originalHistory);
    assert.equal(storage.get("B::activeFocus"),exactB);
  }
  storage.set("A::activeFocus",JSON.stringify(cohort));ctx.loadActiveFocusBatch();
  const prior=storage.get("A::activeFocus");
  ctx.activeFocusBatch={...cohort,rows:[{username:"person.0"},{username:"PERSON.0"}]};
  assert.throws(()=>ctx.saveActiveFocusBatch(),/Duplicate saved Focus identity/);
  assert.equal(storage.get("A::activeFocus"),prior);
  ctx.loadActiveFocusBatch();
  assert.equal(ctx.activeFocusBatch.rows.length,30);
  assert.equal(ctx.igcFocusUnreadableBatch,false);
  // Another window restores a new valid cohort after this window loaded A.
  // Reject save, implicit clear, resolved pruning, and review commit before
  // any other ledger changes; reloading explicitly admits the new cohort.
  vm.runInContext(part("function pruneResolvedActiveFocusBatch(","function forceClearStuckFocusBatch("),ctx);
  ctx.activeBatchRowResolved=()=>true;
  vm.runInContext(part("function igcCommitFocusDecision(","function igcCommitFocusUnconfirmed("),ctx);
  const oldBatch=ctx.activeFocusBatch;
  const replaced={...cohort,openedAt:7777,label:"restored-new-cohort"};
  const replacedBytes=JSON.stringify(replaced);
  storage.set("A::activeFocus",replacedBytes);
  const writesBefore=writes;
  assert.throws(()=>ctx.saveActiveFocusBatch(),/changed in another window/);
  assert.throws(()=>ctx.clearActiveFocusBatch(),/changed in another window/);
  assert.equal(ctx.pruneResolvedActiveFocusBatch(),false);
  assert.equal(ctx.igcCommitFocusDecision(oldBatch,"reviewed"),false);
  assert.equal(writes,writesBefore);
  assert.equal(storage.get("A::activeFocus"),replacedBytes);
  assert.equal(ctx.activeFocusBatch,oldBatch);
  assert.equal(storage.get("A::reviewed"),originalReviews);
  assert.equal(storage.get("A::history"),originalHistory);
  ctx.loadActiveFocusBatch();
  assert.equal(ctx.activeFocusBatch.label,"restored-new-cohort");
  // A blocking confirm dialog can outlive the raw cohort it described.
  const newerBytes=JSON.stringify({...replaced,openedAt:8888,label:"changed-during-confirm"});
  ctx.confirm=()=>{storage.set("A::activeFocus",newerBytes);return true;};
  assert.equal(ctx.forceClearStuckFocusBatch(),false);
  assert.equal(storage.get("A::activeFocus"),newerBytes);
  assert.equal(ctx.activeFocusBatch.label,"restored-new-cohort");
  ctx.confirm=()=>approve;
  ctx.loadActiveFocusBatch();
  // Even byte-identical storage in a different native scope must not admit a
  // delayed operation after A -> B -> A generation change.
  ctx.window.IGC_INSTAGRAM_PROFILES={owner:"fixture-owner",active:"A",generation:0};
  ctx.loadActiveFocusBatch();
  ctx.window.IGC_INSTAGRAM_PROFILES.generation=2;
  assert.throws(()=>ctx.saveActiveFocusBatch(),/changed in another window/);
  assert.equal(ctx.igcCommitFocusDecision(ctx.activeFocusBatch,"reviewed"),false);
  assert.equal(storage.get("A::activeFocus"),newerBytes);
  ctx.loadActiveFocusBatch();
  delete ctx.window.IGC_INSTAGRAM_PROFILES;
  ctx.loadActiveFocusBatch();
  // The packaged Desktop audit wrapper must not relabel a previous cohort
  // or emit batch_opened on failed storage. The audit ID is persisted once.
  if(entry.startsWith("desktop/")){
    const events=[];
    ctx.A={batchCtx:null};
    ctx.device=()=>({id:"synthetic-device",type:"desktop",label:"Desktop"});
    let next=0;ctx.uid=()=>"synthetic-batch-"+(++next);
    ctx.clean=u=>String(u).toLowerCase();
    ctx.add=e=>events.push(e);
    ctx.igcAuditReportAsync=()=>{};
    ctx.window.setActiveFocusBatch=ctx.setActiveFocusBatch;
    vm.runInContext(part("if(typeof window.setActiveFocusBatch==='function'&&!window.setActiveFocusBatch.__auditWrapped)",
      "if(typeof window.openConfirmedFocusRows==='function'"),ctx);
    const original=ctx.activeFocusBatch,bytes=storage.get("A::activeFocus");
    denyWrite=true;
    assert.equal(ctx.window.setActiveFocusBatch("main",cohort.rows,"rejected"),false);
    assert.equal(ctx.activeFocusBatch,original);
    assert.equal(storage.get("A::activeFocus"),bytes);
    assert.equal(events.length,0);
    assert.equal(ctx.A.batchCtx,null);
    assert.equal(original.auditBatchId,undefined);
    denyWrite=false;
    assert.equal(ctx.window.setActiveFocusBatch("main",cohort.rows,"replacement"),false);
    assert.equal(ctx.activeFocusBatch,original);assert.equal(storage.get("A::activeFocus"),bytes);
    assert.equal(events.length,0);
    ctx.clearActiveFocusBatch();
    const beforeWrites=writes;
    assert.equal(ctx.window.setActiveFocusBatch("main",cohort.rows,"saved"),true);
    assert.equal(writes-beforeWrites,1,"audit identity must be part of first write");
    assert.equal(events.length,1);
    assert.equal(events[0].batchId,ctx.activeFocusBatch.auditBatchId);
    assert.equal(JSON.parse(storage.get("A::activeFocus")).auditBatchId,events[0].batchId);
    assert.equal(ctx.A.batchCtx,null);
    // Confirm and manual audit wrappers previously re-read an unchanged old
    // Reviewed timestamp (>=) in a later timer, crediting cancelled writes.
    const reviewEvents=[];
    ctx.addReviewEvent=(u,details)=>reviewEvents.push({u,details});
    ctx.reviewedMeta={"person.0":{reviewedAt:100,reviewReason:"old"}};
    ctx.pendingReviewedMeta={};
    ctx.activeFocusBatch=ctx.activeExtraReviewBatch={kind:"main",label:"test",
      auditBatchId:"batch-reviewed",rows:[{username:"person.0"}]};
    let commit=false,closed=false;
    ctx.window.confirmSafeFocusReviewed=()=>{
      if(commit)ctx.reviewedMeta["person.0"]={reviewedAt:100,reviewReason:"new"};
      return closed;
    };
    ctx.window.toggleDone=(_u,on)=>{
      if(commit){if(on)ctx.reviewedMeta["person.0"]={reviewedAt:101,reviewReason:"manual"};
      else delete ctx.reviewedMeta["person.0"];}
    };
    ctx.visibleSelectedRows=()=>[{username:"person.0"},{username:"person.0"}];
    ctx.window.markSelectedDone=()=>{
      if(commit)ctx.reviewedMeta["person.0"]={reviewedAt:102,reviewReason:"selected"};
    };
    vm.runInContext(part("function igcAuditReviewMeta(","window.igcAuditDebugState=A;"),ctx);
    const eventsBefore=events.length;
    assert.equal(ctx.window.confirmSafeFocusReviewed(),false);
    ctx.window.toggleDone("person.0",true);ctx.window.markSelectedDone();
    assert.equal(reviewEvents.length,0,"unchanged prior reviews cannot become new events");
    assert.equal(events.length,eventsBefore);
    commit=true;
    assert.equal(ctx.window.confirmSafeFocusReviewed(),false,"cleanup failure after actual ledger commit");
    assert.equal(reviewEvents.length,1,"same-millisecond replacement is a committed review");
    assert.equal(events.length,eventsBefore,"uncleared cohort not completed");
    closed=true;
    assert.equal(ctx.window.confirmSafeFocusReviewed(),true);
    assert.equal(reviewEvents.length,2);
    assert.equal(events.at(-1).action,"batch_completed");
    ctx.window.toggleDone("person.0",true);
    ctx.window.markSelectedDone();
    assert.equal(reviewEvents.length,4,"bulk duplicates are credited once");
    ctx.window.toggleDone("person.0",false);
    assert.equal(events.at(-1).action,"review_removed");
  }
  console.log("PASS "+entry+": malformed Focus preserves bytes and 789 history, explicit replacement, A-B-A, denied/owner confirmed delete");
}
