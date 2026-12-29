"use strict";
// Regression: Focus KPI must reflect the actual openable cohort immediately,
// while Double Check includes previously confirmed current and stale reviews.
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function extract(from,to){
  const start=html.indexOf(from), end=html.indexOf(to,start+from.length);
  assert(start>=0&&end>start, "Missing Focus counter source: "+from);
  return html.slice(start,end);
}
const rows=[
  {username:"a",followsBack:false,relationGood:false},
  {username:"b",followsBack:false,relationGood:false},
  {username:"c",followsBack:false,relationGood:false},
  {username:"mutual",followsBack:true,relationGood:true}
];
const scoped={first:rows,second:[{username:"other",followsBack:false,relationGood:false}]};
let active="first";
const done={first:new Set(),second:new Set()};
const seen={first:{recheck:new Set(),double:new Set()},second:{recheck:new Set(),double:new Set()}};
const ctx={
  Date,Math,Set,console,window:{},
  igcReadRecheckCycle:mode=>({seen:seen[active][mode]}),
  calcPriority:()=>({score:0}),
  doneSet:{has:u=>done[active].has(u)},
  V113:{cache:null,cacheAt:0,cacheMs:2000},
  safe:(fn,fallback)=>{try{return fn()}catch{return fallback}},
  withTempMode:(_mode,fn)=>fn(),
  buildRowsForMode:()=>scoped[active],
  pendingRows:()=>[],followersMutualRows:()=>[],
  protectedSet:new Set(),isSnoozed:()=>false,
  isDoneValidForMode:r=>done[active].has(r.username),
  isMainFocusOpenable:r=>!r.followsBack&&!r.relationGood&&!done[active].has(r.username),
  cleanUsername:u=>u
};
vm.createContext(ctx);
vm.runInContext(extract("function v96NoMeSigueRowsForRecheck(","function v96OpenNoMeSigueRecheck("),ctx);
vm.runInContext(extract("function uniq(rows){","function tag(label,value"),ctx);
vm.runInContext(extract("function rowsFor(kind){","function stateFor(kind){"),ctx);
function counts(){
  return {
    main:ctx.rowsFor("main").length,
    recheck:ctx.rowsFor("recheck").length,
    double:ctx.rowsFor("double").length,
    reviewed:ctx.cache().noMeSigue.filter(r=>ctx.isDoneValidForMode(r,"following")).length
  };
}
assert.deepEqual(counts(),{main:3,recheck:0,double:0,reviewed:0});
done.first.add("a");
assert.deepEqual(counts(),{main:2,recheck:0,double:1,reviewed:1},
  "Reviewed confirmation must update the KPI without waiting for the 2-second cache to expire");
done.first.add("b");
assert.deepEqual(counts(),{main:1,recheck:0,double:2,reviewed:2});
active="second";
assert.deepEqual(counts(),{main:1,recheck:0,double:0,reviewed:0},
  "Switching Instagram accounts must not reuse a KPI snapshot from another account");
done.second.add("other");
assert.deepEqual(counts(),{main:0,recheck:0,double:1,reviewed:1});
active="first";
assert.deepEqual(counts(),{main:1,recheck:0,double:2,reviewed:2},
  "Returning to previous account must show its own current review state");
scoped.first.push({username:"fresh",followsBack:false,relationGood:false});
assert.deepEqual(counts(),{main:2,recheck:0,double:2,reviewed:2},
  "A genuine new import may legitimately increase availability");
// Realistic 30-person batch: confirmations must be idempotent, and rapid account
// switching/re-import must not reintroduce reviewed candidates into normal Focus.
const batch=Array.from({length:30},(_,i)=>({username:"batch."+i,followsBack:false,relationGood:false}));
scoped.first.push(...batch);
const beforeBatch=counts();
for(const r of batch)done.first.add(r.username);
assert.equal(counts().main,beforeBatch.main-30,
  "Thirty confirmed eligible reviews must remove exactly thirty normal Focus candidates");
assert.equal(counts().recheck,beforeBatch.recheck,
  "Recheck excludes currently valid reviews");
assert.equal(counts().reviewed,beforeBatch.reviewed+30,
  "Thirty confirmed reviews must be counted once");
