"use strict";
// Regression: a newly opened review-confirmation dialog may never inherit a
// previous Pending decision or silently default to Still pending.
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const src=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function body(begin,end){
 const from=src.indexOf(begin),to=src.indexOf(end,from+begin.length);
 assert(from>=0&&to>from,"Missing dialog function "+begin);
 return src.slice(from,to);
}
const nodes=new Map();
function node(id){
 if(!nodes.has(id))nodes.set(id,{
  value:"still_pending",textContent:"",innerHTML:"",style:{},className:"",
  classList:{add(){},remove(){}},setAttribute(){}
 });
 return nodes.get(id);
}
const ctx={
 document:{getElementById:node},activeFocusBatch:null,activeExtraReviewBatch:null,
 setActiveFocusBatch(kind,rows,label){ctx.activeFocusBatch={kind,rows,label,openedAt:Date.now()}},
 activeBatchRowResolved:()=>false,
 igcBatchQuality:rows=>({confirmed:rows.length,total:rows.length,changes:0,historical:0,unverifiable:0,stable:0}),
 igcWhyOpened:()=>"",igcProfileHistoryText:()=>"",igcReviewChangeInfo:()=>({text:"",changed:false}),
 igcStableRelationInfo:()=>({stable:false}),focusContextHtml:()=>"",
 closeSafeFocusPopup:()=>{},clearActiveFocusBatch:()=>{},msg:()=>{},esc:String,
 lastPendingBatch:[],lastMutualBatch:[]
};ctx.window=ctx;
vm.createContext(ctx);
vm.runInContext(body("function showExtraFocusModal(","function reopenExtraFocusBatch()"),ctx);
vm.runInContext(body("function showSafeFocusPopup(","function reopenSafeFocusBatch()"),ctx);
const rows=[{username:"only.fictional",href:"https://www.instagram.com/only.fictional/",relation:"No me sigue"}];
for(const kind of ["main","mutual","followers","pending"]){
 ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
 node("extraFocusDecision").value="still_pending";
 ctx.showExtraFocusModal(kind,rows,"focus-"+kind);
 assert.equal(node("extraFocusDecision").value,"reviewed",
  "Extra Focus "+kind+" must reset to Reviewed before manual confirmation");
 node("safeFocusDecision").value="still_pending";
 ctx.activeFocusBatch=null;ctx.activeExtraReviewBatch=null;
 ctx.showSafeFocusPopup(kind,rows,"safe-focus-"+kind);
 assert.equal(node("safeFocusDecision").value,"reviewed",
  "Safe Focus "+kind+" must reset to Reviewed before manual confirmation");
}
const saved=ctx.activeFocusBatch;
assert.equal(ctx.showSafeFocusPopup("main",rows,"different"),false);
assert.equal(ctx.activeFocusBatch,saved);
assert.equal(ctx.showExtraFocusModal("main",rows,"different"),false);
assert.equal(ctx.activeFocusBatch,saved);
ctx.activeBatchRowResolved=()=>true;
assert.equal(ctx.showSafeFocusPopup(saved.kind,rows,saved.label),false);
assert.equal(ctx.activeFocusBatch,saved,"A stale modal must not erase the durable batch");
assert(src.includes('<option value="reviewed">Reviewed / verified</option>'));
assert(src.includes('<option value="still_pending">Still pending</option>'),
 "Still Pending must remain an explicit user-selectable decision");
assert(src.includes("const decision=document.getElementById('safeFocusDecision')?.value||'reviewed'"),
 "Confirmation must respect owner's actual selected decision");
assert(src.includes("const decision=document.getElementById('extraFocusDecision')?.value||'reviewed'"),
 "Secondary confirmation must also respect owner-selected decision");
console.log("PASS: all Review/Followers/Mutuals/Pending confirmation popups default to Reviewed and retain explicit choice");

