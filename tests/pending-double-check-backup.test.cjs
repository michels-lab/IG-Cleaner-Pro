"use strict";
/* GRANADA regression: a full backup must include per-account Pending Double
 * Check visit attempts, and restoring older data must never rewind the ledger.
 * No browser, account login, network or actual Instagram actions are used. */
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
function section(from,to){
 const a=html.indexOf(from),b=html.indexOf(to,a+from.length);
 assert(a>=0&&b>a,"Missing source span "+from);return html.slice(a,b);
}
const rawStore=new Map(),notices=[];let savedBackup=null,renderedPending=0;
const ctx={
 console,Set,Map,Array,Object,Number,String,Date,Math,JSON,
 IGС_PENDING_DOUBLE_TEST_ONLY:true,
 IGC_INSTAGRAM_PROFILES:{active:"ig_account_a",accounts:[
   {account_key:"ig_account_a",username:"firstaccount"},
   {account_key:"ig_account_b",username:"secondaccount"}]},
 localStorage:{
   getItem(key){return rawStore.get(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key)||null},
   setItem(key,v){rawStore.set(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key,String(v))},
   removeItem(key){rawStore.delete(ctx.IGC_INSTAGRAM_PROFILES.active+"::"+key)}
 },
 cleanUsername:u=>/^[a-z0-9._]+$/.test(String(u||"").toLowerCase())?String(u).toLowerCase():"",
 protectedSet:new Set(["protected.one"]),doneSet:new Set(["reviewed.one"]),
 reviewedMeta:{"reviewed.one":{reviewedAt:101}},actionLog:[],snoozeMap:{},
 dailyGoal:30,pendingRequestsRaw:[],pendingOpenedSet:new Set(["pending.one"]),
 pendingReviewedMeta:{"pending.one":{reviewedAt:101,decision:"still_pending",
    previousReviews:[{reviewedAt:80,decision:"reviewed"}]}},
 pendingSnoozeMap:{},activeFocusBatch:null,profileHistory:{},
 guidedSession100:null,internalSnapshot:null,
 currentMode:"following",pageSize:100,
 document:{getElementById:()=>({value:"all",checked:false})},
 msg:(message,level)=>notices.push({message,level}),
 getMediumThreshold:()=>40,getHighThreshold:()=>75,
 downloadFile:(filename,bytes,kind)=>{savedBackup=JSON.parse(bytes)},
 saveActionLog:()=>{},saveSnoozeMap:()=>{},savePendingRequests:()=>{},
 savePendingOpened:()=>{},savePendingReviewedMeta:()=>{},
 savePendingSnoozeMap:()=>{},saveActiveFocusBatch:()=>{},
 saveProfileHistory:()=>{},saveGuidedSession100:()=>{},saveConfig:()=>{},
 saveSet:()=>{},buildRows:()=>{},applyFilters:()=>{},
 renderBackupStats:()=>{},renderActionLog:()=>{},
 renderPendingRequests:()=>{renderedPending++},
 logAction:()=>{},LS_DAILY_GOAL:"daily_goal",LS_INTERNAL_SNAPSHOT:"snapshot",
 LS_PROT:"prot",LS_DONE:"done",LS_REVIEW_META:"review_meta",
};
ctx.window=ctx;
ctx.FileReader=class{readAsText(file){this.result=file.text;this.onload()}};
vm.createContext(ctx);
vm.runInContext(section("const IGC_PENDING_DOUBLE_SEEN=","function igcPendingDoubleRenderStatus(){"),ctx);
vm.runInContext(section("function exportFullBackup(){","function renderBackupStats(){"),ctx);
const importObj=data=>ctx.importFullBackup({files:[{text:JSON.stringify(data)}],value:"file"});
// 45 imported Pending requests; two separate verification cohorts 30 + 15.
ctx.igcPendingDoubleSaveSeen(new Set(Array.from({length:30},(_,i)=>"pending."+i)));
ctx.exportFullBackup();
assert.equal(savedBackup.instagramAccountKey,"ig_account_a");
assert.equal(savedBackup.pendingDoubleCheckSeen.length,30);
assert.equal(savedBackup.pendingReviewedMeta["pending.one"].previousReviews.length,1,
 "Historical decisions must still be in the full backup");
