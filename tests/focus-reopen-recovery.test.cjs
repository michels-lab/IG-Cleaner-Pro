"use strict";
// GRANADA: both real Focus reopen buttons must preserve the original cohort,
// render Reviewed BEFORE tab requests and never stop at a rejected first tab.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const section=(from,to)=>{
 const a=html.indexOf(from),b=html.indexOf(to,a+from.length);
 assert(a>=0&&b>a,"Production Focus recovery source missing: "+from);
 return html.slice(a,b);
};
assert(!html.includes("function openFocusRows("),
 "Do not retain the dead timer-based popup path that falsely claimed profiles were opened");
const runtime=section("function igcReopenSavedFocusBatch(","function markActiveFocusNotReviewed(")
 +"\n"+section("function reopenSafeFocusBatch()","// \"Couldn't review yet\"");
new vm.Script(runtime);
const rows=[
 {username:"confirmed",href:"https://www.instagram.com/confirmed/"},
 {username:"first",href:"https://www.instagram.com/first/"},
 {username:"second",href:"https://www.instagram.com/second/"},
 {username:"third",href:"https://www.instagram.com/third/"}
];
const batch={kind:"main",label:"Focus recovery",rows,openedAt:100,status:"opened_unconfirmed"};
let failedModal=false,falseModal=false,failedHistory=false,failedLog=false,allResolved=false,denyTab=false;
const trace=[],messages=[],receipts=[];
const ctx={
 console:{error:(...x)=>trace.push("error")},
 Date,Array,Set,String,Number,
 activeFocusBatch:batch,activeExtraReviewBatch:batch,
 activeBatchRowResolved:r=>allResolved||r.username==="confirmed",
 showSafeFocusPopup(kind,target,label){
  trace.push("modal");
  assert.equal(kind,"main");
  assert.equal(label,"Focus recovery");
  assert.deepEqual(Array.from(target,r=>r.username),["first","second","third"]);
  if(failedModal)throw Error("DialogUnavailable");
  if(falseModal)return false;
  return true;
 },
 window:{open(url){
  const user=String(url).split("/")[3];
  trace.push("tab:"+user);
  if(denyTab&&user==="first")throw Error("PopupDenied");
  return null; // Chrome noopener may return null after SUCCESS.
 }},
 recordRowsHistory(target,event,details){
  trace.push("history");receipts.push(Array.from(target,r=>r.username));
  assert.equal(event,"reopen");
  assert.equal(details.kind,"main");
  assert.deepEqual(Array.from(target,r=>r.username),denyTab?["second","third"]:["first","second","third"]);
  if(failedHistory)throw Error("QuotaExceededError");
 },
 logAction(type,message,details){
  trace.push("audit");
  assert.equal(type,"reopen");
  receipts.push(details.count);assert.equal(details.count,denyTab?2:3);
  if(failedLog)throw Error("QuotaExceededError");
 },
 forceLiveRefresh:()=>trace.push("refresh"),
 msg:(value,level)=>messages.push({value:String(value),level})
};
vm.createContext(ctx);vm.runInContext(runtime,ctx);
const clean=()=>{trace.length=0;messages.length=0};
const noRequests=()=>assert.equal(trace.filter(x=>x.startsWith("tab:")).length,0);
const preserved=()=>assert.equal(ctx.activeFocusBatch,batch,"Original owner cohort remains recoverable");

failedModal=true;
assert.equal(ctx.reopenActiveFocusBatch(),false);
noRequests();assert(!trace.includes("history"));preserved();
assert(messages.some(x=>/mostrar Reviewed/i.test(x.value)));
failedModal=false;clean();

falseModal=true;
assert.equal(ctx.reopenSafeFocusBatch(),false);
noRequests();assert(!trace.includes("history"));preserved();
falseModal=false;clean();

allResolved=true;
assert.equal(ctx.reopenActiveFocusBatch(),false);
assert.equal(trace.length,0,"Resolved/Reviewed profiles cannot be reopened");
allResolved=false;clean();

denyTab=true;
assert.equal(ctx.reopenActiveFocusBatch(),true);
assert.deepEqual(trace.filter(x=>x.startsWith("tab:")),
 ["tab:first","tab:second","tab:third"],
 "A rejected first popup must NOT prevent later profile requests");
