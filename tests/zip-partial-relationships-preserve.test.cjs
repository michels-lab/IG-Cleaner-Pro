"use strict";
/* GRANADA: source-real partial ZIP import atomicity; synthetic users only. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const a=html.indexOf("function zipImportScope(){"),
 b=html.indexOf("window.igcHandleZipInput=async function(file){",a);
assert(a>=0&&b>a,"Real integrated ZIP core must be available");
const logs=[],parseCalls=[],capture=[],pendingCalls=[],nodes=new Map();
const origFollowing=[{username:"prior.following"},{username:"protected.following"}];
const origFollowers=[{username:"prior.follower"}];
const ctx={console,Math,Map,Set,Array,Object,JSON,Date,Number,String,
  followingRaw:origFollowing,followersRaw:origFollowers,pendingRequestsRaw:[],
  followingMap:new Map(origFollowing.map(r=>[r.username,r])),
  followersMap:new Map(origFollowers.map(r=>[r.username,r])),
  diagData:[{old:true}],selected:new Set(["previous-selection"]),
  q:id=>{if(!nodes.has(id))nodes.set(id,{checked:false});return nodes.get(id)},
  basename:p=>String(p).split("/").pop(),
  logAction:(kind,label,details)=>logs.push({kind,label,details}),
  parseFiles:async(files,kind)=>{parseCalls.push({kind,count:files.length});
    return files.flatMap(file=>file?.rows||[])},
  igcLocalLedgerScope:()=>JSON.stringify([ctx.IGC_INSTAGRAM_PROFILES?.owner??null,ctx.IGC_INSTAGRAM_PROFILES?.active??null,ctx.IGC_INSTAGRAM_PROFILES?.generation??null]),
  igcPendingImportScope:()=>{const p=ctx.IGC_INSTAGRAM_PROFILES;if(p?.active&&p.active!=='legacy'&&!p.verified)throw Error('Cambió la cuenta o el perfil de Instagram');return ctx.igcLocalLedgerScope()},
  igcCapturePendingSnapshot:()=>({scope:ctx.igcPendingImportScope(),raw:null}),
  parseZipPending:async(items)=>{pendingCalls.push(items.length);
    if(items.some(x=>x.throwError))throw Error("Invalid pending file: protected snapshot");
    return items.some(x=>x.isPending)?5:0},
  parseZipExtras:async()=>[],
  buildRows:()=>{},setFullDateRange:()=>{},applyFilters:()=>{},
  autoCleanGarbageStates:()=>{},renderDiag:()=>{},renderFocusLab:()=>{},
  renderPendingRequests:()=>{},renderSectionRealtimePanels:()=>{},
  renderModuleDashboard:()=>{},renderProfileStats:()=>{},
  v113RefreshAll:()=>{},igcRenderPrecisionAudit:()=>{}
};
ctx.window=ctx;
ctx.igcCaptureZipRelationshipHistory=()=>capture.push("captured");
vm.createContext(ctx);vm.runInContext(html.slice(a,b),ctx,{timeout:4000});
const file=(name,rows,data,format="json")=>({entry:{name},file:{name,rows},
 payload:{format,data}});
const follow=(names)=>file("following.json",names.map(username=>({username})),
 {relationships_following:names.map(username=>({title:username}))});
const followers=(names)=>file("followers_1.json",names.map(username=>({username})),
 names.map(username=>({string_list_data:[{value:username}]})));
const same=(list,prior)=>assert.deepEqual(Array.from(list,x=>x.username),prior);
(async()=>{
 // A ZIP containing ONLY outgoing Pending must not drop saved follower/following
 // lists or manufacture their counts. No historical relationship capture.
 let out=await ctx.applyZipCore({pending_follow_requests:[{isPending:true}]}, "pending-only.zip");
 same(ctx.followingRaw,["prior.following","protected.following"]);
 same(ctx.followersRaw,["prior.follower"]);
 assert.deepEqual([out.following,out.followers,out.pending],[0,0,5]);
 assert.equal(out.preservedFollowing,true);
 assert.equal(out.preservedFollowers,true);
 assert.equal(capture.length,0);
 assert.equal(logs.at(-1).details.count,5);
 // Import Following alone: preserve existing followers and report only new rows.
 out=await ctx.applyZipCore({following:[follow(["new.one","new.two","new.three"])]}, "following-only.zip");
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 same(ctx.followersRaw,["prior.follower"]);
 assert.deepEqual([out.following,out.followers],[3,0]);
 assert.equal(out.preservedFollowers,true);
 assert.equal(ctx.followingMap.has("prior.following"),false);
 assert.equal(ctx.followersMap.has("prior.follower"),true);
 assert.equal(capture.length,1);
 // Import Followers alone: no clearing the newer Following.
 out=await ctx.applyZipCore({followers:[followers(["new.follower"])]},"followers-only.zip");
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 same(ctx.followersRaw,["new.follower"]);
 assert.deepEqual([out.following,out.followers],[0,1]);
 assert.equal(out.preservedFollowing,true);
 // One invalid follower file must reject the ENTIRE staged following+follower
 // import before modifying any list or relationship history.
 const beforeCapture=capture.length;
 await assert.rejects(()=>ctx.applyZipCore({following:[follow(["would.overwrite"])],
  followers:[file("followers_2.json",[],null,"invalid-json")]},
  "partial-invalid.zip"),/Se conservaron las listas anteriores/);
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 same(ctx.followersRaw,["new.follower"]);
 assert.equal(capture.length,beforeCapture);
 // Valid JSON with users but parser returning zero is NOT evidence of empty.
 await assert.rejects(()=>ctx.applyZipCore({
  following:[file("following.json",[],{relationships_following:[{title:"unreadable"}]})]
 },"wrong-structure.zip"),/sin usuarios verificables/);
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 // A malformed Pending source also cannot publish previously staged Following.
 await assert.rejects(()=>ctx.applyZipCore({
  following:[follow(["would.overwrite"])],pending_follow_requests:[{throwError:true}]
 },"bad-pending.zip"),/Invalid pending file/);
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 // An EXPLICIT JSON empty Followers list, unlike a missing file, is genuine
 // and may replace that one list while retaining the distinct Following list.
 out=await ctx.applyZipCore({followers:[followers([])]},"empty-followers.zip");
 same(ctx.followersRaw,[]);
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 assert.equal(out.followers,0);
 assert.equal(out.preservedFollowers,false);
 assert.equal(ctx.followersMap.size,0);
 // If only Pending is present again, the verified empty Followers remains empty.
 out=await ctx.applyZipCore({pending_follow_requests:[{isPending:true}]}, "another-pending.zip");
 same(ctx.followersRaw,[]);
 same(ctx.followingRaw,["new.one","new.two","new.three"]);
 assert.equal(capture.length,3);
 assert.equal(logs.at(-1).details.count,5);
 assert(!parseCalls.some(x=>x.count===0),"Absent list files must never invoke the parser");

 // A ZIP may take several seconds to read or parse. It must never publish
 // to whichever Instagram workspace happens to be selected at the end.
 ctx.IGC_INSTAGRAM_PROFILES={owner:"u_owner",active:"ig_first",verified:true};
 const frozen=ctx.zipImportScope(),oldParse=ctx.parseFiles,oldPendingCalls=pendingCalls.length;
 const priorFollowing=ctx.followingRaw.map(r=>r.username);
 const priorFollowers=ctx.followersRaw.map(r=>r.username);
 const priorSnapshots=capture.length;
 ctx.parseFiles=async()=>{ctx.IGC_INSTAGRAM_PROFILES.active="ig_second";
  return [{username:"wrong.account.import"}]};
 await assert.rejects(()=>ctx.applyZipCore({
  following:[follow(["wrong.account.import"])]},"slow-changed-owner.zip",frozen),
  /Cambió la cuenta o el perfil de Instagram/,
  "Switch during an awaited parse must abort before any ZIP list is published");
 same(ctx.followingRaw,priorFollowing);
 same(ctx.followersRaw,priorFollowers);
 assert.equal(pendingCalls.length,oldPendingCalls,
  "No Pending snapshot may be touched after a late owner-switch veto");
 assert.equal(capture.length,priorSnapshots);
 ctx.parseFiles=oldParse;
 ctx.IGC_INSTAGRAM_PROFILES.active="ig_first";
 const successful=await ctx.applyZipCore({
  following:[follow(["correct.workspace"])],pending_follow_requests:[{isPending:true}]
 },"same-owner.zip",frozen);
 assert.equal(successful.following,1,"Unchanged original scope may commit normally");
 same(ctx.followingRaw,["correct.workspace"]);
 const oldGeneration=ctx.IGC_INSTAGRAM_PROFILES.generation||0;
 ctx.IGC_INSTAGRAM_PROFILES.generation=oldGeneration+2;
 await assert.rejects(()=>ctx.applyZipCore({
  following:[follow(["stale.same.account"])]},"aba-workspace.zip",frozen),
  /Cambió la cuenta o el perfil de Instagram/);
 same(ctx.followingRaw,["correct.workspace"]);
 ctx.IGC_INSTAGRAM_PROFILES.owner="u_other";
 await assert.rejects(()=>ctx.applyZipCore({
  following:[follow(["never.cross-owner"])]},"different-owner.zip",frozen),
  /Cambió la cuenta o el perfil de Instagram/,
  "Changing the app login also invalidates the captured ZIP target");
 same(ctx.followingRaw,["correct.workspace"]);
 console.log("PASS: partial ZIP retains lists, and delayed import aborts on workspace/account switch without Pending or Following writes");
})().catch(error=>{console.error(error);process.exitCode=1});

;(async()=>{
 for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
  const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  const take=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,entry+" "+a);return html.slice(i,j)};
  let generation=1,files={followingInput:{files:[{name:"following.json"}]},followersInput:{files:[{name:"followers.json"}]}};
  const beforeFollowing=[{username:"old.following"}],beforeFollowers=[{username:"old.follower"}];
  let marks=0,builds=0,evals=0,nav=0;const callbacks=[];
  const c={console:{error(){},warn(){}},document:{getElementById:id=>files[id]||null,querySelectorAll:()=>[]},
    followingRaw:beforeFollowing,followersRaw:beforeFollowers,followingMap:new Map(),followersMap:new Map(),
    diagData:[{prior:true}],selected:new Set(),igcPendingImportScope:()=>String(generation),igcLocalLedgerScope:()=>String(generation),
    msg(){},buildRows(){builds++},setFullDateRange(){},applyFilters(){},autoCleanGarbageStates(){},
    showPostProcessNavPopup(){nav++},setTimeout:fn=>callbacks.push(fn),renderDiag(){},renderFocusLab(){},
    internalSnapshot:null,oldFollowersRaw:[],igcRenderPrecisionAudit(){},
    igcCompleteFollowersDiagnostics:()=>true,igcMarkLocalSnapshotsDirty(){marks++},igcEvaluateHtmlEvidence:async opts=>{assert.equal(opts.records[0].file,files.followersInput.files[0]);evals++;return {}},
    parseFiles:async(f,kind,opts)=>{opts.guard();opts.diagnostics.push({kind});return [{username:kind+".new"}]}
  };c.window=c;vm.createContext(c);
  vm.runInContext(take("let igcManualImportBusy=false;","function buildRows(){"),c);
  let initial=c.parseFiles;
  c.parseFiles=async(f,kind,opts)=>{if(kind==="followers")throw Error("unreadable second file");return initial(f,kind,opts)};
  assert.equal(await c.processFiles(),false);assert.equal(c.followingRaw,beforeFollowing);assert.equal(c.followersRaw,beforeFollowers);assert.equal(c.diagData[0].prior,true);assert.equal(marks,0);assert.equal(builds,0);
  c.parseFiles=async(f,kind,opts)=>{if(kind==="followers")generation+=2;return [{username:"stale"}]};
  assert.equal(await c.processFiles(),false);assert.equal(c.followingRaw,beforeFollowing);assert.equal(c.followersRaw,beforeFollowers);assert.equal(evals,0);
  c.parseFiles=async(f,kind,opts)=>{if(kind==="followers")files.followersInput.files=[{name:"replacement.json"}];return [{username:"stale"}]};
  assert.equal(await c.processFiles(),false);assert.equal(c.followingRaw,beforeFollowing);
  c.parseFiles=initial;c.IGC_ZIP_IMPORT={busy:true};assert.equal(await c.processFiles(),false);c.IGC_ZIP_IMPORT.busy=false;
  assert.equal(await c.processFiles(),true);assert.equal(c.followingRaw[0].username,"following.new");assert.equal(c.followersRaw[0].username,"followers.new");assert.equal(marks,1);assert.equal(builds,1);assert.equal(navsafe(),1);assert.equal(evals,1);
  function navsafe(){return nav}
  // Real shared parser, synthetic detector/extractor fixtures.
  const p={diagData:[],readFile:async f=>f,expectedCategory:x=>x,categoryMatches:(a,b)=>a===b||b==="unknown",detectPayload:f=>f.payload,
    parseDetected:(p)=>p.rows||[],dedupe:rows=>Array.from(new Map(rows.map(x=>[x.username,x])).values()),
    cleanUsername:s=>/^[a-z0-9._]{1,30}$/i.test(s)?s.toLowerCase():"",profileUrl:u=>"https://www.instagram.com/"+u+"/",
    parseTimestamp:n=>Number(n)||0,diagEntry:(f,t,p,u)=>({name:f.name,count:u.length}),
    TYPE_LABELS:{},msg(){}};p.window=p;vm.createContext(p);
  vm.runInContext(take("function igcPendingIdentity(values,urls){","function igcPendingNativeRows("),p);
  vm.runInContext(take("  function canonicalRelationshipRow(entry,source){","  window.extractPendingRequestsFromRaw="),p);
  const shard=(data,rows=[],category="followers",format="json")=>({name:"fixture.json",payload:{data,rows,category,format}});
  const strict={diagnostics:[],guard(){},strictRelationships:true};
  const good=shard([{username:"ok"}],[{username:"ok"}]);
  assert.equal((await p.parseFiles([good],"followers",strict))[0].username,"ok");
  const native=shard([{title:"",string_list_data:[{value:"ok",href:"https://www.instagram.com/ok/",timestamp:3}]}]);
  assert.equal((await p.parseFiles([native],"followers",strict))[0].timestamp,3);
  for(const invalid of [
    {title:"one",string_list_data:[{value:"two"}]},
    {string_list_data:[{value:"ok",href:"https://www.instagram.com/other/"}]},
    {string_list_data:[{value:"ok",href:"https://example.com/ok/"}]},
    {string_list_data:[{value:"ok"},{}]},
    {name:"display_only"},
    {title:"ok",string_list_data:[]}
  ])await assert.rejects(()=>p.parseFiles([shard([invalid])],"followers",strict),/Se conservaron las listas anteriores/);
  for(const bad of [shard([{}]),shard([{username:"ok"},{}],[{username:"ok"}]),shard({relationships_following:[{username:"wrong"}]},[{username:"wrong"}]),shard(null,[],"followers","invalid-json"),shard([],[{username:"fake"}],"following")])
   await assert.rejects(()=>p.parseFiles([good,bad],"followers",strict),/Se conservaron las listas anteriores/);
  assert.equal((await p.parseFiles([shard([])],"followers",strict)).length,0);assert.equal(p.diagData.length,0);
  console.log("PASS "+entry+": staged manual import, second-file error, ABA, input replacement, ZIP interlock and strict per-shard parser");
 }
 // The original ZIP wrapper accepted undefined after read failures and used
 // current globals after an account switch. Verify the real outer wrapper.
 const get=(a,b)=>{const i=html.indexOf(a,html.indexOf("function importDelta()")),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i);return html.slice(i,j)};
 let scope=0,result=false,save=0,render=0;
 const c={igcLocalLedgerScope:()=>String(scope),igcZipObservationCurrent:r=>r===scope,
  igcHandleZipInput:async()=>result,saveCurrent:async(name,source,r)=>{assert.equal(r,scope);save++},renderImportDelta(){render++},igcV125RunAudit(){},perfStatus(){},msg(){}};
 c.window=c;vm.createContext(c);vm.runInContext(get("const oldZip=window.igcHandleZipInput;","const oldManual=window.processFiles;"),c);
 assert.equal(await c.igcHandleZipInput({name:"bad.zip"}),false);result=undefined;assert.equal(await c.igcHandleZipInput({name:"bad.zip"}),false);assert.equal(save,0);assert.equal(render,0);
 result={preservedFollowing:true,preservedFollowers:true};await c.igcHandleZipInput({name:"pending.zip"});assert.equal(save,0);
 result={preservedFollowing:false,preservedFollowers:true,historyReceipt:scope};await c.igcHandleZipInput({name:"following.zip"});assert.equal(save,1);
 result={preservedFollowing:false,preservedFollowers:true,historyReceipt:-1};await c.igcHandleZipInput({name:"same-account-replaced.zip"});assert.equal(save,1);
 result.historyReceipt=scope;
 const late=c.igcHandleZipInput({name:"late.zip"});scope+=2;assert.equal(await late,false);assert.equal(save,1);
 console.log("PASS: ZIP historical receipt rejects failed, unrelated and ABA completions");
})().catch(error=>{console.error(error);process.exitCode=1});

;(async()=>{
 for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
  const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
  const take=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,entry+" "+a);return html.slice(i,j)};
  let scope=1,coverage="html_partial",ui=0;
  const c={followingRaw:[{username:"old"}],followersRaw:[{username:"present"}],
   oldFollowersRaw:[],internalSnapshot:{following:[{username:"old"}],followers:[{username:"old"},{username:"present"}]},
   compareLost:[],compareGained:[],compareStayed:[],snapLostFollowers:[],snapGainedFollowers:[],snapNewFollowing:[],snapRemovedFollowing:[],
   igcLocalLedgerScope:()=>String(scope),igcPendingImportScope:()=>String(scope),igcObservedFollowersCoverage:()=>coverage,
   msg(){},renderSnapshotInfo(){ui++},renderCompare(){ui++},applyFilters(){},document:{getElementById:()=>({})},
   parseFiles:async()=>[{username:"old"}]};c.window=c;vm.createContext(c);
  vm.runInContext(take("function igcCompleteFollowersDiagnostics(diagnostics){","function calcPriority(row){"),c);
  vm.runInContext(take("function runSnapshotComparison(){","function renderSnapshotInfo(){"),c);
  vm.runInContext(take("async function loadOldFollowersCompare(input){","function renderCompareList("),c);
  c.runSnapshotComparison();assert.equal(c.snapLostFollowers.length,0);assert.equal(c.snapshotLostSet().size,0);
  coverage="complete_or_json";c.runSnapshotComparison();assert.equal(c.snapshotLostSet().has("old"),true);
  c.followersRaw=[{username:"different"}];assert.equal(c.snapshotLostSet().size,0);
  c.runSnapshotComparison();assert(c.snapshotLostSet().size>0);scope+=2;assert.equal(c.snapshotLostSet().size,0);
  const input={files:[{}],value:"selected"};
  c.parseFiles=async()=>{scope+=2;return [{username:"foreign"}]};assert.equal(await c.loadOldFollowersCompare(input),false);assert.equal(c.oldFollowersRaw.length,0);
  c.parseFiles=async()=>[{username:"old"}];assert.equal(await c.loadOldFollowersCompare(input),true);assert.equal(c.compareLost.length,1);
  coverage="html_partial";c.runFollowersComparison();assert.equal(c.compareLost.length,0);assert.equal(c.snapshotLostSet().size,0);
  console.log("PASS "+entry+": historical comparison coverage, stale projections, and delayed old-followers import");
 }
})().catch(error=>{console.error(error);process.exitCode=1});

;(function(){
 // Source-real legacy Desktop ZIP history is not a second authority.
 const take=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 let generation=1,account="ig_fixture_a",coverage="complete_or_json",raw=null,deny=false,opened=0;
 const c={console,Date,JSON,Map,Set,Intl,lastZipRelationSnapshot:null,zipRelationDelta:null,
  followingRaw:[{username:"old"}],followersRaw:[{username:"old"}],pendingRequestsRaw:[{username:"old.pending"}],
  LS_LAST_ZIP_RELATIONS:"fixture",localStorage:{getItem:()=>raw},
  igcLocalLedgerScope:()=>JSON.stringify(["u_fixture_9",account,generation]),
  igcFollowersEvidence:()=>coverage,igcFollowersComplete:v=>v==="complete_or_json"||v==="html",
  igcCommitLedgerPlan:(entries,scope)=>{assert.equal(scope,c.igcLocalLedgerScope());assert.equal(entries[0].expected,raw);if(deny)return false;raw=entries[0].raw;return true},
  H:{importDelta:null},document:{getElementById:()=>({style:{},innerHTML:""})},ensurePanels(){},e:s=>String(s),
  compareLabels:{},showList(){opened++},igcReviewChangeInfo:()=>({changed:false})};
 c.window=c;vm.createContext(c);
 vm.runInContext(take("function igcZipObservationCurrent(","function igcRelationEvidence("),c);
 vm.runInContext(take("function igcCaptureZipRelationshipHistory(","window.igcCaptureZipRelationshipHistory="),c);
 vm.runInContext(take("function importDelta(){","// Keep profile/audit/snapshot UI fresh"),c);
 vm.runInContext(take("function igcIsNewChange(","function igcBatchQuality("),c);
 const capture=(options={})=>c.igcCaptureZipRelationshipHistory("fixture.zip",{scope:c.igcLocalLedgerScope(),
  following:c.followingRaw,followers:c.followersRaw,pending:c.pendingRequestsRaw,coverage,
  followingComplete:true,followersImported:true,pendingComplete:true,...options});
 assert.equal(capture(),null);
 c.followersRaw=[];coverage="html_partial";
 assert(capture());let d=c.importDelta();
 assert.equal(d.followersLost,null);assert.equal(d.noBackAdded,null);assert.equal(d.mutualsLost,null);
 assert.equal(c.igcZipChangeInfo({username:"old",htmlUnknown:false}).changed,false);
 assert.equal(c.igcIsNewChange({username:"old",htmlUnknown:false}),false);
 assert.equal(d.pendingResolved.length,0);c.renderImportDelta();assert.equal(c.igcV125ShowImportDelta("followersLost"),false);
 // An incomplete prior baseline cannot certify a gain either.
 c.followersRaw=[{username:"old"}];coverage="complete_or_json";capture();
 assert.equal(c.importDelta().followersGained,null);
 c.followersRaw=[];c.pendingRequestsRaw=[];capture();d=c.importDelta();
 assert.deepEqual(Array.from(d.followersLost),["old"]);assert.deepEqual(Array.from(d.noBackAdded),["old"]);
 assert.deepEqual(Array.from(d.pendingResolved),["old.pending"]);
 assert.equal(c.igcIsNewChange({username:"old",htmlUnknown:false}),true);
 c.renderImportDelta();assert.equal(c.igcV125ShowImportDelta("followersLost"),true);assert.equal(opened,1);
 // A delayed card and same-account A-B-A are not usable evidence.
 account="ig_fixture_b";generation++;assert.equal(c.importDelta(),null);assert.equal(c.igcV125ShowImportDelta("followersLost"),false);
 account="ig_fixture_a";generation++;assert.equal(c.importDelta(),null);assert.equal(c.igcIsNewChange({username:"old"}),false);
 capture();c.followersRaw=[{username:"new"}];assert.equal(c.importDelta(),null);
 // Missing lists are not fresh observations and denied storage cannot rotate.
 capture({followingComplete:false,followersImported:false,pendingComplete:false});
 assert.equal(c.importDelta().followingRemoved,null);assert.equal(c.importDelta().pendingAdded,null);
 const previous=raw;deny=true;c.followersRaw=[];assert.equal(capture(),null);assert.equal(raw,previous);
 assert.equal(c.importDelta(),null);deny=false;
 // Old unscoped JSON remains readable but does not prove any comparison.
 c.lastZipRelationSnapshot={following:[{username:"old"}],followers:[],pending:[],savedAt:"2025-01-01T00:00:00Z"};raw=JSON.stringify(c.lastZipRelationSnapshot);
 assert.equal(capture(),null);assert.equal(c.importDelta(),null);
 // Snapshot picker derives displayed counts from arrays, not optional metadata.
 assert(!html.includes("s.counts?.following??names(s.following).length"));
 assert(!html.includes("s.counts?.followers??names(s.followers).length"));
 console.log("PASS Desktop: scoped ZIP projection, partial old/current evidence, stale cards, Pending source, denied storage, and legacy baselines");
})()

;(function(){
 const take=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 let generation=1,coverage="complete_or_json";
 const c={console,Date,JSON,Map,Set,Intl,V:"fixture",followingRaw:[],followersRaw:[],pendingRequestsRaw:[],
  igcLocalLedgerScope:()=>JSON.stringify(["u_fixture_9","ig_fixture_a",generation]),
  igcFollowersEvidence:()=>coverage,igcFollowersComplete:v=>v==="complete_or_json"||v==="html",
  relationSignature:()=>"fixture",compact:rows=>rows.map(x=>[x.username,x.timestamp||0]),hashSeed:(h,x)=>h};
 vm.createContext(c);
 vm.runInContext(take("function igcZipObservationCurrent(","function igcRelationEvidence("),c);
 vm.runInContext(take("function snapshotCoverage(","function openDb(){"),c);
 vm.runInContext(take("function snapshotComparisonPresentation(","let snapshotComparisonEpoch="),c);
 const receipt=()=>({scope:c.igcLocalLedgerScope(),following:c.followingRaw,followers:c.followersRaw,pending:c.pendingRequestsRaw,
  followingComplete:true,followersImported:true,pendingComplete:true,coverage});
 // Normal dashboard reload must not fabricate a new Pending observation
 // when durable rows are byte-equivalent to the imported list.
 const storage=new Map();
 Object.assign(c,{LS_PENDING_REQUESTS:"pending",LS_PENDING_OPENED:"opened",LS_PENDING_REVIEW_META:"review",
  LS_PENDING_SNOOZE:"snooze",localStorage:{getItem:k=>storage.get(k)??null},loadSet:()=>new Set(),
  clearExpiredPendingSnoozes(){},renderLastActionClock(){},loadDailyGoal(){},renderGoalPanel(){},
  renderPacePanel(){},renderSafetyPanel(){},renderDailySummary(){}});
 vm.runInContext(take("function loadPendingState(","function savePendingRequests("),c);
 vm.runInContext(take("function renderAdvancedDashboard(){","function reviewedTodayStillPending("),c);
 c.pendingRequestsRaw=[{username:"pending.fixture",timestamp:1,href:"https://www.instagram.com/pending.fixture/"}];
 storage.set("pending",JSON.stringify(c.pendingRequestsRaw));
 const observed=receipt();
 c.renderAdvancedDashboard();
 assert.equal(c.pendingRequestsRaw,observed.pending,"Unchanged persisted Pending must not invalidate ZIP receipt");
 assert.equal(c.igcZipObservationCurrent(observed),true);
 assert.deepEqual(Array.from(c.currentSnapshot("full.zip","zip",observed).pending,r=>Array.from(r)),[["pending.fixture",1]]);
 storage.set("pending",JSON.stringify([{username:"different.fixture",timestamp:2}]));
 c.renderAdvancedDashboard();
 assert.equal(c.igcZipObservationCurrent(observed),false,"Real durable list change must still fence old observation");
 assert.throws(()=>c.currentSnapshot("stale.zip","zip",observed),/observation changed/);
 c.pendingRequestsRaw=[];
 const all=c.currentSnapshot("empty.zip","zip",receipt());assert.equal(c.snapshotHasObservation(all),true);
 assert.equal(all.listCoverage.following,true);assert.equal(all.listCoverage.followers,true);assert.equal(all.listCoverage.pending,true);
 const partial=c.currentSnapshot("following-only.zip","zip",{...receipt(),followersImported:false,pendingComplete:false});
 assert.equal(partial.followersEvidence,"unknown");assert.equal(partial.listCoverage.pending,false);
 let p=c.snapshotComparisonPresentation(all,partial);
 assert.equal(p.known.followingRemoved,true);assert.equal(p.known.followersLost,false);assert.equal(p.known.pendingResolved,false);assert.equal(p.known.noBackAdded,false);
 p=c.snapshotComparisonPresentation(all,all);assert(Object.values(p.known).every(Boolean));
 const old={followersEvidence:"complete_or_json"};
 p=c.snapshotComparisonPresentation(old,all);assert.equal(p.known.followersLost,true);assert.equal(p.known.followingRemoved,false);
 const stale=receipt();c.followersRaw=[{username:"replacement"}];assert.throws(()=>c.currentSnapshot("stale.zip","zip",stale),/observation changed/);
 const changed=receipt();coverage="html_partial";assert.throws(()=>c.currentSnapshot("stale.zip","zip",changed),/observation changed/);
 const aba=receipt();generation+=2;assert.throws(()=>c.currentSnapshot("aba.zip","zip",aba),/observation changed/);
 const legacy={accountScope:'["u_foreign_9","ig_fixture_b"]',followers:[],following:[],pending:[]};
 assert.equal(c.legacySnapshot(legacy),null);
 console.log("PASS Desktop: exact ZIP-to-snapshot receipt, verified empty observations, retained lists, per-list history comparability and foreign legacy baseline");
})()
