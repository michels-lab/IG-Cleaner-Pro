"use strict";
// v120.77 regression: native BATCH PREVIEW accepted but no tabs or Reviewed dialog.
// The core must not stop invisibly on quota failures or on window.open exceptions.
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function section(start,end){
  const a=html.indexOf(start),b=html.indexOf(end,a+start.length);
  assert(a!==-1&&b>a,"Missing source section: "+start);
  return html.slice(a,b);
}
const src=[
  section("function setActiveFocusBatch(","function clearActiveFocusBatch()"),
  section("function showSafeFocusPopup(","function reopenSafeFocusBatch()"),
  section("function igcLocalLedgerScope(){","// Stage protection"),
  section("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch("),
  section("function igcEnsurePendingOpenedBeforeTabs(","\n</script>")
].join("\n");
new vm.Script(src);
function scenario({quota=false,historyQuota=false,openThrows=false,pendingOpenedQuota=false}={}){
  const trace=[],messages=[],nodes=new Map();
  let storageUnavailable=quota,openedLedgerUnavailable=pendingOpenedQuota,storedCohort=null;
  let pendingBytes='["prior.pending"]';
  const node=id=>{
    if(!nodes.has(id))nodes.set(id,{
      id,textContent:"",innerHTML:"",value:"",disabled:false,style:{display:"none"},
      classList:{add(x){trace.push("class:"+id+":"+x)},remove(){}}
    });
    return nodes.get(id);
  };
  const rows=[
    {username:"example.one",href:"https://www.instagram.com/example.one/",followsBack:false,relationGood:false},
    {username:"example.two",href:"https://www.instagram.com/example.two/",followsBack:false,relationGood:false}
  ];
  const ctx={
    console:{error(e){trace.push("error:"+String(e?.message||e))}},
    Date,Number,Math,JSON,Set,Array,String,
    document:{getElementById:node},
    activeFocusBatch:null,activeExtraReviewBatch:null,igcFailedFocusBatch:null,currentMode:'following',
    safeBatchRow:x=>({...x}),recordRowsHistory(){trace.push('history');if(storageUnavailable||historyQuota)throw Error("QuotaExceededError")},
    saveActiveFocusBatch(){if(storageUnavailable)throw Error("QuotaExceededError");storedCohort=JSON.parse(JSON.stringify(ctx.activeFocusBatch))},
    renderActiveBatchDock(){},
    activeBatchRowResolved:()=>false,
    igcWhyOpened:()=>"",igcProfileHistoryText:()=>"",igcReviewChangeInfo:()=>({text:"",changed:false}),
    igcStableRelationInfo:()=>({stable:false}),focusContextHtml:()=>"",
    igcBatchQuality:rs=>({total:rs.length,confirmed:rs.length,changes:0,historical:0,unverifiable:0,stable:0}),
    esc:String,clearActiveFocusBatch(){ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null},
    closeSafeFocusPopup(){node("safeFocusPopup").style.display="none"},
    allMainFocusOpenableRows:()=>rows.filter(r=>!ctx.activeFocusBatch?.rows?.some(x=>x.username===r.username)),focusBatchFill:r=>r,
    igcConfirmBatchQuality(){trace.push("quality");return true},
    msg(txt){messages.push(String(txt))},
    logAction(){},forceLiveRefresh(){},
    pendingRequestsRaw:rows,
    pendingOpenedSet:new Set(['prior.pending']),LS_PENDING_OPENED:"pending-opened",
    localStorage:{getItem:k=>k==="pending-opened"?pendingBytes:null,setItem(k,v){if(openedLedgerUnavailable)throw Error("QuotaExceededError");pendingBytes=v},removeItem(){pendingBytes=null}},
    window:{IGC_INSTAGRAM_PROFILES:{active:'first'},open(){trace.push("window.open");if(openThrows)throw Error("BrowserDenied")}},
    lastPendingBatch:[],lastMutualBatch:[]
  };
  vm.createContext(ctx);
  vm.runInContext(src,ctx,{timeout:2000});
  return {ctx,rows,trace,messages,node,
    savedCohort:()=>storedCohort,
    setStorageUnavailable:value=>{storageUnavailable=Boolean(value)},
    setPendingOpenedUnavailable:value=>{openedLedgerUnavailable=Boolean(value)}};
}
// Quota failure must be explicit, not silently stop after owner accepts the dialog.
{
  const x=scenario({quota:true});
  assert.doesNotThrow(()=>x.ctx.openConfirmedFocusRows(x.rows,"foco 30","main",30));
  assert.equal(x.trace.filter(t=>t==="window.open").length,0,
    "Do not visit accounts when the active unconfirmed batch cannot be persisted");
  assert.equal(x.node("safeFocusPopup").style.display,"flex",
    "Show the review/recovery panel even if localStorage is full");
  assert.equal(x.ctx.activeFocusBatch,null,"No phantom in-memory cohort after persistence failure");
  assert.equal(x.ctx.activeExtraReviewBatch,null,"The unpersisted batch must be fully rolled back");
  assert.equal(x.ctx.allMainFocusOpenableRows().length,2,
    "Remaining count must not decrease on an unpersisted focus batch and regenerate on reload");
  assert.equal(x.node("safeFocusConfirmBtn").disabled,true,
    "A batch which cannot be persisted must never be marked Reviewed");
  assert.equal(x.node("safeFocusReopenBtn").disabled,true,
    "Reopen is disabled before durable storage exists");
  assert.equal(x.node("safeFocusNotReviewedBtn").disabled,true,
    "Could not review must not mutate an unrelated existing cohort");
  assert.equal(x.node("safeFocusRetryStorageBtn").style.display,'block',
    "Visible retry action must replace misleading review actions");
  assert(x.messages.some(m=>/almacenamiento|storage/i.test(m)),
    "Explain the failure visibly instead of appearing unresponsive");
}
// A failed 30-person save must not consume candidates, and repairing storage
// must allow an explicit new attempt without a refresh or a phantom reservation.
{
  const x=scenario({quota:true});
  const batch=Array.from({length:30},(_,i)=>({
    username:"retry."+i,href:"https://www.instagram.com/retry."+i+"/",
    followsBack:false,relationGood:false
  }));
  assert.doesNotThrow(()=>x.ctx.openConfirmedFocusRows(batch,"foco 30","main",30));
  assert.equal(x.ctx.activeFocusBatch,null);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0);
  assert.equal(x.node("safeFocusConfirmBtn").disabled,true,
    "Blocked storage must disable Reviewed for the failed batch");
  // An account or module switch cannot open stale rows from the prior account.
  x.ctx.window.IGC_INSTAGRAM_PROFILES.active='second';
  assert.equal(x.ctx.igcRetryFailedFocus(),false);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0);
  x.ctx.window.IGC_INSTAGRAM_PROFILES.active='first';
  x.ctx.currentMode='followers';
  assert.equal(x.ctx.igcRetryFailedFocus(),false);
  x.ctx.currentMode='following';
  // A retry while storage is still full must remain blocked, not open tabs.
  assert.equal(x.ctx.igcRetryFailedFocus(),false);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0);
  x.setStorageUnavailable(false);
  assert.equal(x.ctx.igcRetryFailedFocus(),true,
    "Explicit retry after restoring storage should open the saved cohort");
  assert.equal(x.ctx.activeFocusBatch.rows.length,30);
  assert.equal(x.trace.filter(t=>t==="window.open").length,30,
    "Retry should open each requested profile exactly once");
  assert.equal(x.node("safeFocusPopup").style.display,"flex");
  assert.equal(x.node("safeFocusConfirmBtn").disabled,false,
    "Only the successfully persisted retry can be confirmed Reviewed");
  assert.equal(x.node("safeFocusRetryStorageBtn").style.display,'none',
    "Successful retry returns to the normal review interface");
  assert.equal(x.ctx.igcFailedFocusBatch,null,
    "A confirmed durable open clears the transient failed cohort");
}
// A real canonical generation change invalidates even A -> B -> A, and
// an authenticated owner change cannot reuse the previous failed cohort.
{
  const x=scenario({quota:true});
  Object.assign(x.ctx.window.IGC_INSTAGRAM_PROFILES,{owner:'owner-a',generation:7});
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"Focus 30","main",30),false);
  x.setStorageUnavailable(false);
  const identity=x.ctx.window.IGC_INSTAGRAM_PROFILES;
  identity.active='second';identity.generation++;
  identity.active='first';identity.generation++;
  assert.equal(x.ctx.igcRetryFailedFocus(),false);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0);
  identity.owner='owner-b';identity.generation=7;
  assert.equal(x.ctx.igcRetryFailedFocus(),false);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0);
  assert.equal(x.ctx.igcDownloadFocusStorageDiagnostic(),false);
}
// When large per-profile history no longer fits but active batch does, the
// owner must still see the live batch and a visible warning rather than nothing.
{
  const x=scenario({historyQuota:true});
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"foco 30","main",30),true);
  assert.equal(x.node("safeFocusPopup").style.display,"flex");
  assert.equal(x.trace.filter(t=>t==="window.open").length,2);
  assert.equal(x.ctx.activeFocusBatch.rows.length,2);
  assert(x.messages.some(m=>/historial/i.test(m)),
    "History quota failures must be disclosed without suppressing Reviewed");
}
// Browser rejects every tab: Reviewed/recovery modal still visible, no automatic review.
{
  const x=scenario({openThrows:true});
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"foco 30","main",30),true);
  assert.equal(x.node("safeFocusPopup").style.display,"flex");
  assert(x.trace.indexOf("class:safeFocusPopup:show")<x.trace.indexOf("window.open"),
    "Render owner confirmation and direct per-profile links BEFORE attempting popups");
  assert.equal(x.node("safeFocusConfirmBtn").disabled,false);
  assert.equal(x.ctx.activeFocusBatch.rows.length,2);
  assert(x.messages.some(m=>/bloque|navegador|browser|pestañas|popups/i.test(m)));
}
// Normal operation still opens profiles and leaves confirmation pending.
{
  const x=scenario();
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"foco 30","main",30),true);
  assert.equal(x.trace.filter(t=>t==="window.open").length,2);
  assert.equal(x.node("safeFocusPopup").style.display,"flex");
  assert.equal(x.node("safeFocusConfirmBtn").disabled,false);
  const prior=x.ctx.activeFocusBatch,bytes=JSON.stringify(x.savedCohort()),opens=x.trace.filter(t=>t==="window.open").length;
  assert.equal(x.ctx.openConfirmedFocusRows([{username:"different",href:"https://www.instagram.com/different/"}],"another focus","main",1),false);
  assert.equal(x.ctx.setActiveFocusBatch("main",x.rows,"replacement"),false);
  assert.equal(x.ctx.activeFocusBatch,prior);
  assert.equal(JSON.stringify(x.savedCohort()),bytes);
  assert.equal(x.trace.filter(t=>t==="window.open").length,opens);
}

