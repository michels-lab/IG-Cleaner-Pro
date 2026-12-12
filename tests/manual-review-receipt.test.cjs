"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const cut=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const source=cut("function saveReviewedState(mutate){","// Stage protection")+
 cut("function igcStageHistoryEvents(","function igcReadCohortForMutation(")+
 cut("function ensureProfileHistory(","function recordRowsHistory(")+
 cut("function showVerifyPopup(rows){","function formatActionDate(")+
 cut("function rowsFromLastOpenedBatch(){","// =====================================================================")+
 cut("function undoLastVerificationBatch(){","function openSelectedPendingTabs(")+
 cut("function toggleDone(","function toggleProtected(")+
 cut("function igcCommitManualOpenAttempts(","function igcOpenManualSelection(");
 // Include helpers before rowsFromLastOpenedBatch, if present. The original
 // source is runnable too, so the negative fixture detects the old defect.
 const helpers=html.includes("function igcManualReviewIdentity(")?cut("function igcManualReviewIdentity(","function rowsFromLastOpenedBatch(){"):"";
 const setup=()=>{
  let generation=0,active="A",fail="",opened=0;
  const raw=new Map(),nodes=new Map(),prior={mode:"following",reviewedAt:100,reviewReason:"keep"};
  const rows=[{username:"prior",href:"https://www.instagram.com/prior/",relation:"no"},{username:"new",href:"https://www.instagram.com/new/",relation:"no"}];
  const c={console,Date,JSON,Set,Map,currentMode:"following",lastOpenedBatch:[],lastOpenedBatchMeta:null,
   lastVerifiedBatchForUndo:[],sessionStats:{reviewed:0,opened:0,openBatches:0},doneSet:new Set(["prior"]),
   reviewedMeta:{prior:{...prior}},selected:new Set(rows.map(r=>r.username)),
   LS_DONE:"done",LS_REVIEW_META:"meta",LS_PROFILE_HISTORY:"history",LS_ACTION_LOG:"activity",actionLog:[],
   profileHistory:{},igcProfileHistoryLoadError:false,cleanUsername:u=>u,profileUrl:u=>"https://www.instagram.com/"+u+"/",
   igcCompactHistoryText:JSON.stringify,igcObserveProfileHistory(raw,scope){c.igcProfileHistoryBaseline={raw,scope}},
   localStorage:{getItem:k=>raw.get(active+k)??null,setItem(k,v){if(fail===k)throw Error("quota");raw.set(active+k,v)},removeItem:k=>raw.delete(active+k)},
   window:{IGC_INSTAGRAM_PROFILES:{owner:"fixture",get active(){return active},get generation(){return generation}},open(){opened++}},
   document:{getElementById(id){if(!nodes.has(id))nodes.set(id,{style:{},value:"new reason"});return nodes.get(id)}},
   rowByUsername:u=>rows.find(r=>r.username===u),visibleSelectedRows:()=>rows,
   makeReviewMeta:(r,reason)=>({mode:c.currentMode,reviewedAt:200,reviewReason:reason}),
   isDoneValid:r=>c.doneSet.has(r.username)&&c.reviewedMeta[r.username]?.mode===c.currentMode,contextLabel:()=>"manual",relationLabels:()=>({bad:"bad",good:"good"}),
   esc:x=>x,msg(){},logAction(){},renderAll(){},forceLiveRefresh(){},addBatchHistory(){}
  };
  const seed=()=>{raw.set(active+"done",JSON.stringify([...c.doneSet]));raw.set(active+"meta",JSON.stringify(c.reviewedMeta))};seed();
  vm.createContext(c);vm.runInContext(helpers+source,c);
  return {c,rows,prior,raw,seed,nodes,renew:()=>{generation+=2},switchToB:()=>{active="B";generation++;c.doneSet=new Set(["prior"]);c.reviewedMeta={prior:{...prior,reviewedAt:999}};seed()},fail:v=>{fail=v===true?"done":v||""},opened:()=>opened};
 };
 {const x=setup();x.c.showVerifyPopup(x.rows);x.renew();x.c.reopenLastOpenedBatch();x.c.confirmOpenedVerified();
  assert.equal(x.opened(),0,entry+" ABA reopen");assert.equal(x.c.doneSet.size,1,entry+" ABA confirm");}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.c.currentMode="followers";x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,1);}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.rows[1].relation="changed";x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,1);}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.c.doneSet.add("new");x.c.reviewedMeta.new={mode:"following",reviewedAt:999,reviewReason:"other window"};x.seed();
  const before=x.raw.get("Ameta");assert.equal(x.c.reopenLastOpenedBatch(),false);x.c.confirmOpenedVerified();
  assert.equal(x.raw.get("Ameta"),before);assert.equal(x.c.sessionStats.reviewed,0);assert.equal(x.opened(),0);assert.equal(x.raw.has("Ahistory"),false);}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.rows[1].htmlUnknown=true;x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,1);}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.rows[1].dateOther=123;x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,1);}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,2);
  assert.equal(JSON.parse(x.raw.get("Ahistory")).new.events.at(-1).event,"review");
  x.c.undoLastVerificationBatch();assert.equal(x.c.doneSet.size,1);assert.deepEqual(JSON.parse(JSON.stringify(x.c.reviewedMeta.prior)),x.prior);
  const journal=JSON.parse(x.raw.get("Ahistory"));assert.equal(journal.prior.events.at(-1).event,"undo");
  assert.equal(journal.new.reviewed,1);assert.equal(journal.new.events.at(-1).event,"undo");}
 {const x=setup();x.c.markSelectedDone();x.switchToB();const b=x.raw.get("Bmeta");x.c.undoLastVerificationBatch();assert.equal(x.raw.get("Bmeta"),b);}
 {const x=setup();x.c.markSelectedDone();x.c.reviewedMeta.new.reviewedAt=999;x.seed();const b=x.raw.get("Ameta");x.c.undoLastVerificationBatch();assert.equal(x.raw.get("Ameta"),b);assert.equal(x.c.doneSet.size,2);}
 {const x=setup();x.c.showVerifyPopup(x.rows);const b=x.raw.get("Ameta");x.fail(true);x.c.confirmOpenedVerified();assert.equal(x.raw.get("Ameta"),b);assert.equal(x.c.doneSet.size,1);assert.equal(x.c.sessionStats.reviewed,0);x.fail(false);x.c.confirmOpenedVerified();assert.equal(x.c.doneSet.size,2);x.fail(true);x.c.undoLastVerificationBatch();assert.equal(x.c.doneSet.size,2);x.fail(false);x.c.undoLastVerificationBatch();assert.equal(x.c.doneSet.size,1);}
 {const x=setup();x.c.showVerifyPopup(x.rows);const before=x.raw.get("Ameta");
  x.fail("history");x.c.confirmOpenedVerified();assert.equal(x.raw.get("Ameta"),before);
  assert.equal(x.c.doneSet.size,1);assert.equal(x.raw.has("Ahistory"),false);assert.equal(x.c.sessionStats.reviewed,0);
  x.fail(false);x.c.confirmOpenedVerified();const committed=x.raw.get("Ahistory");
  x.fail("history");x.c.undoLastVerificationBatch();assert.equal(x.raw.get("Ahistory"),committed);
  assert.equal(x.c.doneSet.size,2);x.fail(false);x.c.undoLastVerificationBatch();assert.equal(x.c.doneSet.size,1);}
 // The table checkbox and bulk unmark must use the same durable history plan.
 {const x=setup(),control={checked:true};x.fail("history");
  assert.equal(x.c.toggleDone("new",true,control),false);assert.equal(control.checked,false);
  assert.equal(x.c.doneSet.size,1);assert.equal(x.c.sessionStats.reviewed,0);assert.equal(x.raw.has("Ahistory"),false);
  x.fail(false);control.checked=true;assert.equal(x.c.toggleDone("new",true,control),true);
  const reviewed=x.raw.get("Ahistory");assert.equal(JSON.parse(reviewed).new.events.at(-1).event,"review");
  assert.equal(x.c.sessionStats.reviewed,1);x.fail("history");control.checked=false;
  assert.equal(x.c.toggleDone("new",false,control),false);assert.equal(control.checked,true);
  assert.equal(x.raw.get("Ahistory"),reviewed);assert(x.c.doneSet.has("new"));
  x.fail(false);control.checked=false;assert.equal(x.c.toggleDone("new",false,control),true);
  assert.equal(JSON.parse(x.raw.get("Ahistory")).new.events.at(-1).event,"undo");assert(!x.c.doneSet.has("new"));
  assert.equal(x.c.toggleDone("absent",true,control),false);assert.equal(control.checked,false);assert(!x.c.doneSet.has("absent"));}
 {const x=setup();x.c.markSelectedDone();x.c.reviewedMeta.prior.mode="followers";x.seed();
  const prior=x.c.reviewedMeta.prior,history=x.raw.get("Ahistory");x.fail("history");
  assert.equal(x.c.unmarkSelectedDone(),false);assert.equal(x.raw.get("Ahistory"),history);assert.equal(x.c.doneSet.size,2);
  x.fail(false);assert.equal(x.c.unmarkSelectedDone(),true);assert(x.c.doneSet.has("prior"));
  assert.deepEqual(x.c.reviewedMeta.prior,prior);assert(!x.c.doneSet.has("new"));
  assert.equal(JSON.parse(x.raw.get("Ahistory")).new.events.at(-1).event,"undo");}
 {const x=setup();x.c.showVerifyPopup(x.rows);x.fail("history");
  assert.equal(x.c.reopenLastOpenedBatch(),false);assert.equal(x.opened(),0);assert.equal(x.raw.has("Ahistory"),false);
  x.fail("activity");assert.equal(x.c.reopenLastOpenedBatch(),false);assert.equal(x.opened(),0);assert.equal(x.raw.has("Ahistory"),false);assert.equal(x.c.actionLog.length,0);
  x.fail(false);assert.equal(x.c.reopenLastOpenedBatch(),true);assert.equal(x.opened(),2);
  assert.equal(JSON.parse(x.raw.get("Ahistory")).new.events.at(-1).event,"reopen");
  assert.equal(JSON.parse(x.raw.get("Aactivity"))[0].type,"reopen");assert.equal(JSON.parse(x.raw.get("Aactivity"))[0].data.count,2);
  assert.equal(x.c.doneSet.size,1);assert.equal(x.c.sessionStats.reviewed,0);}
}
console.log("PASS: manual review scope, frozen relation, and conditional Undo on both HTML entrypoints");