for(let i=0;i<8;i++){
  active="second";
  assert.deepEqual(counts(),{main:0,recheck:0,double:1,reviewed:1});
  active="first";
  assert.equal(counts().main,beforeBatch.main-30,
    "Fast account switching must not restore reviewed Focus candidates");
}
scoped.first=[...scoped.first.map(r=>({...r}))]; // ZIP re-import returns fresh row objects.
ctx.V113.cache=null;
assert.equal(counts().main,beforeBatch.main-30,
  "Fresh ZIP row objects and cache invalidation cannot override completed reviews");
assert.equal(counts().reviewed,beforeBatch.reviewed+30);
seen.first.recheck.add("a");
seen.first.double.add("b");seen.first.double.add("c");
assert.equal(counts().recheck,0);
assert.equal(counts().double,beforeBatch.double+30-1,"Only confirmed eligible cycle members count; never-reviewed c is excluded");
active="second";assert.equal(counts().recheck,0);assert.equal(counts().double,1);
console.log("PASS: Focus counter is live, consistent with actual openable rows and isolated between accounts");

// Visible review and session labels match the entrypoint language without
// changing persisted relation codes, historical journals or Instagram DOM terms.
const desktopSession=extract("function updateSessionPanel(){","\nfunction ");
for(const label of ["visible selected","visible verified","open batches","total currently verified"]){
  assert(desktopSession.includes("<span>"+label+"</span>"),"Missing English session label: "+label);
}
for(const old of ["seleccionados visibles","visibles verificados","tandas abiertas"]){
  assert(!desktopSession.includes("<span>"+old+"</span>"),"Mixed desktop session label: "+old);
}
const web=fs.readFileSync(path.join(__dirname,"../index.html"),"utf8");
const ws=web.slice(web.indexOf("function updateSessionPanel(){"),web.indexOf("\nfunction ",web.indexOf("function updateSessionPanel(){")+10));
for(const label of ["reviewed this session","unresolved this session","relationship changed"]){
  assert(ws.includes("<span>"+label+"</span>"),"Missing English standalone session label: "+label);
}

/* The cards and lower KPIs must use the same verified ledger and eligible cohort.
   Run this against each distributed workspace, not just a duplicate test model. */
