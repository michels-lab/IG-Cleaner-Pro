"use strict";
// Real-source quota/fail-closed acceptance for BOTH app entrypoints. The
// standalone browser must not use a larger/less-safe Focus format than Desktop.
const fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const assert=require("node:assert/strict");

for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
  const src=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  const extract=(a,b)=>{
    const start=src.indexOf(a),end=src.indexOf(b,start+a.length);
    assert(start>0&&end>start,entry+": missing "+a);
    return src.slice(start,end);
  };
  const codec=extract("function safeBatchRow(","function activeBatchUserSet(");
  const lifecycle=extract("function igcFocusStorageDiagnostic(","function activeBatchRowResolved(");
  new vm.Script(codec+"\n"+lifecycle);
  const memory=new Map([
    ["reviewed",JSON.stringify({permanent:{reviewedAt:100}})],
    ["pending","P".repeat(8000)],
    ["history","H".repeat(12000)]
  ]);
  let cap=Infinity,denyRemoval=false;
  const localStorage={
    getItem:key=>memory.get(key)??null,
    setItem(key,value){
      const total=[...memory].filter(([k])=>k!==key).reduce((n,[k,v])=>n+k.length+v.length,0);
      if(total+key.length+String(value).length>cap){
        const e=Error("quota");e.name="QuotaExceededError";throw e;
      }
      memory.set(key,String(value));
    },
    removeItem(key){
      if(denyRemoval){const e=Error("security");e.name="SecurityError";throw e}
      memory.delete(key);
    }
  };
  const warnings=[],window={igcFocusWriteAttempt:null},trace=[];
  const state={
    JSON,Array,Number,Math,Date,Set,Object,console:{error:()=>{},warn:()=>{}},
    localStorage,window,LS_ACTIVE_FOCUS_BATCH:"focus-cohort",
    activeFocusBatch:null,activeExtraReviewBatch:null,
    renderActiveBatchDock:()=>trace.push("render"),
    recordRowsHistory:()=>trace.push("history"),
    msg:(text)=>warnings.push(String(text))
  };
  vm.createContext(state);vm.runInContext(codec+"\n"+lifecycle,state,{timeout:3000});
  const rows=Array.from({length:30},(_,i)=>({
    username:"target."+i,href:"https://www.instagram.com/target."+i+"/",
    name:"Target "+i,relation:"not_following_back",riskScore:i,
    riskLevel:"high",riskReasons:["suspicious","no_followback"],
    timestamp:123456+i,dateMain:100,dateOther:101,
    iFollow:true,isFollower:i%2===0,followsBack:i%3===0,relationGood:i%4===0
  }));
  const stableBefore=new Map(memory);
  const preview={kind:"main",label:"Focus 30",rows:rows.map(r=>state.safeBatchRow(r)),
    openedAt:Date.now(),status:"opened_unconfirmed"};
  const normal=JSON.stringify(state.igcEncodeActiveFocusBatch(preview));
  const smaller=JSON.stringify(state.igcEncodeFocusBatchQuota(preview));
  assert(smaller.length<normal.length,entry+": compact fallback must reduce active cohort");
  const base=[...memory].reduce((n,[k,v])=>n+k.length+v.length,0);
  cap=base+"focus-cohort".length+smaller.length+10;
  assert.equal(state.setActiveFocusBatch("main",rows,"Focus 30","",true),true);
  assert.equal(trace.filter(x=>x==="history").length,0,
    "Deferred history must not imply browser tabs opened");
  const persisted=memory.get("focus-cohort");
  assert.equal(JSON.parse(persisted).storageFormat,3,
    entry+": quota-limited active Focus must use v3 instead of raw rows");
  assert.equal(memory.get("reviewed"),stableBefore.get("reviewed"));
  assert.equal(memory.get("pending"),stableBefore.get("pending"));
  assert.equal(memory.get("history"),stableBefore.get("history"));
  const originalRef=state.activeFocusBatch;
  cap=1;
  assert.equal(state.setActiveFocusBatch("main",rows,"Rejected cohort","",true),false,
    entry+": exhausted storage must reject a different cohort");
  assert.equal(state.activeFocusBatch,originalRef);
  assert.equal(state.activeExtraReviewBatch,originalRef);
  assert.equal(memory.get("focus-cohort"),persisted);
  assert(warnings.some(x=>x.includes("almacenamiento")),entry+": owner must see storage warning");
  assert(!state.window.igcLastFocusStorageError?.includes("target."),
    "Diagnostics cannot expose private target handles");
  state.activeFocusBatch=null;
  state.loadActiveFocusBatch();
  assert.equal(state.activeFocusBatch.rows.length,30);
  assert.deepEqual(JSON.parse(JSON.stringify(state.activeFocusBatch.rows)),
    JSON.parse(JSON.stringify(preview.rows)));
  denyRemoval=true;
  const savedRef=state.activeFocusBatch;
  assert.throws(()=>state.clearActiveFocusBatch(),/security/);
  assert.equal(state.activeFocusBatch,savedRef,
    "A failed durable removal cannot erase the recoverable RAM cohort");
  assert.equal(memory.get("focus-cohort"),persisted);
  denyRemoval=false;state.clearActiveFocusBatch();
  assert.equal(state.activeFocusBatch,null);
  assert.equal(memory.has("focus-cohort"),false);

  if(entry==="index.html"){
    // Execute the real standalone pause/Retry/Focus path, NOT test copies.
    // Deliberately use a mutable DOM mock to verify the user cannot click
    // Reviewed, reopen, or snooze an unsaved/never-opened failed cohort.
    const mainSource=extract("let igcFailedFocusBatch=null;","\n</script>");
    vm.runInContext(extract("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch("),state);
    vm.runInContext(extract("function igcLocalLedgerScope(){","// Stage protection"),state);
    state.activeBatchRowResolved=()=>false;
    state.pendingRequestsRaw=rows;
    new vm.Script(mainSource);
    const ids=[
      "safeFocusPopup","safeFocusTitle","safeFocusText","safeConfirmPreview",
      "safeFocusList","safeFocusConfirmBtn","safeFocusReopenBtn",
      "safeFocusNotReviewedBtn","safeFocusSnooze7Btn","safeFocusSnooze30Btn",
      "safeFocusDecision","safeFocusRetryStorageBtn"
    ];
    const ui=new Map(ids.map(id=>[id,{
      style:{display:"none"},classList:{add(){},remove(){}},
      textContent:"",innerHTML:"",disabled:false
    }]));
    state.document={getElementById:id=>ui.get(id)||null};
    state.esc=str=>String(str).replaceAll("&","&amp;").replaceAll("<","&lt;");
    state.currentMode="following";
    state.window.IGC_INSTAGRAM_PROFILES={active:"A"};
    // Establish the newly mocked account scope before the first action, as
    // normal workspace initialization does. Merely changing the account
    // object after a read must not authorize writing the old cohort.
    state.loadActiveFocusBatch();
    let opens=0;
    state.window.open=()=>{trace.push("open");opens++};
    state.allMainFocusOpenableRows=()=>rows;
    state.focusBatchFill=actual=>actual;
    state.showSafeFocusPopup=()=>trace.push("review");
    const actions=[];
    state.logAction=(type,text)=>actions.push(String(text));
    state.forceLiveRefresh=()=>{};
    state.closeSafeFocusPopup=()=>{};
    vm.runInContext(mainSource,state,{timeout:3000});
    for(const id of [
      "safeFocusConfirmBtn","safeFocusReopenBtn","safeFocusNotReviewedBtn",
      "safeFocusSnooze7Btn","safeFocusSnooze30Btn","safeFocusRetryStorageBtn"
    ])assert(src.includes('id="'+id+'"'),entry+": visible recovery control "+id);
    cap=1;
    const beforeBlocked=new Map(memory);
    assert.equal(state.openConfirmedFocusRows(rows,"Focus 30","main",30),false);
    assert.equal(opens,0,"Rejected cohort MUST NOT request any Chrome tab");
    assert(!trace.includes("review"),"Rejected cohort cannot offer a false confirmation");
    assert.equal(ui.get("safeFocusTitle").textContent,"Focus paused · storage");
    assert.equal(ui.get("safeFocusRetryStorageBtn").style.display,"block");
    assert.equal(ui.get("safeFocusConfirmBtn").disabled,true);
    assert.equal(ui.get("safeFocusReopenBtn").disabled,true);
    assert.equal(ui.get("safeFocusNotReviewedBtn").disabled,true);
    assert.equal(ui.get("safeFocusDecision").disabled,true);
    assert.equal(ui.get("safeFocusList").innerHTML.includes("Not opened · save failed"),true);
    assert.equal(ui.get("safeFocusText").textContent.includes("Retry save and open"),true);
    assert(!ui.get("safeFocusText").textContent.includes("target."),
      "Storage error diagnostics must never disclose private usernames");
    assert.deepEqual([...memory],[...beforeBlocked],"Quota error must preserve every stored byte");
    assert.equal(vm.runInContext("igcFailedFocusBatch.rows.length",state),30);

    // Owner switches accounts after a failure. Retry must never borrow A's
    // saved preview to open in B or in a different mode.
    cap=Infinity;
    state.window.IGC_INSTAGRAM_PROFILES.active="B";
    assert.equal(state.igcRetryFailedFocus(),false);
    assert.equal(opens,0);
    state.window.IGC_INSTAGRAM_PROFILES.active="A";
    state.currentMode="pending";
    assert.equal(state.igcRetryFailedFocus(),false);
    assert.equal(opens,0);
    state.currentMode="following";

    // Even if current live list / ZIP changes between failure and retry,
    // the explicit Retry must use exactly the original 30 saved usernames.
    state.focusBatchFill=()=>{throw Error("Retry may NOT refill from changed ZIP")};
    assert.equal(state.igcRetryFailedFocus(),true);
    assert.equal(opens,30,"Explicit Retry must request precisely 30 original Chrome tabs");
    assert(trace.indexOf("review")>=0&&trace.indexOf("review")<trace.indexOf("open"),
      "Reviewed recovery must be visible before popups are requested");
    assert.equal(ui.get("safeFocusConfirmBtn").disabled,false);
    assert.equal(ui.get("safeFocusRetryStorageBtn").style.display,"none");
    assert.equal(vm.runInContext("igcFailedFocusBatch",state),null);
    const persistedAfterRetry=state.igcDecodeActiveFocusBatch(JSON.parse(memory.get("focus-cohort")));
    assert.deepEqual(persistedAfterRetry.rows.map(x=>x.username),rows.map(x=>x.username));
    assert.deepEqual(memory.get("reviewed"),stableBefore.get("reviewed"));
    assert.deepEqual(memory.get("pending"),stableBefore.get("pending"));
    assert.deepEqual(memory.get("history"),stableBefore.get("history"));
    assert(actions.every(t=>!t.includes("perfiles abiertos")),
      "Window.open with noopener does not prove that Chrome really opened a tab");
    assert(actions.some(t=>t.includes("pestañas solicitadas")),
      "The audit must count requests, not claim that accounts were visited");

    // Pending has an extra opened/visited-cycle ledger. A quota rejection
    // there MUST roll back the RAM counter and request NO Chrome tabs, even
    // though the separate active cohort was already saved successfully.
    state.clearActiveFocusBatch();
    const existingPending=["prior.pending"];
    state.pendingOpenedSet=new Set(existingPending);
    memory.set("pending-opened",JSON.stringify(existingPending));
    let rejectPendingLedger=true;
    state.LS_PENDING_OPENED="pending-opened";
    const setItem=localStorage.setItem.bind(localStorage);
    localStorage.setItem=(key,value)=>{
      if(key==="pending-opened"&&rejectPendingLedger)throw Error("QuotaExceededError");
      setItem(key,value);
    };
    vm.runInContext(extract("function igcLocalLedgerScope(){","// Stage protection"),state);
    state.activeBatchRowResolved=()=>false;
    state.pendingAnyFocusCandidates=()=>rows;
    state.focusBatchFill=selected=>selected;
    const opensBeforePending=opens,historyBefore=memory.get("history");
    assert.equal(state.openConfirmedFocusRows(rows,"Pending Focus 30","pending",30),false);
    assert.equal(opens,opensBeforePending,
      "Pending second-ledger quota rejection cannot request Chrome tabs");
    assert.equal(ui.get("safeFocusTitle").textContent,
      "Pending Focus pausado · guardado incompleto");
    assert.deepEqual([...state.pendingOpenedSet],existingPending,
      "Pending RAM counter must be rolled back after save refusal");
    assert.equal(memory.get("pending-opened"),JSON.stringify(existingPending),
      "Saved Pending previous decisions cannot change when second key fails");
    assert.equal(state.activeFocusBatch.kind,"pending",
      "Already-durable Pending cohort stays recoverable for manual review");
    assert.equal(memory.get("history"),historyBefore,
      "No phantom open history for rejected Pending cycle");
    // The older modal and toolbar Reopen handlers must not bypass the
    // secondary Pending ledger check while that storage key is rejected.
    const safeReopen=extract("function reopenSafeFocusBatch(", "function markSafeFocusNotReviewed(");
    const toolbarReopen=extract("function igcReopenSavedFocusBatch(", "function markActiveFocusNotReviewed(");
    vm.runInContext(safeReopen+"\n"+toolbarReopen,state,{timeout:3000});
    state.activeExtraReviewBatch=state.activeFocusBatch;
    assert.equal(state.reopenSafeFocusBatch(),false,
      "Review Reopen must fail closed if Pending journal is unwritable");
    assert.equal(state.reopenActiveFocusBatch(),false,
      "Toolbar Reopen must fail closed if Pending journal is unwritable");
    assert.equal(opens,opensBeforePending,"Reopen fallbacks cannot bypass Pending quota gate");
    assert.deepEqual([...state.pendingOpenedSet],existingPending);
    state.clearActiveFocusBatch();
    rejectPendingLedger=false;
    assert.equal(state.openConfirmedFocusRows(rows,"Pending Focus 30","pending",30),true);
    assert.equal(opens,opensBeforePending+30);
    assert.equal(JSON.parse(memory.get("pending-opened")).length,31);
    assert(JSON.parse(memory.get("pending-opened")).includes("prior.pending"));
    assert.equal(memory.get("reviewed"),stableBefore.get("reviewed"),
      "Pending opening must not mutate Reviewed confirmations");
  }
  console.log("PASS "+entry+": saved v3 Focus, full quota, retry, exact old reviews, durable removal and standalone browser guard");
}