;(async()=>{
 for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
  const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  const a=html.indexOf("  function classifyHtmlCoverage("),b=html.indexOf("  window.igcEvaluateHtmlEvidence=evaluate;",a);
  assert(a>=0&&b>a,entry);
  let generation=0,files=[],read;
  const now=1_800_000_000, following=[{username:"known",timestamp:now-20*86400},{username:"absent",timestamp:now}];
  const S={},c={S,evidenceRequest:0,followingRaw:following,followersRaw:[following[0]],followersMap:new Map([["known",following[0]]]),
   igcLocalLedgerScope:()=>String(generation),sourceRecords:()=>({source:"fixture",records:files}),
   recordFormat:r=>r.format,recordText:r=>read?read(r):Promise.resolve(r.range),rangeFromHtml:r=>r,
   resetState(){c.evidenceRequest++;Object.assign(S,{active:false,partial:false,unknown:0,candidates:0,mutual:0})},renderInfo(){}};
  vm.createContext(c);vm.runInContext(html.slice(a,b),c);
  const full={start:now-30*86400,end:now}, shard=range=>({format:"html",name:"followers.html",range});
  for(const ranges of [[null],[{start:0,end:now}],[full,null],[full,{start:now-2*86400,end:now}],[{start:now-30*86400,end:now-10*86400}]]){
   files=ranges.map(shard);const result=await c.evaluate({refresh:false});assert.equal(result.active,true);assert.equal(result.partial,true);assert.equal(result.mutual,1);assert.equal(result.unknown,1);assert.equal(result.candidates,0);
  }
  files=[shard(full)];assert.equal((await c.evaluate({refresh:false})).partial,false);assert.equal(S.candidates,1);
  files=[shard(full),{format:"json"}];assert.equal((await c.evaluate({refresh:false})).partial,true);
  files=[shard(full)];let finish;read=()=>new Promise(resolve=>{finish=resolve});const late=c.evaluate({refresh:false});assert.equal(S.partial,true);
  generation+=2;read=null;files=[shard(null)];await c.evaluate({refresh:false});finish(full);assert.equal((await late).stale,true);assert.equal(S.partial,true);assert.equal(S.candidates,0);
  console.log("PASS "+entry+": partial/mixed HTML coverage, known positive and stale ABA publication fence");
 }
})().catch(error=>{console.error(error);process.exitCode=1});