const oldBackup=structuredClone(savedBackup);
const new15=Array.from({length:15},(_,i)=>"pending."+(i+30));
ctx.igcPendingDoubleSaveSeen(new Set(new15));
importObj(oldBackup);
assert.equal(ctx.igcPendingDoubleSeen().size,45,
 "Restoring previous backup must UNION with newer attempted visits, never rewind");
assert(ctx.igcPendingDoubleSeen().has("pending.44"));
assert(ctx.igcPendingDoubleSeen().has("pending.0"));
importObj(oldBackup);
assert.equal(ctx.igcPendingDoubleSeen().size,45,"Repeated imports must be idempotent");
assert(renderedPending>=2,"New cycle counters must refresh after import");
// Older backup has no Double Check key; retain current progress untouched.
const legacy={...oldBackup};delete legacy.pendingDoubleCheckSeen;
importObj(legacy);
assert.equal(ctx.igcPendingDoubleSeen().size,45);
// Malformed payloads may not overwrite the legitimate set.
const malformed={...oldBackup,pendingDoubleCheckSeen:"everything"};
importObj(malformed);
assert.equal(ctx.igcPendingDoubleSeen().size,45);
// Cross-account backup MUST be rejected, even when it includes valid mark names.
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_b";
ctx.igcPendingDoubleSaveSeen(new Set(["another.1"]));
const beforeB=[...ctx.igcPendingDoubleSeen()];
importObj(oldBackup);
assert.deepEqual([...ctx.igcPendingDoubleSeen()],beforeB);
assert(notices.some(x=>x.level==="e"&&x.message.includes("otro Instagram")));
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_a";
assert.equal(ctx.igcPendingDoubleSeen().size,45);
assert.equal(ctx.pendingReviewedMeta["pending.one"].decision,"still_pending");
assert.equal(ctx.pendingReviewedMeta["pending.one"].previousReviews.length,1);
assert.match(html,/localStorage\.removeItem\(IGC_PENDING_DOUBLE_SEEN\);\s*igcPendingDoubleSelected\.clear\(\);\s*applyFilters\(\)/,
 "Explicit user-confirmed clear-all must also clear the independent review cycle");
console.log("PASS: Pending Double Check full backup 45 marks, monotonic same-account restore, old/malformed backups and cross-account isolation");

