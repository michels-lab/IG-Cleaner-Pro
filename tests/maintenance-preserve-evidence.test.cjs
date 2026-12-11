"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const file of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",file),"utf8");
 const section=(a,b)=>{let i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const old={kind:"main",count:2,rows:[{username:"resolved"},{username:"remaining"}]};
 const h={lastOpened:123,unconfirmed:7,events:[{event:"open",at:123}]};
 const evidence=JSON.stringify(h),opened=new Set(["pending"]);
 let deny=true,silent=false,refresh=0,historyWrites=0,openedWrites=0;
 const durable=new Map([["focus",JSON.stringify(old)]]);
 const originalBytes=durable.get("focus");
 const ctx={console,activeFocusBatch:old,activeExtraReviewBatch:old,profileHistory:{resolved:h},
  pendingOpenedSet:opened,doneSet:new Set(["resolved"]),LS_ACTIVE_FOCUS_BATCH:"focus",
  activeBatchRowResolved:r=>r.username==="resolved",
  localStorage:{
   getItem:key=>durable.get(key)??null,
   setItem(key,value){
    assert.equal(ctx.activeFocusBatch,old,"RAM published before disk");
    if(deny)throw Error("QuotaExceededError");
    if(!silent)durable.set(key,value);
   },
   removeItem:key=>durable.delete(key)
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
 vm.runInContext(section("function safeBatchRow(","function activeBatchUserSet("),ctx);
 ctx.igcObserveFocusStorage(originalBytes);
 vm.runInContext(section("function pruneResolvedActiveFocusBatch(","function forceClearStuckFocusBatch("),ctx);
 vm.runInContext(section("function activeBatchPendingRows(","function forceClearActiveBatchOnly("),ctx);
 vm.runInContext(section("function autoCleanGarbageStates(","function runAuditAndCleanup("),ctx);
 assert.equal(ctx.autoCleanGarbageStates(false),0);
 assert.equal(ctx.activeFocusBatch,old);assert.equal(ctx.activeExtraReviewBatch,old);
 assert.equal(old.rows.length,2);assert.equal(refresh,0);
 assert.equal(JSON.stringify(h),evidence);assert(opened.has("pending"));
 assert.equal(historyWrites,0);assert.equal(openedWrites,0);
 assert.equal(durable.get("focus"),originalBytes);
 deny=false;silent=true;
 assert.equal(ctx.autoCleanGarbageStates(false),0,"Silent storage rejection must not report cleanup");
 assert.equal(ctx.activeFocusBatch,old);assert.equal(ctx.activeExtraReviewBatch,old);
 assert.equal(durable.get("focus"),originalBytes);assert.equal(refresh,0);
 silent=false;
 assert.equal(ctx.autoCleanGarbageStates(false),1);
 assert.equal(ctx.activeFocusBatch.rows.length,1);assert.equal(ctx.activeFocusBatch.count,1);
 assert.equal(ctx.activeExtraReviewBatch,old,"Rendered modal stays bound to its original cohort");
 assert.notEqual(ctx.activeFocusBatch,ctx.activeExtraReviewBatch,"Maintenance must not retarget stale controls");
 assert.equal(ctx.igcDecodeActiveFocusBatch(JSON.parse(durable.get("focus"))).rows[0].username,"remaining");
 assert.equal(old.rows.length,2,"Old modal rows must remain immutable");
 assert.equal(historyWrites,0);assert.equal(openedWrites,0);
 assert.equal(JSON.stringify(h),evidence);assert(opened.has("pending"));
 assert.equal(ctx.autoCleanGarbageStates(false),0,"Idempotent");
 console.log("PASS "+file+": maintenance preserves evidence, staged pruning, denied writes, truthful counts");
}
