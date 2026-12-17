"use strict";
/* Pending Double Check: a second pass must NEVER clear original decisions. */
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function extract(start,end){
 const a=html.indexOf(start),b=html.indexOf(end,a+start.length);
 assert(a>=0&&b>a,"Production function missing: "+start);
 return html.slice(a,b);
}
for(const token of [
 'id="pendingDoubleCheckStats"','onclick="igcPendingDoubleCheckAll()"',
 'onclick="igcPendingDoubleCheckSelected()"','onclick="igcPendingDoubleResetCycle()"',
 'function igcPendingDoubleCheckOne(username)','function igcPendingDoubleToggleSelected(username,checked)',
 'igcPendingDoubleSelected.has(r.username)','igcPendingDoubleSeen().has(r.username)',
 "activeFocusBatch.reviewMode='double'","pendingReviewedMeta[r.username]",
 "batch.reviewMode==='double'&&previous.reviewedAt"
]) assert(html.includes(token),"Missing real UI/state contract: "+token);
const store=new Map(),messages=[],opened=[],events=[],openHistory=[],trace=[],data={
 A:Array.from({length:45},(_,i)=>"request"+String(i+1).padStart(2,"0")),
 B:["separate01","separate02"]
},metadata={
 A:Object.fromEntries(data.A.map(u=>[u,{reviewedAt:100,decision:"still_pending",label:"first-review"}])),
 B:Object.fromEntries(data.B.map(u=>[u,{reviewedAt:100,decision:"reviewed",label:"other"}]))
};
const oldA=JSON.stringify(metadata.A),oldB=JSON.stringify(metadata.B);
store.set("A::pending-reviewed",oldA);store.set("B::pending-reviewed",oldB);
let account="A", allow=true,qualityChecks=0,saves=0,failSeenWrite=false,silentSeenWrite=false,historyWrites=0;
const ctx={
 console,Map,Set,Array,Object,Date,Number,String,Math,JSON,encodeURIComponent,
 cleanUsername:u=>String(u||"").toLowerCase().trim(),
 localStorage:{
  getItem:key=>store.get(account+"::"+key)||null,
  setItem:(key,value)=>{if(failSeenWrite&&key==="igc_pending_double_check_seen_v1")throw Error("QuotaExceededError");if(silentSeenWrite&&key==="igc_pending_double_check_seen_v1")return;store.set(account+"::"+key,String(value));if(key==="igc_pending_double_check_seen_v1")trace.push("cycle")},
  removeItem:key=>store.delete(account+"::"+key)
 },
 IGC_INSTAGRAM_PROFILES:{active:"A",accounts:[{account_key:"A",username:"owner_a"},{account_key:"B",username:"owner_b"}]},
 protectedSet:new Set(),
 pendingRows:()=>data[account].map(u=>({
  username:u,href:"https://www.instagram.com/"+u+"/",
  reviewed:!!metadata[account][u]?.reviewedAt,snoozed:false,riskScore:0,riskLevel:"bajo"
 })),
 pendingOldestFirstSort:(a,b)=>a.username.localeCompare(b.username),
 activeFocusBatch:null,activeExtraReviewBatch:null,pendingReviewedMeta:metadata.A,
 pendingSnoozeMap:{},pendingOpenedSet:new Set(data.A),
 LS_PENDING_REVIEW_META:"pending-reviewed",LS_PENDING_OPENED:"pending-opened",LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"active",
 profileHistory:{},igcProfileHistoryLoadError:false,igcCompactHistoryText:v=>JSON.stringify(v),
 igcObserveProfileHistory:(raw,scope)=>{ctx.igcProfileHistoryBaseline={raw,scope}},igcObserveFocusStorage:()=>{},
 document:{getElementById:id=>({value:"still_pending"})},
 msg:(message,level)=>messages.push({message,level}),
 pendingDecisionLabel:decision=>String(decision),
 confirm:()=>allow,
 igcConfirmBatchQuality:()=>{qualityChecks++;return allow},
 setActiveFocusBatch(kind,rows,label,reviewMode='',deferHistory=false){
  ctx.activeFocusBatch={kind,rows:rows.map(r=>({...r})),label,openedAt:Date.now(),status:"opened_unconfirmed"};
  if(reviewMode==='double'&&kind==='pending')ctx.activeFocusBatch.reviewMode='double';
  ctx.activeExtraReviewBatch=ctx.activeFocusBatch;
  ctx.saveActiveFocusBatch();
  if(!deferHistory)ctx.recordRowsHistory(rows,'open',{kind,label});
  return true;
 },
 recordRowsHistory(rows,event,details){historyWrites++;if(event==="open"){openHistory.push(Array.from(rows,r=>r.username));trace.push("history")}if(event==="review")rows.forEach(r=>events.push({u:r.username,event,details}));},
 saveActiveFocusBatch:()=>{store.set(account+"::active",JSON.stringify(ctx.activeFocusBatch));saves++;trace.push("cohort")},
 showSafeFocusPopup:()=>assert.equal(ctx.activeBatchRowResolved(ctx.activeFocusBatch.rows[0],"pending"),false,
  "Original review cannot auto-close a second review"),
 logAction:(type,message,details)=>events.push({type,message,details}),
 renderPendingRequests:()=>{},renderModuleDashboard:()=>{},renderFollowersMutualTab:()=>{},
 closeSafeFocusPopup:()=>{},closeExtraFocusModal:()=>{},closeFocusDialogAfterDecision:()=>{},
 savePendingReviewedMeta:()=>{},savePendingOpened:()=>{},saveProfileHistory:()=>{},
 recordProfileHistory(u,event,details){const h=ctx.profileHistory[u]||{};ctx.profileHistory[u]={...h,events:[...(h.events||[]),{event,details}]}},
 clearActiveFocusBatch:()=>{ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null},
 cleanupResolvedActiveBatch:()=>{},renderActiveBatchDock:()=>{},
 forceLiveRefresh:()=>{},maybeContinueGuidedSession:()=>{},
};
let excludedPending=new Set(),membershipReads=0;
Object.defineProperty(ctx,"pendingRequestsRaw",{get:()=>{membershipReads++;return data[account].filter(u=>!excludedPending.has(u)).map(username=>({username}))}});
ctx.window=ctx;ctx.window.open=url=>{opened.push({account,url});trace.push("tab");return null};
vm.createContext(ctx);
vm.runInContext(extract("function safeBatchRow(","// The saved raw cohort is the last version"),ctx);
vm.runInContext(extract("function activeBatchRowResolved(row,kind){","function pruneResolvedActiveFocusBatch(){"),ctx);
vm.runInContext(extract("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch(){"),ctx);
vm.runInContext(extract("function igcLocalLedgerScope(){","// Stage protection and optional review history"),ctx);
vm.runInContext(extract("function igcStageHistoryEvents(","function igcCommitSnoozeRows("),ctx);
vm.runInContext(extract("const IGC_PENDING_DOUBLE_SEEN=","function pendingCandidateRows(){"),ctx);
assert.equal(ctx.igcPendingDoubleRows().length,45);
assert(membershipReads<=3,"One Pending inventory per selection, not per candidate");
assert.equal(ctx.igcPendingDoubleCheckAll(),true);
assert.equal(ctx.activeFocusBatch.kind,"pending");
assert.equal(ctx.activeFocusBatch.reviewMode,"double");
assert.equal(ctx.activeFocusBatch.rows.length,30);
assert.equal(ctx.igcPendingDoubleRows().length,15);
assert.equal(opened.length,30);
assert.equal(JSON.stringify(metadata.A),oldA,"Opening second round must never modify first reviews");
assert.equal(ctx.activeBatchRowResolved({username:"request01"},"pending"),false);
assert.equal(JSON.parse(store.get("A::active")).reviewMode,"double","Batch recoverable after reload");
// Cannot launch a second batch over an unconfirmed batch.
assert.equal(ctx.igcPendingDoubleCheckAll(),false);
assert.equal(ctx.igcPendingDoubleRows().length,15);
const snapshot=JSON.stringify(metadata.A), openedLedger=[...ctx.pendingOpenedSet];
ctx.profileHistory={};
vm.runInContext(extract("function markSafeFocusNotReviewed(","function confirmSafeFocusReviewed(){"),ctx);
ctx.markSafeFocusNotReviewed();
assert.equal(JSON.stringify(metadata.A),snapshot,"Unconfirmed second round cannot erase review");
assert.deepEqual([...ctx.pendingOpenedSet],openedLedger,"Unconfirmed second round cannot erase opened ledger");
assert.equal(ctx.igcPendingDoubleCheckAll(),true);
assert.equal(ctx.activeFocusBatch.rows.length,15);
assert.equal(opened.length,45,"Second 15 complete same 45-person cycle");
assert.equal(ctx.igcPendingDoubleRows().length,0);
assert.equal(ctx.igcPendingDoubleCheckAll(),false,"Never recycle previously seen in same cycle");
// Explicit reset only after no pending batch, and never modifies prior decisions.
const reviewedAfterConfirmation=JSON.stringify(metadata.A);
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
allow=false;assert.equal(ctx.igcPendingDoubleResetCycle(),false);
assert.equal(ctx.igcPendingDoubleRows().length,0);
allow=true;assert.equal(ctx.igcPendingDoubleResetCycle(),true);
assert.equal(ctx.igcPendingDoubleRows().length,45);
assert.equal(JSON.stringify(metadata.A),reviewedAfterConfirmation);
// Single and selected do not require wiping reviewed marks.
assert.equal(ctx.igcPendingDoubleCheckOne("request45"),true);
assert.equal(ctx.activeFocusBatch.rows.length,1);
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
assert.equal(ctx.igcPendingDoubleToggleSelected("request01",true),true);
assert.equal(ctx.igcPendingDoubleToggleSelected("request02",true),true);
assert.equal(ctx.igcPendingDoubleCheckSelected(),true);
assert.deepEqual(Array.from(ctx.activeFocusBatch.rows,r=>r.username),["request01","request02"]);
// Confirm a new decision: archive old review, update only selected, keep audit event.
vm.runInContext(extract("function confirmSafeFocusReviewed(){","function snoozeSafeFocusBatch(days){"),ctx);
store.set("A::pending-reviewed",JSON.stringify(ctx.pendingReviewedMeta));
store.set("A::pending-opened",JSON.stringify([...ctx.pendingOpenedSet]));
assert.equal(ctx.confirmSafeFocusReviewed(),true);
// Transactional commit replaces the in-memory snapshot only AFTER all keys persist.
metadata.A=ctx.pendingReviewedMeta;
assert.equal(metadata.A.request01.decision,"still_pending");
assert.equal(metadata.A.request01.reviewSource,"pending_double_check");
assert.equal(metadata.A.request01.previousReviews.length,1);
assert.equal(metadata.A.request01.previousReviews[0].reviewedAt,100);
assert.equal(metadata.A.request03.reviewedAt,100,"No unrelated decision may be rewritten");
assert.equal(ctx.activeFocusBatch,null);
assert(ctx.profileHistory.request01.events.some(e=>e.event==="review"&&e.details.mode==="double_check"));
assert.equal(store.has("A::active"),false);
// Account A and B have independent double-cycle storage and selection.
const afterA=store.get("A::igc_pending_double_check_seen_v1");
account="B";ctx.IGC_INSTAGRAM_PROFILES.active="B";ctx.pendingReviewedMeta=metadata.B;
assert.equal(ctx.igcPendingDoubleRows().length,2);
assert.equal(ctx.igcPendingDoubleCheckSelected(),false,"A selection must not appear in B");
assert.equal(ctx.igcPendingDoubleCheckAll(),true);
assert.equal(ctx.activeFocusBatch.rows.length,2);
assert.equal(JSON.stringify(metadata.B),oldB);
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
account="A";ctx.IGC_INSTAGRAM_PROFILES.active="A";ctx.pendingReviewedMeta=metadata.A;
assert.equal(store.get("A::igc_pending_double_check_seen_v1"),afterA);
assert.equal(ctx.igcPendingDoubleRows().length,42);
assert(qualityChecks>=5&&saves>=4);

 
// A second review has double mode in its FIRST durable cohort write.
// Rejecting the independent cycle ledger must neither request Chrome tabs nor
// record fake opens; original reviewed decisions stay unchanged.
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
ctx.igcPendingDoubleSaveSeen(new Set());
const originalReviewed=JSON.stringify(metadata.A),openedBefore=opened.length;
const historyBefore=historyWrites,savesBefore=saves;
failSeenWrite=true;
assert.equal(ctx.igcPendingDoubleCheckAll(),false,
 "A rejected Pending Double Check cycle write must fail closed");