// Regression #371/#360: the PRIMARY unconfirmed cohort may save successfully
// even though Pending's separately stored 'opened' ledger rejects the write.
// No Chrome tabs or opening-history records should run in that state.
{
  const x=scenario({pendingOpenedQuota:true});
  const original=x.ctx.pendingOpenedSet;
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"pending foco 30","pending",30),false);
  assert.equal(x.trace.filter(t=>t==="window.open").length,0,
    "Pending opened-ledger quota failure must stop BEFORE requesting tabs");
  assert.equal(x.trace.filter(t=>t==="history").length,0,
    "Rejected Pending opened-ledger must not leave phantom 'open' history");
  assert.equal(x.ctx.pendingOpenedSet,original,
    "Rollback must retain the existing Set reference used by the rest of the UI");
  assert.deepEqual([...x.ctx.pendingOpenedSet],["prior.pending"],
    "Failed Pending cohort cannot decrement counts by mutating opened RAM");
  assert.equal(x.savedCohort().kind,"pending",
    "The FIRST saved cohort remains durable and recoverable rather than erased");
  assert.equal(x.ctx.activeFocusBatch.kind,"pending");
  assert.equal(x.node("safeFocusPopup").style.display,"flex",
    "Pending storage failure must leave direct per-profile recovery links visible");
  assert(x.messages.some(t=>/Pending pausado/i.test(t)),
    "Owner must see that no tabs or review confirmations were processed");
  // A later explicit new attempt after the prior cohort was safely canceled
  // must work with exactly the original candidates, no phantom handled rows.
  x.ctx.clearActiveFocusBatch();
  x.setPendingOpenedUnavailable(false);
  assert.equal(x.ctx.openConfirmedFocusRows(x.rows,"pending retry","pending",30),true);
  assert.equal(x.trace.filter(t=>t==="window.open").length,2);
  assert.equal(x.trace.filter(t=>t==="history").length,1);
  assert.deepEqual([...x.ctx.pendingOpenedSet],
    ["prior.pending","example.one","example.two"]);
}