/* Execute the real durable modal and the deferred standalone handoff. */
{
  for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
    const source=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
    const begin=source.indexOf("function showSafeFocusPopup(kind,rows,label){");
    const finish=source.indexOf("\nfunction ",begin+1);
    const elements=new Map();
    for(const id of ["safeFocusTitle","safeFocusText","safeFocusDecision","safeFocusConfirmBtn","safeFocusPopup","safeFocusList"])
      elements.set(id,{style:{},classList:{add(){}},value:"still_pending"});
    const rows=[{username:"fixture.user"}];
    const batch={kind:"pending",label:"Fixture",reviewMode:"double",rows,openedAt:10};
    let recovery=null;
    const c={activeFocusBatch:batch,activeExtraReviewBatch:null,lastPendingBatch:[],lastMutualBatch:[],
      activeBatchRowResolved:()=>false,msg:()=>{},document:{getElementById:id=>elements.get(id)||null},
      igcSetFocusRecoveryUI:value=>{recovery=value},esc:String,focusContextText:()=>'',focusContextHtml:()=>'',
      igcWhyOpened:()=>'',igcProfileHistoryText:()=>'',igcReviewChangeInfo:()=>({text:''}),igcStableRelationInfo:()=>({stable:false})};
    vm.createContext(c);vm.runInContext(source.slice(begin,finish),c);
    assert.equal(c.showSafeFocusPopup("pending",rows,"Fixture"),true);
    assert.equal(elements.get("safeFocusDecision").value,"reviewed");
    assert.equal(elements.get("safeFocusTitle").textContent,"Pending Double Check · second review");
    assert(elements.get("safeFocusText").textContent.startsWith("Saved batch of 1 profiles."));
    assert(elements.get("safeFocusText").textContent.includes("not yet requested"));
    assert.equal(recovery,false);
  }
  const source=fs.readFileSync(path.join(__dirname,"..","index.html"),"utf8");
  const begin=source.indexOf("if(typeof classicShowSafeFocus==='function'){");
  const finish=source.indexOf("// Keep the new Command Center",begin);
  const timers=[],starts=[],rows=[{username:"fixture.user"}];
  let scope="A",allow=false,ready=true;
  const c={window:{},activeFocusBatch:null,activeExtraReviewBatch:null,
    igcLocalLedgerScope:()=>scope,igcFocusStorageReady:()=>ready,
    activeBatchRowResolved:()=>false,setTimeout:fn=>timers.push(fn),
    igcStartFocusSession:(...args)=>starts.push(args),
    classicShowSafeFocus:()=>{if(!allow)return false;
      c.activeFocusBatch=c.activeExtraReviewBatch={kind:"pending",label:"Fixture",rows,openedAt:10};return true}};
  vm.createContext(c);vm.runInContext(source.slice(begin,finish),c);
  const show=()=>c.window.showSafeFocusPopup("pending",rows,"Fixture");
  assert.equal(show(),false);assert.equal(timers.length,0);
  allow=true;assert.equal(show(),true);assert.equal(timers.length,1);
  timers.shift()();assert.equal(starts.length,1);assert.equal(starts[0][4],10);
  assert.equal(show(),true);scope="B";timers.shift()();assert.equal(starts.length,1);
  scope="A";assert.equal(show(),true);
  c.activeFocusBatch=c.activeExtraReviewBatch={...c.activeFocusBatch};
  timers.shift()();assert.equal(starts.length,1);
  assert.equal(show(),true);ready=false;timers.shift()();assert.equal(starts.length,1);
}