assert.equal(saves,savesBefore+1,
 "Double-mode cohort must require exactly ONE durable active-cohort write");
assert.equal(ctx.activeFocusBatch.reviewMode,"double");
assert.equal(JSON.parse(store.get("A::active")).reviewMode,"double",
 "The FIRST saved cohort must include double review mode even if ledger fails");
assert.equal(opened.length,openedBefore,"No tabs when the cycle ledger fails");
assert.equal(historyWrites,historyBefore,
 "Rejected cycle ledger must not persist phantom open-history events");
assert.equal(ctx.igcPendingDoubleSeen().size,0,
 "Failed ledger must not mark profiles visited");
assert.equal(JSON.stringify(metadata.A),originalReviewed,
 "Old Pending reviews cannot be changed by failed second pass");
assert(messages.some(x=>/Double Check pausado/.test(x.message)));
failSeenWrite=false;
assert.equal(ctx.igcPendingDoubleCheckAll(),false,
 "A recoverable failed cohort must not be overwritten");
// A broken review dialog must stop tab requests but preserve recovery.
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
ctx.showSafeFocusPopup=()=>{throw Error("Dialog failure")};
assert.equal(ctx.igcPendingDoubleCheckOne("request01"),false);
assert.equal(opened.length,openedBefore);
assert.equal(ctx.activeFocusBatch.reviewMode,"double");
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
ctx.igcPendingDoubleSaveSeen(new Set());
ctx.showSafeFocusPopup=()=>{trace.push("modal");return true};
trace.length=0;
// A thrown first popup must not prevent the remaining real tab requests.
const oldOpen=ctx.window.open;
let attemptCount=0;
ctx.window.open=url=>{attemptCount++;if(attemptCount===1)throw Error("PopupDenied");opened.push({account,url});trace.push("tab");return null};
assert.equal(ctx.igcPendingDoubleStart(ctx.igcPendingDoubleRows(false).slice(0,3),"pending double retry"),true);
assert.equal(attemptCount,3);
assert.deepEqual(trace,["cohort","cycle","modal","tab","tab","history"],
 "Runtime order is cohort -> cycle -> visible review -> successful requests -> history");
