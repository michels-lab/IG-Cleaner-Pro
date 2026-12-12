"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const src=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function code(start,next){
 const a=src.indexOf(start);assert(a>=0,"Missing "+start);
 const b=src.indexOf(next,a+start.length);assert(b>a,"Missing end marker "+next);
 return src.slice(a,b);
}
const history={},doneSet=new Set(["reviewed.stale"]),reviewedMeta={"meta.reviewed":{mode:"followers"}};
const row=u=>({username:u,href:"https://www.instagram.com/"+u+"/",followsBack:false,relationGood:false,htmlUnknown:false,done:false,protected:false,opened:false,reviewed:false,snoozed:false,riskLevel:"medio",dateMain:1});
const ctx={
 console,Date,Math,Set,Object,Number,String,
 doneSet,reviewedMeta,protectedSet:new Set(),pendingOpenedSet:new Set(),pendingReviewedMeta:{},history,
 profileHistoryOf:user=>history[typeof user==="string"?user:user.username]||null,
 isSnoozed:()=>false,isInActiveFocus:()=>false,tooRepeatedForNormalFocus:()=>false,
 activeBatchRowResolved:()=>false,
 isPendingOpenableForFocus:r=>!r.opened&&!r.reviewed&&!r.snoozed
};
vm.createContext(ctx);
for(const part of [
 code("function isPreviouslyHandledForNormalFocus(","function allMainFocusOpenableRows()"),
 code("function isMutualOpenableForFocus(","function focusFunnelData("),
 code("function isFollowerOpenableForFocus(","function followersReviewedTodayCount("),
 code("function focusBatchFill(","function pendingAnyFocusCandidates()")
])vm.runInContext(part,ctx,{timeout:1500});
const fresh=row("fresh.user"),stale=row("reviewed.stale"),meta=row("meta.reviewed"),
 previouslyOpened=row("opened.user"),olderFollower=row("old.follower"),
 oldMutual=row("old.mutual");
history["opened.user"]={opened:2,lastSection:"main",events:[{event:"open",details:{kind:"main"}}]};
history["old.follower"]={opened:1,lastSection:"followers",events:[{event:"open",details:{kind:"followers"}}]};
history["old.mutual"]={reviewed:1,lastSection:"mutual",events:[{event:"review",details:{kind:"mutual"}}]};
assert(ctx.isMainFocusOpenable(fresh));
for(const r of [stale,meta,previouslyOpened])assert.equal(ctx.isMainFocusOpenable(r),false,
 "Main manual may not recycle "+r.username);
assert.equal(ctx.isMainFocusOpenable({...fresh,htmlUnknown:true}),false);
assert.equal(ctx.isFollowerOpenableForFocus(olderFollower),false);
assert.equal(ctx.isMutualOpenableForFocus(oldMutual),false);
assert.equal(ctx.isFollowerOpenableForFocus(fresh),true);
assert.equal(ctx.isMutualOpenableForFocus(fresh),true);
ctx.pendingOpenedSet.add("pending.open");
assert.equal(ctx.isPreviouslyHandledForNormalFocus(row("pending.open"),"pending"),true);
assert.equal(ctx.isPreviouslyHandledForNormalFocus(row("pending.new"),"pending"),false);
const arr=x=>Array.from(x,r=>r.username);
assert.deepEqual(arr(ctx.focusBatchFill([stale,fresh],[meta,previouslyOpened],20,"main")),["fresh.user"]);
assert.deepEqual(arr(ctx.focusBatchFill([olderFollower,fresh],[meta],20,"followers")),["fresh.user"]);
assert.deepEqual(arr(ctx.focusBatchFill([oldMutual,fresh],[stale],20,"mutual")),["fresh.user"]);
assert.equal(ctx.isFollowerOpenableForFocus(previouslyOpened),true,
 "Opening Review cannot contaminate independent follower-side opener");