/* Individual decisions must reduce the saved cohort in the same verified
 * transaction. Test final-key refusal, retry and exact compact row survival. */
{
  for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
    const src=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
    const cut=(a,b)=>{const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i);return src.slice(i,j)};
    const code=cut("function safeBatchRow(","function activeBatchUserSet(")+"\n"+
      cut("function igcCommitLedgerPlan(","// The second-pass visit ledger")+"\n"+
      cut("function igcCommitFocusDecision(","\nfunction ");
    const memory=new Map();let deny=false,scope="A";
    const c={window:{},LS_ACTIVE_FOCUS_BATCH:"cohort",LS_REVIEW_META:"meta",LS_DONE:"done",LS_PROT:"prot",
      LS_PENDING_REVIEW_META:"pending",LS_PENDING_OPENED:"opened",activeFocusBatch:null,activeExtraReviewBatch:null,
      reviewedMeta:{},doneSet:new Set(),protectedSet:new Set(),pendingReviewedMeta:{},pendingOpenedSet:new Set(),profileHistory:{},
      msg:()=>{},igcLocalLedgerScope:()=>scope,
      localStorage:{getItem:k=>memory.get(k)??null,setItem(k,v){if(deny&&k==="cohort")throw Error("quota");memory.set(k,v)},
        removeItem(k){if(deny&&k==="cohort")throw Error("security");memory.delete(k)}},
      igcReadCohortForMutation:()=>memory.get("cohort")??null,
      igcStageHistoryEvents:(events)=>({next:{events},entry:{key:"history",expected:memory.get("history")??null,raw:JSON.stringify(events)}}),
      igcObserveProfileHistory:()=>{},igcNotifyLedgerCommit:()=>{},
      makeReviewMeta:(row,decision,source)=>({decision,source,iFollow:true})};
    vm.createContext(c);vm.runInContext(code,c);
    const rows=["fixture.one","fixture.two"].map(username=>c.safeBatchRow({username,href:"https://www.instagram.com/"+username+"/",iFollow:false}));
    const cohort={kind:"followers",label:"Fixture",openedAt:10,count:2,rows};
    c.activeFocusBatch=c.activeExtraReviewBatch=cohort;
    const raw=JSON.stringify(c.igcEncodeFocusBatchQuota(cohort));memory.set("cohort",raw);
    deny=true;assert.equal(c.igcCommitFocusDecision(cohort,"reviewed",true,"fixture.one"),false);
    assert.equal(memory.get("cohort"),raw);assert.equal(memory.has("meta"),false);assert.equal(memory.has("done"),false);
    assert.equal(memory.has("history"),false);assert.equal(c.activeFocusBatch,cohort);assert.equal(c.doneSet.size,0);
    deny=false;assert.equal(c.igcCommitFocusDecision(cohort,"reviewed",true,"fixture.one"),true);
    assert.equal(c.doneSet.size,1);assert.equal(c.reviewedMeta["fixture.one"].iFollow,false);
    assert.equal(c.activeFocusBatch.rows.length,1);assert.equal(c.activeFocusBatch.rows[0].username,"fixture.two");
    assert.equal(JSON.parse(memory.get("cohort")).storageFormat,3);
    assert.equal(JSON.stringify(JSON.parse(memory.get("cohort")).rows[0]),JSON.stringify(JSON.parse(raw).rows[1]));
    assert.equal(c.igcCommitFocusDecision(cohort,"reviewed",true,"fixture.two"),false);
    const remaining=c.activeFocusBatch;
    deny=true;assert.equal(c.igcCommitFocusDecision(remaining,"reviewed",true,"fixture.two"),false);
    assert.equal(c.doneSet.size,1);assert.equal(c.activeFocusBatch,remaining);assert.equal(memory.has("cohort"),true);
    deny=false;assert.equal(c.igcCommitFocusDecision(remaining,"reviewed",true,"fixture.two"),true);
    assert.equal(c.doneSet.size,2);assert.equal(c.activeFocusBatch,null);assert.equal(memory.has("cohort"),false);
  }
}