assert.deepEqual(openHistory.at(-1),["request02","request03"],
 "Rejected first popup must not be journaled as a requested opening");
assert.equal(opened.length,openedBefore+2);
assert.equal(ctx.activeFocusBatch.reviewMode,"double");
assert.equal(historyWrites,historyBefore+1,
 "Successful double cohort opening history records once AFTER the cycle is saved");
ctx.window.open=oldOpen;

// Silent denial, corrupt ledger, generation change, and failed reset preserve evidence.
ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
ctx.igcPendingDoubleSaveSeen(new Set());
const key="A::igc_pending_double_check_seen_v1",openBefore=opened.length;
silentSeenWrite=true;
assert.equal(ctx.igcPendingDoubleCheckAll(),false);assert.equal(opened.length,openBefore);assert.equal(store.get(key),"[]");
silentSeenWrite=false;ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
store.set(key,"{broken");assert.equal(ctx.igcPendingDoubleCheckAll(),false);assert.equal(ctx.igcPendingDoubleResetCycle(),false);assert.equal(store.get(key),"{broken");
store.set(key,JSON.stringify(["request01"]));silentSeenWrite=true;
assert.equal(ctx.igcPendingDoubleResetCycle(),false);assert.equal(store.get(key),JSON.stringify(["request01"]));
silentSeenWrite=false;
const priorQuality=ctx.igcConfirmBatchQuality;
ctx.igcConfirmBatchQuality=()=>{ctx.IGC_INSTAGRAM_PROFILES.generation=2;return true};
assert.equal(ctx.igcPendingDoubleCheckAll(),false);assert.equal(opened.length,openBefore);assert.equal(ctx.activeFocusBatch,null);
ctx.igcConfirmBatchQuality=priorQuality;
// Double Check uses the same canonical target authority as ordinary Focus.
ctx.igcPendingDoubleSaveSeen(new Set());
const baseline=opened.length;
ctx.protectedSet.add("request01");
ctx.IGC_INSTAGRAM_PROFILES.accounts[0].username="request02";
excludedPending.add("request03");
assert.deepEqual(Array.from(ctx.igcPendingDoubleRows(false).slice(0,2),r=>r.username),["request04","request05"]);
ctx.protectedSet.clear();ctx.IGC_INSTAGRAM_PROFILES.accounts[0].username="owner_a";excludedPending.clear();
const clean=()=>{ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;ctx.localStorage.removeItem("active");ctx.igcPendingDoubleSaveSeen(new Set());ctx.protectedSet.clear();excludedPending.clear();ctx.igcConfirmBatchQuality=priorQuality;ctx.showSafeFocusPopup=()=>true};
for(const scenario of ["protect_at_confirm","remove_at_modal","corrupt_cohort","rewind_cycle","erase_review_at_modal","replace_review_at_confirm","erase_durable_review_at_modal","corrupt_durable_review_at_modal"]){
  clean();
  if(scenario==="protect_at_confirm")ctx.igcConfirmBatchQuality=()=>{ctx.protectedSet.add("request01");return true};
  else if(scenario==="replace_review_at_confirm")ctx.igcConfirmBatchQuality=()=>{ctx.pendingReviewedMeta={...metadata.A,request01:{...metadata.A.request01,reviewedAt:101}};return true};
  else ctx.showSafeFocusPopup=()=>{
    if(scenario==="remove_at_modal")excludedPending.add("request01");
    if(scenario==="corrupt_cohort")ctx.localStorage.setItem("active","{}");
    if(scenario==="rewind_cycle")ctx.localStorage.setItem("igc_pending_double_check_seen_v1","[]");
    if(scenario==="erase_review_at_modal"){ctx.pendingReviewedMeta={...metadata.A};delete ctx.pendingReviewedMeta.request01;}
    if(scenario==="erase_durable_review_at_modal"){const durable={...metadata.A};delete durable.request01;ctx.localStorage.setItem("pending-reviewed",JSON.stringify(durable));}
    if(scenario==="corrupt_durable_review_at_modal")ctx.localStorage.setItem("pending-reviewed","{broken");
    return true;
  };
  const before=historyWrites;
  assert.equal(ctx.igcPendingDoubleCheckOne("request01"),false,scenario);
  assert.equal(opened.length,baseline,scenario);
  assert.equal(historyWrites,before,scenario);
  assert.equal(JSON.stringify(metadata.A),originalReviewed,scenario);
  ctx.pendingReviewedMeta=metadata.A;
  ctx.localStorage.setItem("pending-reviewed",JSON.stringify(metadata.A));
}
clean();
ctx.localStorage.setItem("pending-reviewed","{}");
assert.equal(ctx.igcPendingDoubleCheckOne("request01"),false,"In-memory review alone must not admit a profile");
assert.equal(ctx.activeFocusBatch,null);
ctx.localStorage.setItem("pending-reviewed",JSON.stringify(metadata.A));
assert.equal(ctx.igcPendingDoubleCheckOne("request01"),true);
assert.equal(opened.length,baseline+1);
console.log("PASS: Pending Double Check 45=30+15, one/selected, no-auto-resolve, crash persistence, non-destructive cancel/confirm, scoped A-B-A, explicit cycle reset and exact navigation admission");