// Run the real shared admission and journal implementation on both entrypoints.
for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const part=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const first=row("fresh.user"),old=row("opened.user"),own=row("own.user"),guarded=row("protected.user"),unknown={...row("unknown.user"),htmlUnknown:true};
 const rows=[first,old,stale,meta,own,guarded,unknown],opened=[],raw=new Map();
 let gen=1,denied=false,denyKey='',confirmations=0,changeOnConfirm=false;
 const h={"opened.user":{opened:1,lastSection:"main",events:[{event:"open",details:{kind:"main"}}]}};
 const c={...ctx,doneSet:new Set(["reviewed.stale"]),reviewedMeta:{"meta.reviewed":{mode:"followers"}},
  filteredRows:rows,selected:new Set(rows.map(r=>r.username)),protectedSet:new Set(["protected.user"]),currentMode:"following",
  document:{getElementById:()=>({value:"not_following_back"})},nextOpenContext:null,lastOpenedBatchMeta:null,
  cleanUsername:u=>String(u||"").toLowerCase(),profileUrl:u=>"https://www.instagram.com/"+u+"/",
  profileHistory:h,profileHistoryOf:u=>c.profileHistory[u]||null,igcProfileHistoryLoadError:false,LS_PROFILE_HISTORY:"history",LS_ACTION_LOG:"activity",actionLog:[],
  igcCompactHistoryText:JSON.stringify,igcObserveProfileHistory(value,scope){c.igcProfileHistoryBaseline={raw:value,scope}},
  localStorage:{getItem:k=>raw.get(k)??null,setItem(k,v){if(denied||k===denyKey)throw Error("quota");raw.set(k,v)},removeItem:k=>raw.delete(k)},
  window:{open:href=>opened.push(href),IGC_INSTAGRAM_PROFILES:{owner:"fixture",active:"a",get generation(){return gen},accounts:[{account_key:"a",username:"own.user"}]}},
  sessionStats:{opened:0,openBatches:0},actionSummaryCounts:()=>({bad:1,good:0}),contextLabel:()=>"manual",
  forceLiveRefresh(){},logAction(){},showVerifyPopup(){},addBatchHistory(){},msg(){},
  confirm(){confirmations++;if(changeOnConfirm)gen+=2;return true}
 };
 raw.set("history",JSON.stringify(h));vm.createContext(c);
 vm.runInContext(part("function igcLocalLedgerScope()","// The second-pass visit ledger"),c);
 vm.runInContext(part("function igcStageHistoryEvents(","function igcReadCohortForMutation("),c);
 vm.runInContext(part("function ensureProfileHistory(","function recordRowsHistory("),c);
 vm.runInContext(part("function igcManualReviewIdentity(","function igcManualReviewState("),c);
 vm.runInContext(part("function isPreviouslyHandledForNormalFocus(","function allMainFocusOpenableRows()"),c);
 vm.runInContext(part("function igcManualOpenCandidates(","// Alias por compatibilidad"),c);
 c.igcObserveProfileHistory(raw.get("history"),c.igcLocalLedgerScope());
 denied=true;assert.equal(c.openSelectedPendingTabs(),false);assert.equal(opened.length,0);assert.equal(c.sessionStats.opened,0);assert.equal(c.profileHistory,h);
 denied=false;denyKey="activity";const before=raw.get("history");
 assert.equal(c.openSelectedPendingTabs(),false);assert.equal(raw.get("history"),before);
 assert.equal(raw.has("activity"),false);assert.equal(c.actionLog.length,0);assert.equal(opened.length,0);assert.equal(c.sessionStats.opened,0);
 denyKey="";assert.equal(c.openSelectedPendingTabs(),true);
 assert.equal(JSON.parse(raw.get("activity"))[0].data.count,1);
 const savedActivity=raw.get("activity");raw.set("activity",JSON.stringify([{id:"other-window",data:{count:99}},...c.actionLog]));
 c.selected=new Set(["protected.user"]);assert.equal(c.openAllSelectedTabs(),false);
 assert.equal(c.sessionStats.opened,1);assert.equal(c.actionLog.length,1);raw.set("activity",savedActivity);assert.deepEqual(opened,[first.href]);assert.equal(c.profileHistory["fresh.user"].lastSection,"main");
 assert.equal(c.openSelectedPendingTabs(),false);assert.equal(opened.length,1);
 c.selected=new Set(["fresh.user","own.user","opened.user"]);changeOnConfirm=true;
 assert.equal(c.openAllSelectedTabs(),false);assert.equal(confirmations,1);assert.equal(opened.length,1);
 changeOnConfirm=false;c.igcObserveProfileHistory(raw.get("history"),c.igcLocalLedgerScope());
 assert.equal(c.openAllSelectedTabs(),true);assert.equal(confirmations,2);assert.equal(opened.length,3);
 assert.equal(c.profileHistory["opened.user"].events.at(-1).event,"reopen");
 assert.equal(JSON.parse(raw.get("activity"))[0].data.count,2);
 assert(!opened.includes(own.href));assert.equal(c.sessionStats.opened,3);
 console.log("PASS "+entry+": scoped admission, no repeats, own exclusion, durable journal and stale confirmation rejection");
}
for(const kind of ["main","mutual","followers","pending"]){
 const predicate={main:"isMainFocusOpenable",mutual:"isMutualOpenableForFocus",
  followers:"isFollowerOpenableForFocus",pending:"isPendingOpenableForFocus"}[kind];
 assert(src.includes("igcIsNewChange(r,'"+kind+"')&&"+predicate+"(r)"),
  "New Changes must enforce no-repeat guard for "+kind);
}
assert(src.includes("function openRecheckNotFollowingN("),
 "Explicit Recheck must still exist");