/* Individual Reviewed Open uses the saved cohort at the moment of the click.
 * No raw target href remains in the actual rendered control. */
{
 for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
  const source=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  const cut=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i+a.length);assert(i>=0&&j>i);return source.slice(i,j)};
  const code=cut("function showSafeFocusPopup(","\nfunction ")+
    cut("function igcOpenReviewedFocusMember(","\nfunction ")+
    cut("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch(");
  const run=scenario=>{
   let scope="A",trace=[],ready=true,readable=true,resolved=false;
   const row={username:"fixture.one",href:"https://www.instagram.com/fixture.one/"};
   const batch={kind:scenario==="cycle"?"main":"pending",label:"fixture",openedAt:10,reviewMode:scenario==="cycle"?"double":"primary",rows:[row]};
   const button={dataset:{igcReviewMember:"0"}},nodes=new Map();
   const node=id=>{if(!nodes.has(id))nodes.set(id,{style:{},classList:{add(){},remove(){}},contains:x=>x===button});return nodes.get(id)};
   const registry={active:"A",owner:"fixture",generation:1,accounts:[{account_key:"A",username:"owner"}]};
   const c={activeFocusBatch:batch,activeExtraReviewBatch:null,activeBatchRowResolved:()=>resolved,
     igcLocalLedgerScope:()=>scope,igcFocusStorageReady:()=>ready,igcReadCohortForMutation:()=>readable?"saved":null,
     document:{getElementById:node},lastPendingBatch:[],lastMutualBatch:[],esc:String,focusContextHtml:()=>'',focusContextText:()=>'',
     igcSetFocusRecoveryUI:()=>{},igcWhyOpened:()=>'',igcProfileHistoryText:()=>'',igcReviewChangeInfo:()=>({text:''}),
     igcStableRelationInfo:()=>({stable:false}),igcBatchQuality:()=>({}),msg:()=>{},protectedSet:new Set(),pendingRequestsRaw:[row],
     window:{IGC_INSTAGRAM_PROFILES:registry,open:url=>{trace.push("tab:"+url);if(scenario==="popup")throw Error("rejected");}},
     igcEnsurePendingOpenedBeforeTabs:()=>{trace.push("ledger");if(scenario==="ledger-aba")scope="A/3";return scenario!=="quota"},
     igcEnsureRecheckCycleRows:()=>{trace.push("cycle");batch.reviewCycleEpoch=99;return true},
     recordRowsHistory:()=>trace.push("history")};
   vm.createContext(c);vm.runInContext(code,c);
   assert.equal(c.showSafeFocusPopup(batch.kind,batch.rows,batch.label),true);
   assert.match(node("safeFocusList").innerHTML,/button[^>]+data-igc-review-member="0"/);
   assert(!node("safeFocusList").innerHTML.includes('href="https://'));
   if(scenario==="aba")scope="A/3";
   if(scenario==="resolved")resolved=true;
   if(scenario==="protected")c.protectedSet.add("FIXTURE.ONE");
   if(scenario==="gone")c.pendingRequestsRaw=[];
   if(scenario==="self")registry.accounts[0].username="fixture.one";
   if(scenario==="changed")row.href="https://www.instagram.com/different/";
   if(scenario==="stale")c.activeFocusBatch={...batch};
   if(scenario==="storage")ready=false;
   if(scenario==="missing")readable=false;
   if(scenario==="hidden")node("safeFocusPopup").style.display="none";
   node("safeFocusList").onclick({target:{closest:()=>button}});
   return trace;
  };
  for(const scenario of ["aba","resolved","protected","gone","self","changed","stale","storage","missing","hidden"])
    assert.deepEqual(run(scenario),[],entry+" "+scenario);
  for(const scenario of ["ledger-aba","quota"])assert.deepEqual(run(scenario),["ledger"]);
  assert.deepEqual(run("cycle"),["cycle"]);
  assert.deepEqual(run("popup"),["ledger","tab:https://www.instagram.com/fixture.one/"]);
  assert.deepEqual(run("valid"),["ledger","tab:https://www.instagram.com/fixture.one/","history"]);
 }
}