/* A render failure must not authorize an invisible or stale cohort. */
for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const fn=name=>{const i=html.lastIndexOf("function "+name+"("),j=html.indexOf("\nfunction ",i+1);assert(i>=0&&j>i,name);return html.slice(i,j)};
 for(const mode of ["safe","extra"]){
  const prefix=mode==="safe"?"safeFocus":"extraFocus",popupId=mode==="safe"?"safeFocusPopup":"extraFocusModal",show=mode==="safe"?"showSafeFocusPopup":"showExtraFocusModal";
  const rows=[{username:"fixture.new",href:"https://www.instagram.com/fixture.new/"}],batch={kind:"pending",label:"Fixture",openedAt:10,rows},old={...batch,rows:[{username:"fixture.old"}]};
  const elements=new Map(),warnings=[];let missing="",failure="",scope="A";
  function element(id){
    if(id===missing)return null;
    if(!elements.has(id))elements.set(id,{value:"still_pending",textContent:"",style:{display:"flex"},classList:{add(){},remove(){}},
      set innerHTML(v){if(id===prefix+"List"&&failure==="render")throw Error("Fixture render failure");if(id===prefix+"List"&&failure==="scope")scope="B";this.html=v},get innerHTML(){return this.html||""}});
    return elements.get(id);
  }
  const c={document:{getElementById:element},activeFocusBatch:batch,activeExtraReviewBatch:old,
    lastPendingBatch:old.rows,lastMutualBatch:[],activeBatchRowResolved:()=>false,igcLocalLedgerScope:()=>scope,
    igcSetFocusRecoveryUI:()=>{},msg:m=>warnings.push(m),esc:String,focusContextText:()=>"",focusContextHtml:()=>"",
    igcBatchQuality:()=>({total:1,confirmed:1,changes:0,historical:0,unverifiable:0,stable:0}),igcWhyOpened:()=>"",
    igcProfileHistoryText:()=>"",igcReviewChangeInfo:()=>({text:""}),igcStableRelationInfo:()=>({stable:false})};
  vm.createContext(c);vm.runInContext(fn(show),c);
  missing=prefix+"List";assert.equal(c[show]("pending",rows,"Fixture"),false,"No list means no confirmation authority");
  assert.equal(c.activeFocusBatch,batch);assert.equal(c.activeExtraReviewBatch,null);assert.equal(element(popupId).style.display,"none");assert.equal(c.lastPendingBatch,old.rows);
  missing="";failure="render";assert.equal(c[show]("pending",rows,"Fixture"),false);assert.equal(c.activeExtraReviewBatch,null);assert.equal(c.activeFocusBatch,batch);
  failure="scope";assert.equal(c[show]("pending",rows,"Fixture"),false);assert.equal(c.activeExtraReviewBatch,null);assert.equal(element(popupId).style.display,"none");
  scope="A";failure="";assert.equal(c[show]("pending",rows,"Fixture"),true);
  assert.equal(c.activeExtraReviewBatch,batch);assert.equal(element(popupId).style.display,"flex");assert.equal(element(prefix+"Decision").value,"reviewed");
  assert(element(prefix+"List").innerHTML.includes("fixture.new"));assert(!element(prefix+"List").innerHTML.includes("fixture.old"));
  assert.equal(element(mode==="safe"?"extraFocusModal":"safeFocusPopup").style.display,"none");assert.equal(warnings.length,3);
 }
 const batch={kind:"main",label:"Fixture",rows:[{username:"fixture.new"}]},old={...batch,rows:[{username:"fixture.old"}]};
 let destructive=0,confirmed=0;
 const c={activeFocusBatch:batch,activeExtraReviewBatch:old,cleanupResolvedActiveBatch:()=>false,activeBatchPendingRows:b=>b.rows,showSafeFocusPopup:()=>false,msg(){},forceClearStuckFocusBatch:()=>destructive++,igcCommitFocusDecision:()=>{confirmed++;return true}};
 vm.createContext(c);vm.runInContext(fn("recoverActiveFocusBatch"),c);
 assert.equal(c.recoverActiveFocusBatch(),false);assert.equal(c.activeExtraReviewBatch,old,"Recovery request cannot pre-bind a failed view");
 c.activeExtraReviewBatch=null;vm.runInContext(fn("confirmSafeFocusReviewed"),c);vm.runInContext(fn("markSafeFocusNotReviewed"),c);
 assert.equal(c.confirmSafeFocusReviewed(),false);assert.equal(c.markSafeFocusNotReviewed(),false);assert.equal(destructive,0,"An absent view cannot invoke destructive recovery");assert.equal(confirmed,0);assert.equal(c.activeFocusBatch,batch);
 console.log("PASS "+entry+": review display, render/scope failure and legacy modal parity");
}