console.log("PASS: Focus confirms recoverably under quota failure, browser popup exceptions, and normal batches");

// Actual Pending opening ledger: silent refusal, stale persisted state,
// and retry with durable bytes. A failed attempt cannot consume profiles.
for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const source=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
 const take=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i+a.length);assert(i>=0&&j>i);return source.slice(i,j)};
 const registry={owner:"u_fixture_1",active:"ig_fixture_a",generation:1},original=new Set(["prior.pending"]);
 let bytes='["prior.pending"]',deny=true,writes=0;
 const ctx={window:{IGC_INSTAGRAM_PROFILES:registry},console,LS_PENDING_OPENED:"opened",pendingOpenedSet:original,msg:()=>{},
  localStorage:{getItem:()=>bytes,setItem:(_,value)=>{writes++;if(!deny)bytes=value},removeItem:()=>{bytes=null}}};
 vm.createContext(ctx);
 vm.runInContext(take("function igcLocalLedgerScope(){","// Stage protection"),ctx);
 const a=source.indexOf("function igcEnsurePendingOpenedBeforeTabs(");
 const b=source.indexOf("\nfunction ",a+1);
 vm.runInContext(source.slice(a,b),ctx);
 const batch={kind:"pending",rows:[{username:"fixture.new"}]};
 assert.equal(ctx.igcEnsurePendingOpenedBeforeTabs(batch),false);
 assert.equal(ctx.pendingOpenedSet,original);assert.equal(bytes,'["prior.pending"]');
 deny=false;bytes='["prior.pending","other.window"]';const before=writes;
 assert.equal(ctx.igcEnsurePendingOpenedBeforeTabs(batch),false);assert.equal(writes,before);
 assert.equal(ctx.pendingOpenedSet,original);assert.equal(bytes,'["prior.pending","other.window"]');
 bytes='["prior.pending"]';
 assert.equal(ctx.igcEnsurePendingOpenedBeforeTabs(batch),true);
 assert.deepEqual([...ctx.pendingOpenedSet],["prior.pending","fixture.new"]);
 assert.equal(bytes,'["prior.pending","fixture.new"]');
}
console.log("PASS: Pending opening ledger in both surfaces rejects silent refusal and stale persisted bytes");