// Deferred FileReader: capture account owner/generation before any await,
// including an A -> B -> A transition with identical final account key.
ctx.IGC_INSTAGRAM_PROFILES.owner="u_fixture_17";
ctx.IGC_INSTAGRAM_PROFILES.generation=0;
ctx.exportFullBackup();
const bound=structuredClone(savedBackup);
assert.equal(bound.instagramOwnerFingerprint,"u_fixture_17");
let deferred;
ctx.FileReader=class{readAsText(file){this.result=file.text;deferred=this}};
const beforeRaw=JSON.stringify([...rawStore]);
const beforeReviews=JSON.stringify([...ctx.doneSet]);
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_b";
ctx.IGC_INSTAGRAM_PROFILES.generation++;
ctx.IGC_INSTAGRAM_PROFILES.active="ig_account_a";
ctx.IGC_INSTAGRAM_PROFILES.generation++;
deferred.onload();
assert.equal(JSON.stringify([...rawStore]),beforeRaw);
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
assert(notices.some(x=>x.level==="e"&&x.message.includes("workspace changed")));
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.IGC_INSTAGRAM_PROFILES.owner="u_other_7";
deferred.onload();
assert.equal(JSON.stringify([...rawStore]),beforeRaw);
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
importObj({...bound,reviewed:["foreign.replacement"]});
deferred.onload();
assert(notices.some(x=>x.level==="e"&&x.message.includes("otro propietario")));
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
ctx.IGC_INSTAGRAM_PROFILES.owner="u_fixture_17";
importObj({...bound,reviewed:["foreign.replacement"]});
ctx.localStorage.setItem("ig_v13_done",'["newer.review"]');
deferred.onload();
assert.equal(ctx.localStorage.getItem("ig_v13_done"),'["newer.review"]');
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);
importObj({...bound,reviewed:["foreign.replacement"]});
deferred.onload();
assert(notices.some(x=>x.level==="e"&&x.message.includes("would remove saved")));
assert.equal(JSON.stringify([...ctx.doneSet]),beforeReviews);

 
// Fresh synchronous fixture after the deferred-reader/ABA cases.
ctx.FileReader=class{readAsText(file){this.result=file.text;this.onload()}};
ctx.localStorage.removeItem("ig_v13_done");
const rejectWithoutWrites=(data,message)=>{
  const bytes=JSON.stringify([...rawStore]),reviews=JSON.stringify(ctx.pendingReviewedMeta);
  const opened=JSON.stringify([...ctx.pendingOpenedSet]),pending=JSON.stringify(ctx.pendingRequestsRaw);
  const history=JSON.stringify(ctx.profileHistory),done=JSON.stringify([...ctx.doneSet]);
  const renders=renderedPending;
  importObj(data);
  assert.equal(notices.at(-1).level,"e");
  assert.match(notices.at(-1).message,message);
  assert.equal(JSON.stringify([...rawStore]),bytes);
  assert.equal(JSON.stringify(ctx.pendingReviewedMeta),reviews);
  assert.equal(JSON.stringify([...ctx.pendingOpenedSet]),opened);
  assert.equal(JSON.stringify(ctx.pendingRequestsRaw),pending);
  assert.equal(JSON.stringify(ctx.profileHistory),history);
  assert.equal(JSON.stringify([...ctx.doneSet]),done);
  assert.equal(renderedPending,renders);
};
ctx.localStorage.setItem("ig_v47_pending_requests","[]");
rejectWithoutWrites({...bound,pendingRequestsRaw:[{username:"resolved.one"}]},/existing Pending snapshot/);
ctx.pendingRequestsRaw=[{username:"current.one",timestamp:42}];
ctx.localStorage.setItem("ig_v47_pending_requests",JSON.stringify(ctx.pendingRequestsRaw));
rejectWithoutWrites({...bound,pendingRequestsRaw:[]},/existing Pending snapshot/);
importObj({...bound,pendingRequestsRaw:structuredClone(ctx.pendingRequestsRaw)});
assert.equal(notices.at(-1).level,"s");
ctx.localStorage.setItem("ig_v13_done",'["newer.review"]');
rejectWithoutWrites({...bound,pendingRequestsRaw:ctx.pendingRequestsRaw},/differs from memory/);
ctx.localStorage.removeItem("ig_v13_done");
const matching={...bound,pendingRequestsRaw:ctx.pendingRequestsRaw};
rejectWithoutWrites({...matching,pendingOpened:[]},/remove saved decision/);
rejectWithoutWrites({...matching,pendingReviewedMeta:{"pending.one":{...ctx.pendingReviewedMeta["pending.one"],decision:"accepted"}}},/same timestamp/);
rejectWithoutWrites({...matching,pendingReviewedMeta:{"pending.one":{reviewedAt:200,decision:"accepted",previousReviews:[]}}},/rewrite saved review history/);
ctx.profileHistory={"reviewed.one":{opened:3,reviewed:2,lastReviewed:101,lastDecision:"reviewed",events:[{at:101,kind:"review"}]}};
rejectWithoutWrites({...matching,profileHistory:{"reviewed.one":{...ctx.profileHistory["reviewed.one"],opened:1}}},/reduce saved profile history/);
rejectWithoutWrites({...matching,profileHistory:{"reviewed.one":{...ctx.profileHistory["reviewed.one"],events:[]}}},/rewrite saved profile events/);
const currentSeen=ctx.localStorage.getItem("igc_pending_double_check_seen_v1");
ctx.localStorage.setItem("igc_pending_double_check_seen_v1","{}");
rejectWithoutWrites({...matching,profileHistory:ctx.profileHistory},/Invalid backup decision ledger/);
ctx.localStorage.setItem("igc_pending_double_check_seen_v1",currentSeen);
// A truly absent snapshot may be restored (not a claim of current Instagram state).
ctx.pendingRequestsRaw=[];
ctx.localStorage.removeItem("ig_v47_pending_requests");
importObj({...matching,profileHistory:ctx.profileHistory,pendingRequestsRaw:[{username:"backup.one",timestamp:1}]});
assert.equal(notices.at(-1).level,"s");
assert.equal(ctx.pendingRequestsRaw[0].username,"backup.one");
console.log("PASS: manual backup rejects stale/empty Pending conflicts, durable/RAM divergence, lost attempts, same-time review rewrite, history regression and corrupt cycle without writes; absent snapshot recovery works");