assert.equal(trace[0],"modal","Reviewed dialog must be shown BEFORE all Chrome tab requests");
assert(trace.indexOf("history")>trace.indexOf("tab:third"),
 "Reopen history is recorded only AFTER all attempts, not before");
assert.deepEqual(receipts,[["second","third"],2],"Only non-throwing requests belong in history and audit");
assert(!trace.includes("tab:confirmed"),"Never re-open an already resolved profile");
assert(messages.some(x=>/rechazó 1/i.test(x.value)),
 "One failed popup must be reported with manual direct-link guidance");
assert(trace.includes("audit")&&trace.includes("refresh"));preserved();
denyTab=false;clean();

failedHistory=true;failedLog=true;
assert.equal(ctx.reopenSafeFocusBatch(),true,
 "Secondary history/audit quota errors must not erase an otherwise recoverable cohort");
assert(trace[0]==="modal"&&trace.includes("tab:third"));
assert(messages.some(x=>/historial de reapertura/i.test(x.value)));
assert(messages.some(x=>/auditoría de reapertura/i.test(x.value)));
preserved();failedHistory=false;failedLog=false;clean();

assert.equal(ctx.reopenSafeFocusBatch(),true,
 "Safe Focus Reopen shares the same recoverable, review-first implementation");
assert.deepEqual(trace.filter(x=>x.startsWith("tab:")),["tab:first","tab:second","tab:third"]);
assert.equal(trace[0],"modal");assert(trace.indexOf("history")>trace.indexOf("tab:third"));
assert.equal(ctx.activeFocusBatch,batch);
ctx.activeExtraReviewBatch={...batch};clean();
assert.equal(ctx.reopenSafeFocusBatch(),false,"Stale overlay cannot reopen a different cohort");
noRequests();
ctx.activeExtraReviewBatch=null;clean();
assert.equal(ctx.reopenSafeFocusBatch(),false);
noRequests();
console.log("PASS: real Active/Safe Focus reopen, review-first, no resolved reopens, per-popup exception isolation, durable batch and quota warnings");


 // Source parity: stale durable identities are not navigation authority.
 for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
  const source=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
  const a=source.indexOf("function igcReopenSavedFocusBatch("),b=source.indexOf("function reopenActiveFocusBatch(",a);
  assert(a>=0&&b>a);
  const row=u=>({username:u,href:"https://www.instagram.com/"+u.toLowerCase()+"/"});
  function run(kind,rows,{pending=rows,protectedNames=[],aba=false,mutation='',duringLedger=false}={}){
   const trace=[],cohort={kind,label:"fixture",rows},registry={owner:"fixture-owner",active:"A",generation:1,accounts:[{account_key:"A",username:"owner.profile"}]};
   const mutate=()=>{if(mutation==='target'){rows[0].username='replacement';rows[0].href='https://www.instagram.com/replacement/';}else if(mutation==='mode')cohort.reviewMode='double';else if(mutation==='epoch')cohort.reviewCycleEpoch=99;};
   const ctx={console,activeFocusBatch:cohort,activeExtraReviewBatch:cohort,activeBatchRowResolved:()=>false,
    closeSafeFocusPopup:()=>trace.push('closed'),
    pendingRequestsRaw:pending,protectedSet:new Set(protectedNames),
    window:{IGC_INSTAGRAM_PROFILES:registry,open:u=>{trace.push("tab:"+u);if(mutation==="during-open")registry.generation+=2}},
    igcEnsurePendingOpenedBeforeTabs:()=>{trace.push("ledger");if(duringLedger)mutate();return true},
    showSafeFocusPopup:()=>{trace.push("modal");if(aba)registry.generation+=2;if(!duringLedger)mutate();return true},
    recordRowsHistory:()=>trace.push("history"),logAction:()=>trace.push("audit"),forceLiveRefresh:()=>{},msg:()=>{}};
   vm.createContext(ctx);vm.runInContext(source.slice(a,b),ctx);
   const prior=JSON.stringify(cohort),result=ctx.igcReopenSavedFocusBatch(cohort);
   if(!mutation)assert.equal(JSON.stringify(cohort),prior);assert.equal(ctx.activeFocusBatch,cohort);
   return {result,trace};
  }
  for(const [kind,targets,opts] of [
   ["main",[row("owner.profile")],{}],
   ["main",[row("ok"),row("OK")],{}],
   ["main",[{...row("ok"),href:"https://www.instagram.com/wrong/"}],{}],
   ["pending",[row("gone")],{pending:[]}],
   ["pending",[row("ok")],{protectedNames:["OK"]}],
   ["main",[row("ok")],{protectedNames:["OK"]}],
   ["unexpected",[row("ok")],{}]
  ]){
   const x=run(kind,targets,opts);assert.equal(x.result,false);assert.deepEqual(x.trace,[]);
  }
  const changed=run("main",[row("ok")],{aba:true});assert.equal(changed.result,false);assert.deepEqual(changed.trace,["modal","closed"]);
  for(const mutation of ["target","mode","epoch"]){
   const x=run("main",[row("ok")],{mutation});assert.equal(x.result,false);assert.deepEqual(x.trace,["modal","closed"]);
  }
  const ledgerChanged=run("pending",[row("ok")],{mutation:"target",duringLedger:true});assert.equal(ledgerChanged.result,false);assert.deepEqual(ledgerChanged.trace,["ledger"]);
  const switched=run("main",[row("ok"),row("other")],{mutation:"during-open"});assert.equal(switched.result,false);assert.deepEqual(switched.trace,["modal","tab:https://www.instagram.com/ok/"]);
  const valid=run("pending",[row("ok")]);assert.equal(valid.result,true);assert.deepEqual(valid.trace,["ledger","modal","tab:https://www.instagram.com/ok/","history","audit"]);
  console.log("PASS "+file+": saved Focus target authority, stale Pending and ABA");
 }

 // The HTML session overlay previously matched only username, trusting its
 // detached href and ignoring changed Pending/protected/self authority.
 {
  const source=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
  assert(!source.includes("function openFocusRows("),"Remove the unused unscoped timer opener");
  const part=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i+a.length);assert(i>=0&&j>i);return source.slice(i,j);};
  const runtime=part("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch(")
    +part("function fsReopenTargets(","window.igcFocusPrev=")
    +part("function fsCurrentCohort(","function saveSingleReview(");
  function run(scenario,bulk=false){
    const row=u=>({username:u,href:"https://www.instagram.com/"+u.toLowerCase()+"/"});
    const user=scenario==="self"?"owner.profile":"target";
    const rows=[row(user),row("second")],batch={kind:scenario==="pending-gone"||scenario==="ledger-change"?"pending":"main",label:"fixture",openedAt:42,rows:rows.map(r=>({...r}))};
    const FS={active:true,scope:"owner/A/1",kind:batch.kind,label:batch.label,cohort:batch,cohortOpenedAt:42,rows:rows.map(r=>({...r})),results:{}};
    const trace=[];let scope=FS.scope;
    if(scenario==="href")FS.rows[0].href="https://www.instagram.com/wrong/";
    if(scenario==="stale-href")batch.rows[0].href="https://www.instagram.com/wrong/";
    if(scenario==="duplicate"){FS.rows.push({...FS.rows[0]});}
    if(scenario==="resolved")FS.results[user]={action:"reviewed"};
    if(scenario==="canonical-reviewed")batch.rows[0].relation="confirmed";
    if(scenario==="canonical-duplicate")batch.rows.push({...batch.rows[0],username:"TARGET"});
    if(scenario==="cycle-change"){batch.reviewMode="double";batch.reviewCycleEpoch=7;}
    const ctx={FS,activeFocusBatch:batch,fsCurrent:()=>FS.rows[0],igcLocalLedgerScope:()=>scope,igcFocusStorageReady:()=>true,
      activeBatchRowResolved:r=>scenario==="canonical-reviewed"&&r.relation==="confirmed",protectedSet:new Set(scenario==="protected"?["TARGET"]:[]),pendingRequestsRaw:scenario==="pending-gone"?[]:rows,
      igcEnsurePendingOpenedBeforeTabs:()=>{trace.push("ledger");scope="owner/A/3";return true;},
      igcEnsureRecheckCycleRows:()=>{trace.push("cycle");batch.reviewCycleEpoch=8;return true;},
      window:{IGC_INSTAGRAM_PROFILES:{owner:"owner",active:"A",generation:1,accounts:[{account_key:"A",username:"owner.profile"}]},
        open(url){trace.push("tab:"+url);if(scenario==="during-open")scope="owner/B/2";if(scenario==="popup"&&url.includes("/target/"))throw Error("PopupDenied");}},
      recordRowsHistory:(r)=>trace.push("history:"+r.length),logAction:()=>trace.push("audit"),msg:()=>{}};
    vm.createContext(ctx);vm.runInContext(runtime,ctx);
    const result=bulk?ctx.window.igcFocusReopenRemaining():ctx.window.igcFocusOpenCurrent();
    return {result,trace};
  }
  for(const scenario of ["href","stale-href","self","protected","pending-gone","resolved","canonical-reviewed","canonical-duplicate"]){
    const x=run(scenario);assert.equal(x.result,false,scenario);assert.deepEqual(x.trace,[],scenario);
  }
  const interrupted=run("during-open",true);assert.equal(interrupted.result,false);assert.deepEqual(interrupted.trace,["tab:https://www.instagram.com/target/"]);
  const duplicate=run("duplicate",true);assert.equal(duplicate.result,false);assert.deepEqual(duplicate.trace,[]);
  const changed=run("ledger-change");assert.equal(changed.result,false);assert.deepEqual(changed.trace,["ledger"]);
  const cycle=run("cycle-change");assert.equal(cycle.result,false);assert.deepEqual(cycle.trace,["cycle"]);
  const valid=run("valid");assert.equal(valid.result,true);assert.deepEqual(valid.trace,["tab:https://www.instagram.com/target/","history:1","audit"]);
  const popup=run("popup",true);assert.equal(popup.result,true);assert.deepEqual(popup.trace,["tab:https://www.instagram.com/target/","tab:https://www.instagram.com/second/","history:1","audit"]);
  console.log("PASS HTML session overlay uses canonical target and Pending authority");
 }

 // New Focus creation and storage retry must obey the same target authority.
 for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
  const source=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
  const part=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i+a.length);assert(i>=0&&j>i);return source.slice(i,j);};
  const runtime=part("function igcSavedFocusTargetsEligible(","function reopenActiveFocusBatch(")+part("function openConfirmedFocusRows(","\n</script>");
  function run(scenario){
    const row=u=>({username:u,href:"https://www.instagram.com/"+u.toLowerCase()+"/"});
    const rows=[row(scenario==="self"?"owner.profile":"target"),row("second")], trace=[];
    const kind=["pending-gone","ledger-scope","pending-ok"].includes(scenario)?"pending":"main";
    const registry={owner:"fixture",active:"A",generation:1,accounts:[{account_key:"A",username:"owner.profile"}]};
    if(scenario==="wrong-url")rows[0].href="https://www.instagram.com/wrong/";
    if(scenario==="duplicate")rows.push(row("TARGET"));
    const ctx={console,activeFocusBatch:null,activeExtraReviewBatch:null,igcFailedFocusBatch:null,currentMode:"following",
      window:{IGC_INSTAGRAM_PROFILES:registry,open(url){trace.push("tab:"+url);if(scenario==="during-open")registry.generation+=2;if(scenario==="popup"&&url.includes("/target/"))throw Error("PopupDenied");}},
      igcLocalLedgerScope:()=>JSON.stringify([registry.owner,registry.active,registry.generation]),
      protectedSet:new Set(scenario==="protected"?["TARGET"]:[]),pendingRequestsRaw:scenario==="pending-gone"?[]:rows,
      activeBatchRowResolved:r=>scenario==="reviewed"&&r.username==="target",
      allMainFocusOpenableRows:()=>rows,pendingAnyFocusCandidates:()=>rows,focusBatchFill:r=>r,
      igcConfirmBatchQuality:()=>{if(scenario==="confirm-scope")registry.generation+=2;if(scenario==="confirm-target")rows[0].href="https://www.instagram.com/wrong/";return true},
      setActiveFocusBatch:(kind,rs,label)=>{trace.push("save");const b={kind,label,openedAt:42,rows:rs.map(r=>({...r}))};ctx.activeFocusBatch=b;ctx.activeExtraReviewBatch=b;if(scenario==="save-scope")registry.generation+=2;if(scenario==="save-target")b.rows[0].href="https://www.instagram.com/wrong/";return true;},
      igcSetFocusRecoveryUI:()=>{},igcEnsurePendingOpenedBeforeTabs:()=>{if(kind==="pending")trace.push("ledger");if(scenario==="ledger-scope")registry.generation+=2;return true},
      showSafeFocusPopup:()=>{trace.push("modal");if(scenario==="modal-scope")registry.generation+=2;if(scenario==="modal-target")ctx.activeFocusBatch.rows[0].href="https://www.instagram.com/wrong/";if(scenario==="modal-throw")throw Error("UI");return true},
      closeSafeFocusPopup:()=>trace.push("closed"),recordRowsHistory:()=>trace.push("history"),logAction:()=>trace.push("audit"),forceLiveRefresh:()=>{},msg:()=>{},
      document:{getElementById:()=>null},esc:String};
    vm.createContext(ctx);vm.runInContext(runtime,ctx);
    const result=ctx.openConfirmedFocusRows(rows,"fixture",kind,rows.length,{exact:true});
    return {result,trace,saved:ctx.activeFocusBatch};
  }
  for(const scenario of ["self","wrong-url","duplicate","protected","reviewed","pending-gone"]){
    const x=run(scenario);assert.equal(x.result,false,file+" "+scenario);assert.deepEqual(x.trace,[]);assert.equal(x.saved,null);
  }
  for(const scenario of ["save-scope","save-target","ledger-scope","modal-scope","modal-target","modal-throw",...(file.startsWith("desktop")?["confirm-scope","confirm-target"]:[])]){
    const x=run(scenario);assert.equal(x.result,false,file+" "+scenario);assert(!x.trace.some(t=>t.startsWith("tab:")||t==="history"||t==="audit"));if(!scenario.startsWith("confirm"))assert(x.saved);
  }
  const interrupted=run("during-open");assert.equal(interrupted.result,false);assert.equal(interrupted.trace.filter(t=>t.startsWith("tab:")).length,1);assert(!interrupted.trace.includes("history")&&!interrupted.trace.includes("audit"));
  for(const scenario of ["valid","pending-ok","popup"]){
    const x=run(scenario);assert.equal(x.result,true,file+" "+scenario);assert.equal(x.trace.filter(t=>t.startsWith("tab:")).length,2);assert(x.trace.indexOf("modal")<x.trace.findIndex(t=>t.startsWith("tab:")));
  }
  console.log("PASS "+file+": initial and retry Focus authority");
 }

