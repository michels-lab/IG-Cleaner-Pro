"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
 const section=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const histories={opened:{events:[{event:"open",details:{kind:"main"}}]},released:{events:[{event:"open",details:{kind:"main"}},{event:"unconfirmed",details:{kind:"main"}}]}};
 let outcome=false,messages=[],renders=0;
 const ctx={console,doneSet:new Set(["reviewed"]),reviewedMeta:{historic:{reviewedAt:123}},pendingOpenedSet:new Set(["pending.open"]),pendingReviewedMeta:{},protectedSet:new Set(["protected"]),
  profileHistoryOf:u=>histories[u]||null,isSnoozed:()=>false,isInActiveFocus:()=>false,tooRepeatedForNormalFocus:()=>false,
  isDoneValidForMode:()=>false,activeBatchRowResolved:()=>false,
  pendingSmartCandidates:()=>[{username:"new.pending"}],followersMutualSmartCandidates:()=>[{username:"new.mutual"}],
  openConfirmedFocusRows:()=>outcome,renderPendingRequests:()=>renders++,renderFollowersMutualTab:()=>renders++,
  msg:(...args)=>messages.push(args),explainNoFocusCandidates:()=>{},viewBlockedFocus:()=>{}
 };
 vm.createContext(ctx);
 for(const [a,b] of [["function isPreviouslyHandledForNormalFocus(","function allMainFocusOpenableRows("],["function isPendingOpenableForFocus(","function focusFunnelData("],["function isFollowerOpenableForFocus(","function followersReviewedTodayCount("],["function focusBatchFill(","function pendingAnyFocusCandidates("],["function openAlternativeFocus(","function offerAlternativeFocus("]])vm.runInContext(section(a,b),ctx);
 const row=(username,extra={})=>({username,...extra});
 const main=["reviewed","historic","opened","protected","released","fresh","FRESH"].map(x=>row(x));
 assert.deepEqual([...ctx.focusBatchFill(main,[],30,"main")].map(r=>r.username),["released","fresh"]);
 assert.deepEqual([...ctx.focusBatchFill([row("pending.open",{opened:true}),row("new.pending")],[],30,"pending")].map(r=>r.username),["new.pending"]);
 for(const kind of ["followers","mutual"]){
  assert.deepEqual([...ctx.focusBatchFill([row("reviewed"),row("historic"),row("fresh")],[],30,kind)].map(r=>r.username),["fresh"]);
 }
 for(const kind of ["pending","mutual"]){
  assert.equal(ctx.openAlternativeFocus(kind,30),false);
  outcome=true;assert.equal(ctx.openAlternativeFocus(kind,30),true);outcome=false;
 }
 assert.equal(messages.length,0,"Alternative must not fabricate opening success");
 assert.equal(renders,4);
 console.log("PASS "+file+": no primary replay, fallback uses identical policy, failed alternative does not report success");
}
