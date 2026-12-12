"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const script=html.match(/<script id="igc-v12024-frozen-focus-preview-js">([\s\S]*?)<\/script>/)?.[1];
assert(script,"Missing frozen Focus preview logic");new vm.Script(script);
const store=new Map(),nodes=new Map(),opens=[],messages=[];
function node(id){if(!nodes.has(id))nodes.set(id,{
 textContent:"",innerHTML:"",disabled:false,value:"",
 className:"",style:{},classList:{add(){},remove(){}},setAttribute(){}
});return nodes.get(id)}
const row=user=>({username:user,href:"https://www.instagram.com/"+user+"/",timestamp:Date.now()});
const ctx={
  console,Math,Number,String,Date,Object,Set,Map,JSON,Error,
  pendingRequestsRaw:[row("old.one"),row("old.two")],
  followersRaw:[],followingRaw:[],
  pendingCandidateRows:()=>ctx.pendingRequestsRaw,
  pendingAnyFocusCandidates:()=>ctx.pendingRequestsRaw,
  allMainFocusOpenableRows:()=>[],
  igcBatchQuality:rows=>({total:rows.length,confirmed:rows.length,
    changes:0,historical:0,unverifiable:0,stable:0}),
  igcWhyOpened:()=>"",igcProfileHistoryText:()=>"",focusContextHtml:()=>"",focusContextText:()=>"",
  esc:String,
  openConfirmedFocusRows:(rows)=>{opens.push(rows.map(r=>r.username));return true},
  msg:(message)=>messages.push(message),
  localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,String(v)),
    removeItem:k=>store.delete(k)},
  document:{querySelectorAll:()=>[],getElementById:node,
    addEventListener(){}},
  setTimeout:()=>{}
};ctx.window=ctx;
vm.createContext(ctx);
const ledgerStart=html.indexOf("function igcLocalLedgerScope(){"),ledgerEnd=html.indexOf("// Stage protection",ledgerStart);
vm.runInContext(html.slice(ledgerStart,ledgerEnd),ctx);vm.runInContext(script,ctx,{timeout:1500});
ctx.igcPreviewNextFocus("pending",2);
assert.equal(node("igcFocusPreviewOpen").disabled,false);
assert.match(node("igcFocusPreviewList").innerHTML,/old.one/);
ctx.pendingRequestsRaw=[row("new.one"),row("new.two"),row("fresh.three")];
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"stale");
assert.equal(opens.length,0,"Stale batch must not silently open or substitute old profiles");
assert.equal(node("igcFocusPreviewOpen").disabled,false,
  "After importing new files the regenerated Focus preview must be actionable");
assert.match(node("igcFocusPreviewList").innerHTML,/new.one/);
assert.doesNotMatch(node("igcFocusPreviewList").innerHTML,/old.one/);
assert.match(messages.at(-1),/Updated the preview/);
assert.equal(ctx.igcPreparedFocusVisibleState().ticket,ctx.igcPreparedFocusViewTicket());
assert.deepEqual(Array.from(ctx.igcPreparedFocusVisibleState().batch.usernames),["new.one","new.two"]);
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"opened");
assert.equal(ctx.igcPreparedFocusVisibleState(),null);
assert.deepEqual(Array.from(opens[0]),["new.one","new.two"]);
ctx.pendingRequestsRaw=[row("third.batch.one"),row("third.batch.two")];
ctx.igcPreviewNextFocus("pending",2);
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"opened");
assert.deepEqual(Array.from(opens[1]),["third.batch.one","third.batch.two"]);
// Same current relationship data, different stored preview from another window.
const ledgerKey="ig_v12024_prepared_focus_batches";
ctx.igcPreviewNextFocus("pending",2);
const prepared=JSON.parse(store.get(ledgerKey)),visible=prepared["pending:2"];
const rival={...visible,usernames:[...visible.usernames].reverse(),createdAt:visible.createdAt+1};
store.set(ledgerKey,JSON.stringify({...prepared,"pending:2":rival}));
const oldOpens=opens.length;
assert.equal(ctx.igcOpenFocusPreviewBatch(),"stale");
assert.equal(opens.length,oldOpens,"A competing preview cannot open before it is displayed");
assert.equal(ctx.igcOpenFocusPreviewBatch(),"opened");
assert.deepEqual(Array.from(opens.at(-1)),rival.usernames);
// A-B-A: old editor callbacks and open buttons cannot edit or open another account.
const registry={owner:"owner",active:"A",generation:0};ctx.IGC_INSTAGRAM_PROFILES=registry;
const scoped=new Map();
ctx.localStorage={getItem:k=>scoped.get(registry.active+"::"+k)??null,setItem:(k,v)=>scoped.set(registry.active+"::"+k,String(v)),removeItem:k=>scoped.delete(registry.active+"::"+k)};
const originalA=[row("a.one"),row("a.two")];ctx.pendingRequestsRaw=originalA;ctx.igcPreviewNextFocus("pending",2);
const aBytes=scoped.get("A::"+ledgerKey),aTicket=ctx.igcPreparedFocusViewTicket();
registry.active="B";registry.generation++;ctx.pendingRequestsRaw=[row("b.one"),row("b.two"),row("b.three")];ctx.igcPreviewNextFocus("pending",2);
const bBytes=scoped.get("B::"+ledgerKey);
assert.deepEqual(Array.from(ctx.igcPreparedFocusVisibleState().batch.usernames),["b.one","b.two"]);
assert.equal(ctx.igcRemovePreparedFocusUser("a.one",aTicket),"stale");
assert.equal(scoped.get("B::"+ledgerKey),bBytes);assert.equal(scoped.get("A::"+ledgerKey),aBytes);
assert.equal(ctx.igcRemovePreparedFocusUser("b.one",ctx.igcPreparedFocusViewTicket()),true);
assert.deepEqual(JSON.parse(scoped.get("B::"+ledgerKey))["pending:2"].usernames,["b.two","b.three"]);
const editedB=scoped.get("B::"+ledgerKey);
registry.active="A";registry.generation++;ctx.pendingRequestsRaw=originalA;
assert.equal(ctx.igcPreparedFocusVisibleState(),null);
assert.equal(ctx.igcOpenFocusPreviewBatch(),"stale");
assert.equal(scoped.get("A::"+ledgerKey),aBytes);assert.equal(scoped.get("B::"+ledgerKey),editedB);
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"opened");
assert.deepEqual(Array.from(opens.at(-1)),["a.one","a.two"]);
ctx.igcPreviewNextFocus("pending",2);
ctx.pendingRequestsRaw=originalA.map(x=>({...x,timestamp:x.timestamp+1}));
const beforeChangedDate=opens.length;
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"stale","Same usernames with changed import timestamps require a new preview");
assert.equal(opens.length,beforeChangedDate);
assert.equal(ctx.igcTryOpenPreparedFocus("pending",2),"opened");
scoped.set("A::"+ledgerKey,"{corrupt preview");
assert.equal(ctx.igcPreviewNextFocus("pending",2),"stale");
assert.equal(scoped.get("A::"+ledgerKey),"{corrupt preview");
console.log("PASS: old frozen preview automatically becomes fresh/visible after import; explicit click opens correct second and third batches");