// Run the production cohort writer, codecs, reopen, individual Open and
// confirmation together. Simulate a fresh object graph after a page reload.
vm.runInContext(extract("function setActiveFocusBatch(","function clearActiveFocusBatch(")+
 extract("function igcReopenSavedFocusBatch(","function igcSavedFocusTargetsEligible(")+
 extract("function igcOpenReviewedFocusMember(","function igcSetFocusRecoveryUI(")+
 extract("function igcEnsurePendingOpenedBeforeTabs(","function openConfirmedFocusRows("),ctx);
ctx.igcFocusStorageReady=()=>true;
ctx.saveActiveFocusBatch=()=>ctx.localStorage.setItem("active",JSON.stringify(ctx.igcEncodeActiveFocusBatch(ctx.activeFocusBatch)));
ctx.showSafeFocusPopup=()=>true;
const originalMeta=structuredClone(metadata.A);
ctx.igcObserveProfileHistory(ctx.localStorage.getItem("history"),ctx.igcLocalLedgerScope());
for(const route of ["reopen","individual","confirm"]){
 for(const change of ["deleted","superseded","cycle-at-modal","valid"]){
  if(change==="cycle-at-modal"&&route!=="reopen")continue;
  clean();ctx.pendingReviewedMeta=metadata.A=structuredClone(originalMeta);
  ctx.localStorage.setItem("pending-reviewed",JSON.stringify(metadata.A));
  ctx.localStorage.setItem("pending-opened",JSON.stringify([...ctx.pendingOpenedSet]));
  assert.equal(ctx.igcPendingDoubleCheckOne("request01"),true);
  const raw=ctx.localStorage.getItem("active");
  const batch=ctx.igcDecodeActiveFocusBatch(JSON.parse(raw));
  ctx.activeExtraReviewBatch=ctx.activeFocusBatch=batch;
  if(change==="deleted")delete metadata.A.request01;
  if(change==="superseded")metadata.A.request01.reviewedAt-=1;
  if(change==="cycle-at-modal")ctx.showSafeFocusPopup=()=>{ctx.localStorage.setItem("igc_pending_double_check_seen_v1","[]");return true};
  const before=JSON.stringify(metadata.A),count=opened.length;
  ctx.localStorage.setItem("pending-reviewed",before);
  const result=route==="reopen"?ctx.igcReopenSavedFocusBatch(batch):
   route==="individual"?ctx.igcOpenReviewedFocusMember(batch,ctx.igcLocalLedgerScope(),structuredClone(batch),0):
   ctx.igcCommitFocusDecision(batch,"reviewed",true);
  assert.equal(result,change==="valid",route+" "+change);
  assert.equal(opened.length,count+Number(change==="valid"&&route!=="confirm"));
  if(change!=="valid"){
   assert.equal(ctx.localStorage.getItem("active"),raw);
   assert.equal(ctx.localStorage.getItem("pending-reviewed"),before);
  }
 }
}
console.log("PASS: Pending reload, first-review replacement, deleted review, cycle rewind, individual/bulk admission and confirmation");