for(const file of ["../desktop/ig_cleaner_pro_v120_27_synced_companion.html","../index.html"]){
  const ui=fs.readFileSync(path.join(__dirname,file),"utf8");
  const take=(from,to)=>{const i=ui.lastIndexOf(from),j=ui.indexOf(to,i+from.length);assert(i>=0&&j>i,file+": "+from);return ui.slice(i,j)};
  let scope="one",corrupt="",changeDuringRead=false,reads=0;
  const ledgers={one:{recheck:[],double:["c"]},two:{recheck:[],double:[]}};
  const profileRows={one:[{username:"a"},{username:"b"},{username:"c"},{username:"self"},{username:"a"},{username:"protected"},{username:"paused"},{username:"unknown",htmlUnknown:true},{username:"mutual",followsBack:true},{username:"bad/name"}],two:[{username:"different"}]};
  const element={innerHTML:""};
  const env={Set,Math,document:{getElementById:()=>element},
    window:{IGC_INSTAGRAM_PROFILES:{accounts:[{account_key:"one",username:"self"},{account_key:"two",username:"self2"}],active:"one"}},
    igcReadRecheckCycle:mode=>{
      if(mode===corrupt)throw Error("Unreadable ledger");
      const observed=scope,values=ledgers[observed][mode];reads++;
      if(changeDuringRead&&reads===2)scope="two";
      return {scope:observed,raw:JSON.stringify(values),epochRaw:null,seen:new Set(values)};
    },
    withTempMode:(_mode,f)=>f(),buildRowsForMode:()=>profileRows[scope],
    protectedSet:new Set(["protected"]),isSnoozed:r=>r.username==="paused",
    isDoneValidForMode:r=>r.username==="a"||r.username==="c",doneSet:new Set(["a","c","b"]), reviewedMeta:{b:{mode:"following",reviewedAt:123}}, allMainFocusOpenableRows:()=>[], 
    calcPriority:()=>({score:0})};
  vm.createContext(env);
  vm.runInContext(take("function v96NoMeSigueRowsForRecheck(","function v96OpenNoMeSigueRecheck("),env);
  vm.runInContext(take("function igcReviewCycleView(mode)","/* ========================="),env);
  const snapshot=mode=>JSON.parse(JSON.stringify(env.igcReviewCycleView(mode)));
  assert.deepEqual(snapshot("recheck"),{total:1,remaining:1,awaiting:0,reviewed:0},file);
  assert.deepEqual(snapshot("double"),{total:3,remaining:2,awaiting:0,reviewed:2},file);
  assert.equal(snapshot("recheck").remaining,env.v96NoMeSigueRowsForRecheck("recheck").length);
  assert.equal(snapshot("double").remaining,env.v96NoMeSigueRowsForRecheck("double").length);
  assert(ui.includes("kind===\'double\'?\'Double Check remaining\'"),file+": explicit remaining label");
  ledgers.one.double.push("a","b");assert.equal(snapshot("double").remaining,0,"Confirmed final eligible profile exhausts cycle");
  ledgers.one.double.pop();ledgers.one.double.pop();
  env.activeFocusBatch={kind:"main",reviewMode:"double",rows:[{username:"c"}]};
  assert.equal(snapshot("double").awaiting,1,"Reserved batch is not a completed review");
  assert.equal(snapshot("recheck").awaiting,0);
  env.renderDoubleCheckStats();
  assert.match(element.innerHTML,/<b>1<\/b><span>awaiting confirmation/);
  env.activeFocusBatch=null;
  assert.match(element.innerHTML,/<b>2<\/b><span>Double Check remaining/);
  assert.doesNotMatch(element.innerHTML,/Recheck remaining/);
  corrupt="double";assert.equal(env.igcReviewCycleView("double"),null);
  env.renderDoubleCheckStats();
  assert.match(element.innerHTML,/<b>—<\/b><span>Double Check remaining/);
  assert.doesNotMatch(element.innerHTML,/Recheck remaining/);
  corrupt="";scope="two";env.window.IGC_INSTAGRAM_PROFILES.active="two";
  assert.deepEqual(snapshot("double"),{total:0,remaining:0,awaiting:0,reviewed:0});
  // Owner's screenshot: never fill a second-review batch with 15 first-time profiles.
  scope="one";env.window.IGC_INSTAGRAM_PROFILES.active="one";
  const verified=Array.from({length:15},(_,i)=>({username:"second."+i}));
  const fresh=Array.from({length:15},(_,i)=>({username:"new."+i}));
  profileRows.one=[...fresh,...verified,{username:"changed"},{username:"opened.only"},{username:"other.module"}];
  env.isDoneValidForMode=r=>r.username.startsWith("second.");
  env.reviewedMeta=Object.fromEntries(verified.map((r,i)=>[r.username,{mode:"following",reviewedAt:100+i}]));
  env.reviewedMeta.changed={mode:"following",reviewedAt:200};
  env.reviewedMeta["other.module"]={mode:"followers",reviewedAt:100};
  env.profileHistoryOf=u=>u==="opened.only"?{events:[{event:"open",ts:90,details:{kind:"main"}}]}:null;
  ledgers.one.double=[];
  const chosen=Array.from(env.v96NoMeSigueRowsForRecheck("double").slice(0,30),r=>r.username);
  assert.equal(chosen.length,16);assert.equal(chosen[0],"changed");assert.equal(chosen[1],"second.0");
  assert.ok(!chosen.some(u=>u.startsWith("new.")||u==="opened.only"||u==="other.module"));
  ledgers.one.double.push("changed","second.0");assert.equal(snapshot("double").remaining,14);
  assert.ok(!ui.includes('data-focus-card="recheck"'));assert.ok(!ui.includes('onclick="resetRecheckCycle()"'));
  assert.ok(ui.includes("if(id==='list'){updateSessionPanel();renderDoubleCheckStats();"));
  assert.ok(/function renderAll\(\)\{[^}]*renderDoubleCheckStats\(\)/.test(ui));
  scope="one";reads=0;changeDuringRead=true;
  // Simulate ledger/scope changing between the two verified reads.
  env.igcReadRecheckCycle=mode=>{const s=reads++===0?"one":"two";const v=ledgers[s][mode];return {scope:s,raw:JSON.stringify(v),epochRaw:null,seen:new Set(v)}};
  assert.equal(env.igcReviewCycleView("recheck"),null);
}
console.log("PASS: review-cycle KPI, actual eligibility, unreadable ledger and account-switch parity across Desktop and standalone HTML");
