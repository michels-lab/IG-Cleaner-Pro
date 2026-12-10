"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
 const section=(a,b)=>{let i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const old={kind:"main",count:2,rows:[{username:"resolved"},{username:"remaining"}]};
 const h={lastOpened:123,unconfirmed:7,events:[{event:"open",at:123}]};
 const evidence=JSON.stringify(h),opened=new Set(["pending"]);
 let deny=true,refresh=0,historyWrites=0,openedWrites=0;
 const ctx={console,activeFocusBatch:old,activeExtraReviewBatch:old,profileHistory:{resolved:h},
  pendingOpenedSet:opened,doneSet:new Set(["resolved"]),
  activeBatchRowResolved:r=>r.username==="resolved",saveActiveFocusBatch(next){
    assert.equal(ctx.activeFocusBatch,old,"RAM published before disk");if(deny)throw Error("QuotaExceededError");
    assert.equal(next.count,1);assert.equal(next.rows[0].username,"remaining");
  },
  runLogicAudit:()=>[],igcPruneExpiredPauses:()=>0,renderLogicAudit:()=>{},msg:()=>{},
  pendingRows:()=>[{username:"pending",reviewed:true}],savePendingOpened:()=>openedWrites++,
  withTempMode:(_,fn)=>fn(),buildRowsForMode:()=>[{username:"resolved",followsBack:false,relationGood:false}],
  isDoneValidForMode:()=>false,saveProfileHistory:()=>historyWrites++,
  buildRows:()=>{},applyFilters:()=>{},renderPendingRequests:()=>{},renderFollowersMutualTab:()=>{},
  renderActiveBatchDock:()=>{},updateSessionPanel:()=>{},renderModuleDashboard:()=>{},
  forceLiveRefresh:()=>refresh++,closeSafeFocusPopup:()=>{},closeFocusDialogAfterDecision:()=>{}
 };
 vm.createContext(ctx);
 vm.runInContext(section("function pruneResolvedActiveFocusBatch(","function forceClearStuckFocusBatch("),ctx);
 vm.runInContext(section("function activeBatchPendingRows(","function forceClearActiveBatchOnly("),ctx);
 vm.runInContext(section("function autoCleanGarbageStates(","function runAuditAndCleanup("),ctx);
 assert.equal(ctx.autoCleanGarbageStates(false),0);
 assert.equal(ctx.activeFocusBatch,old);assert.equal(ctx.activeExtraReviewBatch,old);
 assert.equal(old.rows.length,2);assert.equal(refresh,0);
 assert.equal(JSON.stringify(h),evidence);assert(opened.has("pending"));
 assert.equal(historyWrites,0);assert.equal(openedWrites,0);
 deny=false;
 assert.equal(ctx.autoCleanGarbageStates(false),1);
 assert.equal(ctx.activeFocusBatch.rows.length,1);assert.equal(ctx.activeFocusBatch.count,1);
 assert.equal(ctx.activeFocusBatch,ctx.activeExtraReviewBatch);
 assert.equal(JSON.stringify(h),evidence);assert(opened.has("pending"));
 assert.equal(ctx.autoCleanGarbageStates(false),0,"Idempotent");
 console.log("PASS "+file+": maintenance preserves evidence, staged pruning, denied writes, truthful counts");
}
