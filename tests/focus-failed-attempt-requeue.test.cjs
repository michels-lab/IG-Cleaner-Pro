"use strict";
// A failed-open cohort must not become permanently visited: when the owner
// EXPLICITLY selects "Couldn't review yet", only that unconfirmed set may be
// retried. Real reviews and completed/previously-opened rows stay excluded.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
const begin=html.indexOf("function isPreviouslyHandledForNormalFocus(");
const end=html.indexOf("function isMainFocusOpenable(",begin);
assert(begin!==-1&&end>begin,"Normal Focus history guard missing");
const source=html.slice(begin,end);
const ctx={doneSet:new Set(),reviewedMeta:{},pendingOpenedSet:new Set(),pendingReviewedMeta:{},stored:{}};
ctx.profileHistoryOf=u=>ctx.stored[u]||null;vm.createContext(ctx);vm.runInContext(source,ctx);
const fake={username:"pending.alpha"};
const ev=(event,kind="main")=>({event,details:{kind}});
const run=(events,lastSection="main")=>{
 ctx.stored["pending.alpha"]={opened:1,reopened:0,reviewed:0,lastSection,events};
 return ctx.isPreviouslyHandledForNormalFocus(fake,"main");
};
// Without explicit owner declaration, old attempts stay excluded (no repeats).
assert.equal(run([ev("open")]),true);
assert.equal(run([ev("open"),ev("reopen")]),true);
// Owner explicitly could NOT review -> eligible to retry, never counted as Reviewed.
assert.equal(run([ev("open"),ev("unconfirmed")]),false);
assert.equal(run([ev("open"),ev("unconfirmed"),ev("open")]),true,
 "Once a real new attempt happens, don't automatically repeat it");
assert.equal(run([ev("open"),ev("unconfirmed"),ev("review")]),true);
// A durable scoped review remains evidence even if its separate metadata is absent.
assert.equal(run([ev("review"),ev("open"),ev("unconfirmed")]),true);
assert.equal(run([ev("review","followers"),ev("open"),ev("unconfirmed")]),false,
 "History from another module must not consume an unreviewed main attempt");
// Unconfirmed in unrelated module cannot release a main attempt.
assert.equal(run([ev("open"),ev("unconfirmed","pending")]),true);
// Saved review wins even if an explicit unconfirmed event follows.
ctx.doneSet.add(fake.username);
assert.equal(run([ev("open"),ev("review"),ev("unconfirmed")]),true);
ctx.doneSet.clear();ctx.reviewedMeta[fake.username]={reviewedAt:Date.now()};
assert.equal(run([ev("open"),ev("unconfirmed")]),true);
ctx.reviewedMeta={};
// Legacy opened rows without events remain blocked from normal Focus.
assert.equal(run([]),true);

const take=(a,b)=>{
 const start=html.indexOf(a),end=html.indexOf(b,start+a.length);
 assert(start>=0&&end>start,entry+": missing "+a);
 return html.slice(start,end);
};
const unconfirmedSource=take("function safeBatchRow(","// The saved raw cohort is the last version")+take("function igcLocalLedgerScope(){","// Stage protection")+
 take("function igcStageHistoryEvents(","function igcCommitSnoozeRows(")+
 take("function markSafeFocusNotReviewed(","function confirmSafeFocusReviewed(");
function checkRetrySaveFailure(fail){
 const messages=[],user="pending.alpha",prior={username:user,opened:1,events:[{event:"open",details:{kind:"main"}}]};
 const batch={kind:"main",rows:[{username:user}],label:"foco 30",openedAt:Date.now()};
 const raw=new Map([["history",JSON.stringify({[user]:prior})],["cohort",JSON.stringify(batch)]]);
 const before=[...raw],sync=[];
 const q={
  profileHistory:{[user]:JSON.parse(JSON.stringify(prior))},
  activeExtraReviewBatch:batch,activeFocusBatch:batch,Date,JSON,console:{error(){},warn(){}},
  LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"cohort",igcProfileHistoryLoadError:false,
  igcCompactHistoryText:JSON.stringify,
  localStorage:{getItem:k=>raw.get(k)??null,setItem(k,v){if(fail==="history")throw Error("QuotaExceededError");if(fail==="silent-history")return;raw.set(k,String(v))},removeItem(k){if(fail==="cohort")return;raw.delete(k)}},
  recordProfileHistory(u,event,details){const h=q.profileHistory[u];h.events=[...h.events,{event,details}]},
  igcObserveProfileHistory(raw,scope){q.igcProfileHistoryBaseline={raw,scope}},
  igcObserveFocusStorage(){},msg:m=>messages.push(String(m)),
  logAction(){},buildRows(){},applyFilters(){},renderModuleDashboard(){},
  closeSafeFocusPopup(){},closeExtraFocusModal(){},maybeContinueGuidedSession(){}
 };
 q.window={igcQueueStateSync:reason=>sync.push(reason)};
 q.igcProfileHistoryBaseline={raw:raw.get("history"),scope:JSON.stringify([null,null,null])};
 vm.createContext(q);vm.runInContext(unconfirmedSource,q);
 const result=q.markSafeFocusNotReviewed();
 if(fail){
  assert.equal(result,false);
  assert.equal(q.activeFocusBatch,batch,"If requeue cannot persist, keep batch recoverable");
  assert.equal(q.activeExtraReviewBatch,batch);
  assert.equal(JSON.stringify(q.profileHistory[user]),JSON.stringify(prior),"Rollback RAM on failed save");
  assert.deepEqual([...raw],before,"Preserve all durable bytes on failed release");
  assert.equal(sync.length,0);
  assert(messages.some(m=>/almacenamiento|guardar|storage/i.test(m)),"Explain storage issue to owner");
 }else{
  assert.equal(result,true);
  assert.equal(q.activeFocusBatch,null);
  assert.equal(q.activeExtraReviewBatch,null);
  assert.equal(raw.has("cohort"),false);
  assert.equal(q.profileHistory[user].events.at(-1).event,"unconfirmed");
  assert.equal(JSON.parse(raw.get("history"))[user].events.at(-1).event,"unconfirmed");
  assert.equal(sync.length,1);
 }
}
for(const fail of ["history","silent-history","cohort",null])checkRetrySaveFailure(fail);
console.log("PASS "+entry+": owner-confirmed failed attempt can be retried; durable rollback preserves reviewed and unrelated profiles");
}