// Desktop audit interception must never invent reopen events before the
// canonical eligibility check, nor double-count a valid request.
{
 const source=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
 const a=source.indexOf("if(typeof window.openConfirmedFocusRows==='function'"),b=source.indexOf("// Review ledgers commit synchronously.",a);
 assert(a>=0&&b>a);
 const runtime=source.slice(a,b);
 function run(button,allow,throws=false,initial=false){
  const events=[],A={suppressOpen:initial},batch={kind:"main",label:"fixture",rows:[{username:"resolved"},{username:"eligible"}]};
  const window={};
  window.igcReopenSavedFocusBatch=()=>{
   if(throws)throw Error("fixture");
   if(!allow)return false;
   if(!A.suppressOpen)events.push("generic:eligible");
   events.push("history:eligible");return true;
  };
  for(const n of ["reopenSafeFocusBatch","reopenActiveFocusBatch","reopenExtraFocusBatch"])window[n]=()=>window.igcReopenSavedFocusBatch(batch);
  const ctx={window,A,activeFocusBatch:batch,activeExtraReviewBatch:batch,device:()=>({}),add:e=>events.push("prelog:"+e.username),igcAuditReportAsync:()=>{}};
  vm.createContext(ctx);vm.runInContext(runtime,ctx);
  let result;try{result=window[button]()}catch(e){assert.equal(e.message,"fixture");result="threw";}
  return {result,events,suppress:A.suppressOpen};
 }
 for(const button of ["reopenSafeFocusBatch","reopenActiveFocusBatch","reopenExtraFocusBatch"]){
  assert.deepEqual(run(button,false),{result:false,events:[],suppress:false});
  assert.deepEqual(run(button,true),{result:true,events:["history:eligible"],suppress:false});
  assert.deepEqual(run(button,false,true,true),{result:"threw",events:[],suppress:true});
 }
 console.log("PASS Desktop: single canonical reopen audit authority");
}
