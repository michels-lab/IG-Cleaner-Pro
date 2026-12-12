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
 cut("function markSelectedDone(){","function unmarkSelectedDone(");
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
   LS_DONE:"done",LS_REVIEW_META:"meta",LS_PROFILE_HISTORY:"history",
   profileHistory:{},igcProfileHistoryLoadError:false,cleanUsername:u=>u,
   igcCompactHistoryText:JSON.stringify,igcObserveProfileHistory(raw,scope){c.igcProfileHistoryBaseline={raw,scope}},
   localStorage:{getItem:k=>raw.get(active+k)??null,setItem(k,v){if(fail===k)throw Error("quota");raw.set(active+k,v)},removeItem:k=>raw.delete(active+k)},
   window:{IGC_INSTAGRAM_PROFILES:{owner:"fixture",get active(){return active},get generation(){return generation}},open(){opened++}},
   document:{getElementById(id){if(!nodes.has(id))nodes.set(id,{style:{},value:"new reason"});return nodes.get(id)}},
   rowByUsername:u=>rows.find(r=>r.username===u),visibleSelectedRows:()=>rows,
   makeReviewMeta:(r,reason)=>({mode:c.currentMode,reviewedAt:200,reviewReason:reason}),
   isDoneValid:r=>c.doneSet.has(r.username),contextLabel:()=>"manual",relationLabels:()=>({bad:"bad",good:"good"}),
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
}
console.log("PASS: manual review scope, frozen relation, and conditional Undo on both HTML entrypoints");