assert(src.includes("Recheck explícito: \${already.length} de \${rows.length}"),
 "Open all selected must warn about already reviewed profiles before explicit re-open");
assert(src.includes("type:prior.has(row.username)?'reopen':'open'"),
 "Explicit re-open still records the visit in the scoped journal");
console.log("PASS: Review, Mutuals, Followers, Pending ordinary batches never repeat handled profiles; explicit Recheck preserved");

for(const entry of ["index.html","android/app/src/main/assets/ig_cleaner_workspace.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const begin=html.indexOf("function igcManualEventTime("),end=html.indexOf("function igcStandardActivityTop(",begin);
 assert(begin>=0&&end>begin,entry);
 const now=Date.parse("2026-12-08T12:00:00Z"),ts=now-1000;
 const items=[
   {id:"valid",type:"focus",ts,data:{count:30}},
   {id:"valid",type:"focus",ts,data:{count:30}},
   {id:"zero",type:"open",ts,data:{count:0}},
   {id:"bad",type:"focus",ts,data:{count:"NaN"}},
   {id:"future",type:"focus",ts:now+1000,data:{count:40}},
   {id:"conflict",type:"reopen",ts,data:{count:3}},
   {id:"conflict",type:"reopen",ts,data:{count:4}},
   {id:"scaled",type:"open",ts:ts*1000,count:2},
   {id:"second",type:"open",ts:Math.floor(ts/1000),count:"5"},
   {id:"missing",type:"focus",ts,data:{requested:30}},
   {id:"review",type:"verify",ts,data:{count:99}},
   {id:"historical",type:"focus",ts:now-25*3600000,data:{count:6}}
 ];
 const sandbox={Date:{now:()=>now},igcModuleActionItems:()=>items,
    todayStartTsMs:()=>Date.parse("2026-12-08T00:00:00Z"),
    IGC_MODULE_SESSION_STARTED_AT:now-5000,actionLog:Array(500).fill({})};
 vm.createContext(sandbox);
 vm.runInContext(html.slice(begin,end),sandbox,{timeout:1500});
 const m=sandbox.igcOpenMetrics("review");
 assert.equal(m.session,37,entry+": no duplicate/zero/future/fake count");
 assert.equal(m.today,37);assert.equal(m.h1,37);assert.equal(m.h2,37);assert.equal(m.h3,37);
 assert.equal(m.week,43);assert.equal(m.unknown,4);assert.equal(m.retentionLimited,true);
 assert.equal(sandbox.igcManualEventTime({ts:Date.parse("2099-01-01T00:00:00Z")},now),null);
 assert.equal(sandbox.igcManualRequestedCount({data:{count:0},count:20}),0);
 assert(html.includes("Recorded profile-open requests"));
 assert(html.includes("Not proof that Chrome opened a tab or that a profile was reviewed."));
 assert(html.includes("Older records may be missing (500-event limit)."));
 console.log("PASS "+entry+": exact manual activity request counts, windows, invalid/future evidence and retention disclosure");
}
