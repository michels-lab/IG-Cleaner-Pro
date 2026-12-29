"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const src=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const lines=src.split("\n");
const spots=lines.map((v,i)=>v.includes("setActiveFocusBatch(")?[i+1,v.trim()]:null).filter(Boolean);
assert(spots.length>=9,"Expected all normal, Recheck, Double Check, and Pending callsites");
for(const [line,text] of spots){
 if(text.startsWith("function setActiveFocusBatch("))continue;
 assert(/if\s*\(\s*setActiveFocusBatch\(|if\s*\(\s*.*setActiveFocusBatch\(/.test(text),
  `Every Focus caller must check persistence before it can open profiles: line ${line}: ${text}`);
 assert(/===false/.test(text),`Caller must explicitly stop on failed save: line ${line}`);
}
const pend=src.slice(src.indexOf("function igcPendingDoubleStart("),src.indexOf("function igcPendingDoubleCheckOne("));
const doubleCohort=pend.indexOf("if(setActiveFocusBatch(");
const cycleCommit=pend.indexOf("try{igcPendingDoubleSaveSeen(nextSeen,observed)}");
const modalReady=pend.lastIndexOf("try{if(showSafeFocusPopup('pending',saved.rows,label)===false)return false;}");
const tabRequest=pend.indexOf("igcRequestFocusTabs(targets,");
const openHistory=pend.indexOf("recordRowsHistory(requested,'open'");
assert(doubleCohort>0,"Pending double-check requires durable active batch");
assert(cycleCommit>doubleCohort&&modalReady>cycleCommit&&tabRequest>modalReady&&openHistory>tabRequest,
 "Double Check must persist the cohort, then its cycle, show Reviewed, request tabs and ONLY THEN journal history");
assert(pend.includes("if(setActiveFocusBatch('pending',chosen,label,'double',true)===false)"),
 "Double Check mode and deferred history must be part of the FIRST durable cohort");
const legacy=src.slice(src.indexOf("function openDoubleCheckNoMeSigueN("),src.indexOf("function resetDoubleCheckCycle(",src.indexOf("function openDoubleCheckNoMeSigueN(")));
assert(legacy.indexOf("if(setActiveFocusBatch(")>0,"Legacy double check must reject failed persistence");
assert(legacy.indexOf("if(setActiveFocusBatch(")<legacy.indexOf("saveDoubleCheckSeen(seen)"),
 "Legacy double check cannot advance cycle before persistence");
console.log("PASS: every Focus callsite guards storage failure before opening tabs or advancing review cycles");

// Real final public Recheck/Double override, not an earlier shadowed handler.
for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
 const source=fs.readFileSync(path.join(__dirname,"..",entry),"utf8"),vm=require("node:vm");
 const take=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i+a.length);assert(i>=0&&j>i);return source.slice(i,j)};
 const code=take("function igcLocalLedgerScope(){","// Stage protection")+take("function igcReadRecheckCycle(","</script>")+take("function activeBatchRowResolved(","function pruneResolvedActiveFocusBatch(");
 const store=new Map(),trace=[];let silent=false,epochFail=false;
 const rows=[{username:"own.profile"},{username:"first"},{username:"first"},{username:"second"},{username:"unknown",htmlUnknown:true}].map(r=>({...r,href:"https://www.instagram.com/"+r.username+"/"}));
 const c={LS_RECHECK_SEEN:"recheck",LS_DOUBLE_CHECK_SEEN:"double",activeFocusBatch:null,activeExtraReviewBatch:null,
  reviewedMeta:{first:{reviewedAt:100}},doneSet:new Set(["first"]),protectedSet:new Set(),snoozeMap:{},pendingReviewedMeta:{},pendingSnoozeMap:{},
  localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){if((silent&&k==="double")||(epochFail&&k==="ig_cleaner_double_check_epoch"))return;store.set(k,String(v))},removeItem:k=>store.delete(k)},
  window:{IGC_INSTAGRAM_PROFILES:{owner:"fixture",active:"A",generation:1,accounts:[{account_key:"A",username:"own.profile"}]},open:u=>trace.push("tab:"+u)},
  withTempMode:(_,fn)=>fn(),buildRowsForMode:()=>rows,isSnoozed:()=>false,isDoneValidForMode:r=>r.username==="first",calcPriority:()=>({score:1}),
  setActiveFocusBatch(kind,rs,label,reviewMode,defer,_,epoch){c.activeFocusBatch={kind,rows:rs,label,reviewMode,openedAt:200,reviewCycleEpoch:epoch};c.activeExtraReviewBatch=c.activeFocusBatch;trace.push("saved");return true},
  showSafeFocusPopup:()=>{trace.push("modal");return true},igcConfirmBatchQuality:()=>true,confirm:()=>true,
  msg:()=>{},recordRowsHistory:()=>trace.push("history"),logAction:()=>{},forceLiveRefresh:()=>{},renderDoubleCheckStats:()=>{}
 };
 vm.createContext(c);vm.runInContext(code,c);
 const prior={kind:"pending",rows:[{username:"prior"}]};c.activeFocusBatch=prior;
 assert.equal(c.v96OpenNoMeSigueRecheck(30,"double"),false);assert.equal(c.activeFocusBatch,prior);assert.equal(trace.length,0);
 c.activeFocusBatch=null;store.set("double","{bad");
 assert.equal(c.v96OpenNoMeSigueRecheck(30,"double"),false);assert.equal(store.get("double"),"{bad");
 store.set("double","[]");silent=true;
 assert.equal(c.v96OpenNoMeSigueRecheck(30,"double"),false);
 assert.equal(trace.filter(s=>s.startsWith("tab:")).length,0);assert.equal(c.activeFocusBatch.reviewMode,"double");
 c.activeFocusBatch=null;silent=false;trace.length=0;
 assert.equal(c.v96OpenNoMeSigueRecheck(30,"double"),true);
 assert.deepEqual(Array.from(c.activeFocusBatch.rows,r=>r.username).sort(),["first"],"Double Check must not pad with never-reviewed second");
 assert.equal(trace[0],"saved");assert.equal(trace[1],"modal");assert.equal(trace.at(-1),"history");
 assert.equal(c.activeBatchRowResolved(rows[1],"main"),false);c.reviewedMeta.first.reviewedAt=201;
 assert.equal(c.activeBatchRowResolved(rows[1],"main"),true);
 assert.equal(c.resetDoubleCheckCycle(),false);
 c.activeFocusBatch=null;const before=store.get("double");epochFail=true;
 assert.equal(c.resetDoubleCheckCycle(),false);assert.equal(store.get("double"),before);
 epochFail=false;assert.equal(c.resetDoubleCheckCycle(),true);assert.equal(store.get("double"),"[]");
 console.log("PASS "+entry+": real Recheck/Double overrides preserve active work, strict cycle, verified reset, own-profile/duplicate/unknown exclusion and previous-review fence");
}
