'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const match=source.match(/<script id="igc-profile-counts-ui">([\s\S]*?)<\/script>/);
assert(match,'Profile Counts script missing from canonical Desktop source');
new vm.Script(match[1],{filename:'igc-profile-counts-ui.js'});
assert(source.includes('id="igcProfileCountsPanel"'),'Automations must expose Profile Counts results');
assert(source.includes('id="igcCountsImport"'),'Import control missing');
assert(source.includes('id="igcCountsRobotActions"'),'Direct browser robot controls missing');
assert(source.includes('onclick="igcCountsRobotReaudit()"'),'Oldest-first robot button missing from Automations');
assert(source.includes('onclick="igcCountsRobotSyncHistory()"'),'Windows dated history sync missing from Automations');
const automationStart=source.indexOf('id="page-automations"');
const insightsStart=source.indexOf('id="page-profileStats"');
const robotStart=source.indexOf('id="igcCountsRobotBridge"');
const countsStart=source.indexOf('id="igcCountsRows"');
assert(automationStart>=0 && automationStart<robotStart && robotStart<insightsStart,
 'Every robot, including Profile Counts, must live within Automations');
assert(robotStart<countsStart && countsStart<insightsStart &&
 source.indexOf('id="igcProfileCountsPanel"',insightsStart)===-1 &&
 source.indexOf('id="igcCountsRobotBridge"',insightsStart)===-1,
 'All Profile Counts controls, rows and exports must be in Automations; Insights is analytics only');


(async ()=>{
 const store=new Map(),summary=[],elements={
  igcCountsRows:{innerHTML:''},
  igcCountsSummary:{replaceChildren(){summary.length=0},appendChild(e){summary.push(e.textContent)}},
  igcCountsFootnote:{textContent:'',style:{}},
  igcCountsHistoryUser:{value:'public.user'},
  igcCountsHistoryView:{textContent:'',style:{}},
  igcCountsQuery:{value:''},
  igcCountsFilter:{value:'all'}
 };
 let clicked=0;const identity={owner:'owner_A',active:'ig_A'};
 const ctx={window:{
   localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,v)},
   IGC_INSTAGRAM_PROFILES:identity,
   location:{hash:''},
 },document:{
  readyState:'loading',addEventListener(){},
  getElementById:id=>elements[id]||null,
  createElement:()=>({textContent:'',style:{},click(){clicked++},remove(){}}),
  body:{appendChild(){}}
 },followingRaw:[{username:'public.user'},{username:'second.user'}],
  URL:{createObjectURL:()=> 'blob:fixture',revokeObjectURL(){}},
  Blob:class {constructor(){}},setTimeout(){},setInterval(){},Date,Number,Array,Set,Map,JSON,Math,
  encodeURIComponent,String,Error
 };
 vm.createContext(ctx);vm.runInContext(match[1],ctx);
 ctx.window.igcCountsRender();
 assert(summary.some(s=>s.includes('2 profiles')),'Render should read Following from active workspace');
 assert.match(elements.igcCountsRows.innerHTML,/public\.user/);
 // A large Following/Followers dataset must not be clipped by the visual page size.
 const smallImport=ctx.followingRaw;
 ctx.followingRaw=Array.from({length:50003},(_,i)=>({username:'large'+String(i).padStart(6,'0')}));
 ctx.window.igcCountsSetPage(0,true);
 assert(summary.some(t=>t.includes('50003 profiles')),
  'Insights must include the entire 50k+ dataset, not just the visible page');
 assert.match(elements.igcCountsRows.innerHTML,/large000000/);
 ctx.window.igcCountsSetPage(1);
 assert.match(elements.igcCountsRows.innerHTML,/large000250/,
  'Results beyond the first 250 rows must be available by pagination');
 ctx.followingRaw=smallImport;
 ctx.window.igcCountsSetPage(0,true);

 ctx.window.igcCountsExportQueue();
 assert.equal(clicked,1,'Export should trigger actual browser download');
 const csv='username,followers,following,checked_at,source,status,approximate\n'+
  'public.user,1234,222,2026-10-11T12:00:00+00:00,instagram_visible_profile_browser,ok,false\n'+
  'unrelated,999,999,2026-10-11T12:00:00+00:00,fixture,ok,false\n'+
  'second.user,,,2026-10-11T12:00:00+00:00,instagram_visible_profile_browser,unavailable,false\n';
 const input={files:[{text:async()=>csv}],value:'attached'};
 await ctx.window.igcCountsImportFile(input);
 assert.equal(input.value,'');
 assert.match(elements.igcCountsRows.innerHTML,/1,234/, 'Import must render counts: '+elements.igcCountsFootnote.textContent+' keys='+JSON.stringify(Array.from(store.keys())));
 assert(summary.some(s=>s.includes('1 with data')));
 const onlyKey=Array.from(store.keys()).find(k=>k.startsWith('igc_profile_counts_v1__'));
 assert(onlyKey.includes('owner_A')&&onlyKey.includes('ig_A'));
 const saved=JSON.parse(store.get(onlyKey));
 assert.equal(saved.records['public.user'].followers,'1234');
 assert.equal(saved.records['unrelated'],undefined,'Do not import profiles outside active Following');
 const initialHistoryKey=Array.from(store.keys()).find(k=>k.startsWith('igc_profile_counts_history_fallback_v1__'));
 assert(initialHistoryKey,'Imported measurements need an independent historical archive');
 assert.equal(JSON.parse(store.get(initialHistoryKey)).length,1);
 // A second audit CSV can contain older and newer rows. All persist.
 const timelineCsv='username,followers,following,checked_at,source,status,approximate\n'+
  'public.user,900,123,2026-01-01T09:00:00Z,chrome-extension,ok,false\n'+
  'public.user,1400,250,2026-10-14T09:00:00Z,chrome-extension,ok,false\n'+
  'unrelated,900,900,2026-10-15T09:00:00Z,chrome-extension,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>timelineCsv}],value:'history'});
 const afterHistory=JSON.parse(store.get(onlyKey));
 const sameInstantHeader='username,followers,following,checked_at,source,status,approximate\n';
 const sameInstantA='public.user,1600,250,2026-10-16T09:00:00Z,fixture,ok,false\n';
 const sameInstantB='public.user,1700,250,2026-10-16T09:00:00Z,fixture,ok,false\n';
 const beforeTie=JSON.stringify([...store.entries()]);
 for(const body of [sameInstantA+sameInstantB,sameInstantB+sameInstantA]){
  await ctx.window.igcCountsImportFile({files:[{text:async()=>sameInstantHeader+body}],value:'tie'});
  assert.equal(JSON.stringify([...store.entries()]),beforeTie,'Contradictory latest CSV must not mutate either ledger in either order');
  assert.match(elements.igcCountsFootnote.textContent,/conflicting latest/i);
 }
 const againstCurrent='public.user,9999,250,2026-10-14T09:00:00Z,chrome-extension,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>sameInstantHeader+againstCurrent}],value:'current tie'});
 assert.equal(JSON.stringify([...store.entries()]),beforeTie,'A conflicting observation at the current latest instant must not be archived silently');
 assert.equal(afterHistory.records['public.user'].followers,'1400','Newest count must win');
 const archived=JSON.parse(store.get(initialHistoryKey));
 assert.equal(archived.filter(row=>row.username==='public.user').length,3,
  'First and two re-audit measurements must all survive');
 await ctx.window.igcCountsViewHistory();
 assert.match(elements.igcCountsHistoryView.textContent,/3 saved measurements/);
 assert.match(elements.igcCountsHistoryView.textContent,/Δ followers 166/);
 await ctx.window.igcCountsExportHistory();
 assert.equal(clicked,2,'Full dated history must be exportable in Automations');
 const failedRecheck='username,followers,following,checked_at,source,status,approximate\n'+
   'public.user,,,2026-10-15T20:00:00Z,windows,error,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>failedRecheck}],value:'failed'});
 assert.equal(JSON.parse(store.get(onlyKey)).records['public.user'].followers,'1400',
  'A failed second audit must never erase the last verified count');
 assert.equal(JSON.parse(store.get(initialHistoryKey)).length,3,
  'A failed attempt must not invent or erase valid dated readings');
 identity.active='ig_B';
 ctx.window.igcCountsRender();
 assert(summary.some(s=>s.includes('0 with data')),'Sibling Instagram must not inherit counts');
 identity.active='ig_A';identity.owner='owner_B';
 ctx.window.igcCountsRender();
 assert(summary.some(s=>s.includes('0 with data')),'Different app login must not inherit counts');

 // Pin deferred CSV before first await, including A-B-A.
 identity.owner='owner_A';identity.active='ig_A';identity.generation=10;
 const beforeLate=JSON.stringify([...store.entries()]);
 let releaseFile;
 const late=ctx.window.igcCountsImportFile({files:[{text:()=>new Promise(resolve=>releaseFile=resolve)}],value:'late'});
 identity.active='ig_B';identity.generation++;
 elements.igcCountsFootnote.textContent='New workspace status';
 ctx.window.IGC_COUNTS_STORAGE_ERROR='Current workspace diagnostic';
 releaseFile(csv);await late;
 assert.equal(elements.igcCountsFootnote.textContent,'New workspace status','Late CSV error cannot overwrite current workspace');
 assert.equal(ctx.window.IGC_COUNTS_STORAGE_ERROR,'Current workspace diagnostic','Late error must not publish a foreign diagnostic');
 assert.equal(JSON.stringify([...store.entries()]),beforeLate,'A delayed CSV cannot write to B');
 identity.active='ig_A';identity.generation++;
 let releaseAba;
 const lateAba=ctx.window.igcCountsImportFile({files:[{text:()=>new Promise(resolve=>releaseAba=resolve)}],value:'aba'});
 identity.active='ig_B';identity.generation++;identity.active='ig_A';identity.generation++;
 elements.igcCountsFootnote.textContent='Renewed workspace status';
 releaseAba(csv);await lateAba;
 assert.equal(elements.igcCountsFootnote.textContent,'Renewed workspace status','A-B-A import error cannot replace renewed workspace status');
 assert.equal(JSON.stringify([...store.entries()]),beforeLate,'A-B-A delayed CSV cannot write to renewed A');
 const altered='username,followers,following,checked_at,source,status,approximate\npublic.user,1234,222,2026-10-11T12:00:00+00:00,contradictory,ok,true\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>altered}],value:'altered'});
 assert.equal(JSON.stringify([...store.entries()]),beforeLate,'Conflicting dated provenance preserved');
 // Simulate a stale no-IndexedDB writer and a disjoint external record.
 const external=JSON.parse(store.get(onlyKey));
 external.records['public.user']={username:'public.user',followers:'1800',following:'300',checked_at:'2026-11-01T00:00:00Z',source:'external',status:'ok',approximate:false};
 external.records['third.user']={username:'third.user',followers:'12',following:'4',checked_at:'2026-11-01T00:00:00Z',source:'external',status:'ok',approximate:false};
 store.set(onlyKey,JSON.stringify(external));
 const staleCsv='username,followers,following,checked_at,source,status,approximate\npublic.user,1600,280,2026-10-20T00:00:00Z,fixture,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>staleCsv}],value:'stale'});
 assert.equal(JSON.parse(store.get(onlyKey)).records['public.user'].followers,'1800','Fallback CAS rejects stale latest');
 await ctx.window.igcCountsImportFile({files:[{text:async()=>staleCsv}],value:'retry'});
 assert.equal(ctx.window.igcCountsGetRecord('public.user').followers,'1800','Retry hydrates concurrent latest');
 assert.equal(JSON.parse(store.get(onlyKey)).records['third.user'].followers,'12','Unrelated evidence preserved');
 // Explicit refresh must consult storage, not the resolved startup promise.
 const latestExternal=JSON.parse(store.get(onlyKey));
 latestExternal.records['public.user']={...latestExternal.records['public.user'],followers:'1900',checked_at:'2026-11-02T00:00:00Z'};
 store.set(onlyKey,JSON.stringify(latestExternal));
 await ctx.window.igcCountsRefresh();
 assert.equal(ctx.window.igcCountsGetRecord('public.user').followers,'1900','Refresh loads durable latest without a page restart');
 // An export initiated in A cannot create a writable file after A-B-A.
 let enteredPicker,resolvePicker,writable=0;
 const pickerEntered=new Promise(resolve=>enteredPicker=resolve);
 ctx.window.showSaveFilePicker=()=>{enteredPicker();return new Promise(resolve=>resolvePicker=resolve)};
 const pendingExport=ctx.window.igcCountsExportResults();await pickerEntered;
 identity.active='ig_B';identity.generation++;identity.active='ig_A';identity.generation++;
 resolvePicker({async createWritable(){writable++;return {async write(){},async close(){},async abort(){}}}});
 await pendingExport;
 assert.equal(writable,0,'A-B-A export cannot open a stale writable stream');
 delete ctx.window.showSaveFilePicker;
 // Malformed legacy latest data cannot become an empty writable dataset.
 const savedBeforeCorrupt=store.get(onlyKey),archiveBeforeCorrupt=store.get(initialHistoryKey);
 store.set(onlyKey,'{broken legacy bytes');
 await ctx.window.igcCountsRefresh();
 await ctx.window.igcCountsImportFile({files:[{text:async()=>csv}],value:'corrupt'});
 assert.equal(store.get(onlyKey),'{broken legacy bytes','Malformed legacy bytes remain untouched');
 assert.equal(store.get(initialHistoryKey),archiveBeforeCorrupt,'Malformed latest cannot admit new history');
 assert.match(elements.igcCountsFootnote.textContent,/storage failed/i);
 store.set(onlyKey,savedBeforeCorrupt);await ctx.window.igcCountsRefresh();
 // A later failed attempt must not hide an older first successful measurement.
 const firstFailure='username,followers,following,checked_at,source,status,approximate\nsecond.user,,,2026-12-01T00:00:00Z,fixture,error,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>firstFailure}],value:'failed'});
 const firstSuccess='username,followers,following,checked_at,source,status,approximate\nsecond.user,25,4,2026-11-01T00:00:00Z,fixture,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>firstSuccess}],value:'verified'});
 assert.equal(ctx.window.igcCountsGetRecord('second.user').followers,'25','Older successful evidence outranks a later failed attempt');
 const beforeInvalid=JSON.stringify([...store.entries()]);
 const invalidDates='username,followers,following,checked_at,source,status,approximate\npublic.user,9999,5,2026-12-09T12:00:00,fixture,ok,false\npublic.user,9998,5,2026-11-31T12:00:00Z,fixture,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>invalidDates}],value:'invalid'});
 assert.equal(JSON.stringify([...store.entries()]),beforeInvalid,'Timezone-free or impossible dates must not enter the recoverable ledger');
 // Conflicting latest vs dated provenance must not be silently hidden in a CSV.
 const conflictDoc=JSON.parse(store.get(onlyKey)),rawBeforeConflict=store.get(onlyKey);
 conflictDoc.records['public.user']={...JSON.parse(store.get(initialHistoryKey)).find(x=>x.followers==='1400'),source:'conflict'};
 delete conflictDoc.records['public.user'].scope;delete conflictDoc.records['public.user'].id;delete conflictDoc.records['public.user'].profile;
 store.set(onlyKey,JSON.stringify(conflictDoc));
 await ctx.window.igcCountsRefresh();
 const beforeExport=clicked;
 await ctx.window.igcCountsExportHistory();
 assert.equal(clicked,beforeExport,'Contradictory history may not be exported as complete');
 assert.match(elements.igcCountsFootnote.textContent,/conflicting dated measurement/i);
 store.set(onlyKey,rawBeforeConflict);await ctx.window.igcCountsRefresh();
 // Native Python writes microsecond timestamps, including different
 // observations within one JavaScript millisecond.
 const micro='username,followers,following,checked_at,source,status,approximate\nsecond.user,32,4,2026-11-03T00:00:00.123101Z,fixture,ok,false\nsecond.user,33,4,2026-11-03T00:00:00.123999Z,fixture,ok,false\nsecond.user,31,4,2026-11-03T00:00:00.123001Z,fixture,ok,false\n';
 await ctx.window.igcCountsImportFile({files:[{text:async()=>micro}],value:'micro'});
 assert.equal(ctx.window.igcCountsGetRecord('second.user').followers,'33','Microsecond precision selects actual latest');
 assert.equal(JSON.parse(store.get(initialHistoryKey)).filter(row=>row.username==='second.user'&&row.checked_at.includes('.123')).length,3,'Distinct sub-millisecond measurements preserved');
 // Simulate the actual local control protocol, including account-scoped sync.
 const bridgeStore=new Map([['igc_robot_pacing_v1__owner_A__ig_A',JSON.stringify({max_per_window:200,window_minutes:5,min_delay_seconds:5,pause_every:10,pause_minutes:2})]]),requests=[];
 let staged=null;
 const robotElements={
  igcCountsRows:{innerHTML:''},
  igcCountsSummary:{replaceChildren(){},appendChild(){}},
  igcCountsFootnote:{textContent:'',style:{}},
  igcCountsQuery:{value:''},igcCountsFilter:{value:'all'},
  igcCountsRobotStatus:{textContent:'',style:{}},
  igcCountsRobotProgress:{value:0},
  igcCountsRobotActions:{style:{display:'none'}},
  igcCountsManualCSV:{style:{display:'none'}},
  igcCountsManualHelp:{style:{display:'none'}},
  igcCountsAuthFallback:{style:{display:'none'}},
  igcCountsRobotMax:{value:'8000',defaultValue:'8000'},
  igcCountsRobotWindow:{value:'20',defaultValue:'20'},
  igcCountsRobotGap:{value:'6',defaultValue:'6'},
  igcCountsRobotRestEvery:{value:'80',defaultValue:'80'},
  igcCountsRobotRestMinutes:{value:'6',defaultValue:'6'},
  igcCountsRobotPaceNote:{textContent:'',style:{}},
  igcCountsMetricAnalyzed:{textContent:''},igcCountsMetricSuccess:{textContent:''},
  igcCountsMetricPending:{textContent:''},igcCountsMetricErrors:{textContent:''},
  igcCountsMetricUnavailable:{textContent:''},igcCountsMetricRemaining:{textContent:''},
  igcCountsRobotCurrent:{textContent:''},igcCountsRobotPercent:{textContent:''},
  igcCountsPause:{disabled:false},igcCountsResume:{disabled:false}
 };
 const bridgeIdentity={owner:'owner_A',active:'ig_A'};
 let statusOverride=null,responseOverride=null;
 const mockFetch=async(url,options)=>{
  requests.push({url,options});
  assert.match(url,/^http:\/\/127\.0\.0\.1:32111\/api\//);
  assert.equal(options.headers['X-IGC-Bridge-Token'],'0123456789abcdefghijklmnop');
  const action=url.split('/').pop();
  let value={};
  if(action==='init' && url.endsWith('/queue/init')){
   const b=JSON.parse(options.body);
   staged={owner:b.owner,account:b.account,total:b.total,transfer:'fixture-token',usernames:[]};
   value={transfer:staged.transfer,total:staged.total,received:0};
  } else if(action==='append' && url.endsWith('/queue/append')){
   const b=JSON.parse(options.body);
   assert.equal(b.owner,staged.owner);
   assert.equal(b.account,staged.account);
   assert.equal(b.transfer,staged.transfer);
   assert.equal(b.offset,staged.usernames.length);
   staged.usernames.push(...b.usernames);
   value={received:staged.usernames.length,total:staged.total};
  } else if(action==='start'){
   value={status:'starting',message:'Starting',total:1,progress:0};
  } else if(action==='auto'){
   value={status:'starting',message:'Auto-detecting Instagram login',total:0,progress:0};
  } else if(action==='following'){
   value={handle:'account.owner',complete:true,usernames:['public.user']};
  } else if(action==='load'){
   value={status:'idle',message:'Saved rows loaded',owner:'owner_A',account:'ig_A',total:1,progress:1};
  } else if(action==='status'){
   value=statusOverride||{status:'complete',message:'Done',owner:'owner_A',account:'ig_A',job_id:'job_A_1',queue_source:'imported',total:1,progress:1,max_per_window:200,window_minutes:5,min_delay_seconds:5,pause_every:10,pause_minutes:2};
  } else if(url.includes('/api/history?')){
    value={rows:[{username:'public.user',followers:'2222',following:'123',
      checked_at:'2026-05-10T10:00:00Z',status:'ok',source:'windows',approximate:'false'}],
      next_offset:null};
   } else if(action==='results'){
   value={rows:[
    {username:'public.user',followers:'3456',following:'789',status:'ok',
     checked_at:'2026-10-12T01:00:00+00:00',approximate:'false'},
    {username:'outside',followers:'999',following:'999',status:'ok',
     checked_at:'2026-10-12T01:00:00+00:00',approximate:'false'}
   ]};
  }
  if(['start','auto','load','continue'].includes(action))value={...value,owner:'owner_A',account:'ig_A',job_id:'job_A_1'};
  if(action==='status')value={job_id:'job_A_1',...value};
  if(['following','results'].includes(action)||url.includes('/api/history?'))value={...value,owner:'owner_A',account:'ig_A',job_id:'job_A_1'};
  if(responseOverride)value=await responseOverride(action,value)||value;
  return {ok:true,json:async()=>value};
 };
 const bridgeCtx={
  window:{localStorage:{getItem:k=>bridgeStore.get(k)||null,setItem:(k,v)=>bridgeStore.set(k,v)},
   IGC_INSTAGRAM_PROFILES:bridgeIdentity,
   location:{hash:'#igc-robot=32111.0123456789abcdefghijklmnop'}},
  document:{readyState:'loading',addEventListener(){},hidden:false,
   getElementById:id=>robotElements[id]||null,
   createElement:()=>({textContent:'',style:{}})},
  followingRaw:[{username:'public.user'}],fetch:mockFetch,setInterval(){},setTimeout(){},
  Date,Number,Array,Set,Map,JSON,Math,String,Error,encodeURIComponent
 };
 vm.createContext(bridgeCtx);vm.runInContext(match[1],bridgeCtx);
 assert.equal(robotElements.igcCountsRobotActions.style.display,'flex','Pacing, pause and resume must be visible');
 assert.equal(robotElements.igcCountsManualCSV.style.display,'flex',
  'Manual import/export must be visible even when Windows bot is connected');
 assert.equal(robotElements.igcCountsManualHelp.style.display,'block',
  'Manual recovery instructions must remain visible while the bot is connected');
 assert.match(source,/id="igcCountsAuthFallback"/);
 assert.match(source,/Review Pending manually/);
 assert.match(source,/Review Following manually/);
 assert.match(source,/onclick="showPage\('pendingRequests'\)"/);
 assert.match(source,/onclick="showPage\('list'\)"/);
 assert.match(source,/id="igcCountsResume"/,'Explicit Resume button should be visible');
 await bridgeCtx.window.igcCountsRobotConnect();
 const auto=requests.find(r=>r.url.endsWith('/auto'));
 assert(auto,'Automatic detection must begin without any Start click');
 assert.equal(JSON.parse(auto.options.body).account,'ig_A');
 assert.deepEqual(JSON.parse(auto.options.body).usernames,[]);
 assert.equal(JSON.parse(auto.options.body).use_staged_import,true);
 assert.equal(JSON.parse(auto.options.body).transfer,staged.transfer);
 assert.deepEqual(staged.usernames,['public.user']);
 assert.equal(JSON.parse(auto.options.body).discover_following,false);
 await bridgeCtx.window.igcCountsRobotDiscover();
 const optional=requests.filter(r=>r.url.endsWith('/auto')).at(-1);
 assert.equal(JSON.parse(optional.options.body).discover_following,true,'Following refresh must require an explicit owner click');
 assert.deepEqual(JSON.parse(optional.options.body).usernames,[]);
 await bridgeCtx.window.igcCountsRobotReaudit();
 const secondAudit=requests.filter(r=>r.url.endsWith('/auto')).at(-1);
 assert.equal(JSON.parse(secondAudit.options.body).audit_mode,'oldest_first',
  'Read-only re-audit requires explicit action');
 assert.equal(JSON.parse(secondAudit.options.body).use_staged_import,true,
  'Re-audit uses imported Following without browser re-discovery');
 // Each await in queue preparation is a generation boundary, not merely
 // an owner/account string check. Do not send a stale start after A-B-A.
 for(const boundary of ['status','init','append']){
  let entered,release;
  const waiting=new Promise(resolve=>entered=resolve);
  responseOverride=async(action,value)=>{
   if(action!==boundary)return value;
   entered();return new Promise(resolve=>release=()=>resolve(value));
  };
  const sentBefore=requests.filter(r=>r.url.endsWith('/auto')).length;
  const pending=bridgeCtx.window.igcCountsRobotConnect();
  await waiting;
  bridgeIdentity.active='ig_B';bridgeIdentity.generation=(bridgeIdentity.generation||0)+1;
  bridgeIdentity.active='ig_A';bridgeIdentity.generation++;
  robotElements.igcCountsRobotStatus.textContent='Current workspace';
  release();await pending;
  assert.equal(requests.filter(r=>r.url.endsWith('/auto')).length,sentBefore,'Stale '+boundary+' must not start a robot');
  assert.equal(robotElements.igcCountsRobotStatus.textContent,'Current workspace','Stale '+boundary+' must not change current status');
 }
 responseOverride=null;
 // Same identity in a renewed generation may still issue an explicit command.
 await bridgeCtx.window.igcCountsRobotConnect();
 assert.match(robotElements.igcCountsRobotStatus.textContent,/Opening Instagram/);
 await bridgeCtx.window.igcCountsRobotSyncHistory();
 assert(requests.some(r=>r.url.includes('/api/history?offset=0&size=1000')),
  'Paginated token-protected local history retrieval expected');
 const firstSync=JSON.stringify([...bridgeStore.entries()]);
 let duplicateWrites=0,recoveryHints=0;
 const originalSet=bridgeCtx.window.localStorage.setItem;
 bridgeCtx.window.localStorage.setItem=(k,v)=>{duplicateWrites++;originalSet(k,v)};
 bridgeCtx.window.igcScheduleWindowsRecovery=()=>recoveryHints++;
 await bridgeCtx.window.igcCountsRobotSyncHistory();
 assert.equal(JSON.stringify([...bridgeStore.entries()]),firstSync,'Repeated sync must leave durable bytes unchanged');
 assert.equal(duplicateWrites,0,'Duplicate history must not rewrite storage');
 assert.equal(recoveryHints,0,'Duplicate history must not trigger a recovery capture');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/0 newly archived/);
 bridgeCtx.window.localStorage.setItem=originalSet;
 const afterSync=Array.from(bridgeStore.entries()).filter(([k])=>
  k.startsWith('igc_profile_counts_history_fallback_v1__'));
 assert(afterSync.some(([,v])=>JSON.parse(v).some(row=>row.followers==='2222')),
  'Windows dated measurement must be archived in the active Instagram workspace');
 await bridgeCtx.window.igcCountsRobotStart();
 const start=requests.find(r=>r.url.endsWith('/start'));
 assert(start,'Direct Start must submit a localhost POST');
 assert.equal(start.options.method,'POST');
 const startBody=JSON.parse(start.options.body);
 assert.equal(startBody.owner,'owner_A');assert.equal(startBody.account,'ig_A');
 assert.deepEqual(Array.from(startBody.usernames),['public.user']);
 assert.equal(startBody.max_per_window,200);
 assert.equal(startBody.window_minutes,5);
 assert.equal(startBody.min_delay_seconds,5);
 assert.equal(startBody.pause_every,10);
 assert.equal(startBody.pause_minutes,2);
 assert(bridgeStore.has('igc_robot_pacing_v1__owner_A__ig_A'),'User-selected pacing should be saved per Instagram');
 bridgeCtx.window.igcCountsRobotRestoreConfig();
 assert.equal(robotElements.igcCountsRobotMax.value,'200');
 assert.match(robotElements.igcCountsRobotPaceNote.textContent,/60 profiles/);
 assert.match(robotElements.igcCountsRobotPaceNote.textContent,/2 min after every 10/);
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.match(robotElements.igcCountsMetricSuccess.textContent,/Verified: 1/);
 const getStored=bridgeCtx.window.localStorage.getItem;
 let idleArchiveReads=0;
 bridgeCtx.window.localStorage.getItem=k=>{
  if(k.startsWith('igc_profile_counts_history_fallback_v1__'))idleArchiveReads++;
  return getStored(k);
 };
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(idleArchiveReads,0,'Idle polling must not rescan the history for identical latest observations');
 bridgeCtx.window.localStorage.getItem=getStored;
 assert.equal(robotElements.igcCountsAuthFallback.style.display,'none',
  'Manual CAPTCHA advice should not obscure ordinary successful collections');
 statusOverride={status:'needs_verification',message:'Instagram requires manual CAPTCHA/security verification.',running:true,
  owner:'owner_A',account:'ig_A',total:1,progress:0,successful:0,analyzed:0,pending:1,
  max_per_window:200,window_minutes:5,min_delay_seconds:5,pause_every:10,pause_minutes:2};
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(robotElements.igcCountsAuthFallback.style.display,'block',
  'CAPTCHA must expose a functional manual-workflow fallback');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/CAPTCHA/);
 assert.equal(robotElements.igcCountsResume.disabled,true,'An active CAPTCHA must not enable Resume');
 statusOverride=null;
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(robotElements.igcCountsAuthFallback.style.display,'none',
  'Manual auth warning must clear when ordinary robot status returns');
 assert.equal(robotElements.igcCountsRobotProgress.value,100,'Robot completion percentage must be visible');
 await bridgeCtx.window.igcCountsRobotSaveConfig();
 assert(requests.some(r=>r.url.endsWith('/config')),'Saved pacing must reach active controller');
 await bridgeCtx.window.igcCountsRobotStop();
 assert(requests.some(r=>r.url.endsWith('/stop')),'Pause must call bridge');
 await bridgeCtx.window.igcCountsRobotContinue();
 assert(requests.some(r=>r.url.endsWith('/continue')),'Resume must call bridge');
 await bridgeCtx.window.igcCountsRobotLoginReady();
 for(const endpoint of ['config','stop','continue','resume']){
  const command=requests.filter(r=>r.url.endsWith('/'+endpoint)).at(-1);
  assert(command,'Expected scoped '+endpoint);
  const body=JSON.parse(command.options.body);
  assert.equal(body.owner,'owner_A');assert.equal(body.account,'ig_A');
  assert.equal(body.job_id,'job_A_1','Control must carry the observed native job identity');
 }
 const commandsBefore=requests.filter(r=>/\/(stop|resume|continue|config)$/.test(r.url)).length;
 // Native job rotates while old collection is still visible in the same
 // renderer. A fresh status alone is not user consent to control that job.
 responseOverride=async(action,value)=>action==='status'?{...value,job_id:'job_A_2'}:value;
 await bridgeCtx.window.igcCountsRobotStop();
 await bridgeCtx.window.igcCountsRobotLoginReady();
 await bridgeCtx.window.igcCountsRobotContinue();
 await bridgeCtx.window.igcCountsRobotSaveConfig();
 assert.equal(requests.filter(r=>/\/(stop|resume|continue|config)$/.test(r.url)).length,commandsBefore,'A renewed native job must not inherit old visible control intent');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/collection changed/i);
 responseOverride=null;
 bridgeIdentity.active='ig_B';
 await bridgeCtx.window.igcCountsRobotStop();
 await bridgeCtx.window.igcCountsRobotLoginReady();
 await bridgeCtx.window.igcCountsRobotContinue();
 await bridgeCtx.window.igcCountsRobotSaveConfig();
 assert.equal(requests.filter(r=>/\/(stop|resume|continue|config)$/.test(r.url)).length,commandsBefore,'Foreign workspace cannot control current native job');
 bridgeIdentity.active='ig_A';
 await bridgeCtx.window.igcCountsRobotLoad();
 const restore=requests.find(r=>r.url.endsWith('/load'));
 assert(restore,'UI must recover saved rows without launching browser');
 assert.equal(JSON.parse(restore.options.body).account,'ig_A');
 const dataKey=Array.from(bridgeStore.keys()).find(k=>k.startsWith('igc_profile_counts_v1__'));
 assert(dataKey,'Profile counts must be saved independent of pacing preferences');
 const bridgeSaved=JSON.parse(bridgeStore.get(dataKey));
 assert.equal(bridgeSaved.records['public.user'].followers,'3456');
 const robotHistoryKey=Array.from(bridgeStore.keys()).find(k=>k.startsWith('igc_profile_counts_history_fallback_v1__'));
 assert(robotHistoryKey,'Automated counts must be saved to history before latest update');
 const datedRobot=JSON.parse(bridgeStore.get(robotHistoryKey));
 assert(datedRobot.some(row=>row.followers==='2222')&&datedRobot.some(row=>row.followers==='3456'),
  'Imported older Windows reading and newer robot observation must coexist');
 const followingKey=Array.from(bridgeStore.keys()).find(k=>k.startsWith('igc_profile_discovered_v1__'));
 assert.equal(followingKey,undefined,'Imported snapshots must not be mislabeled as a fresh browser discovery');
 assert.equal(bridgeSaved.records.outside,undefined,'Bridge must not import outside current Following');
 bridgeIdentity.active='ig_B';
 statusOverride={status:'needs_verification',message:'Instagram requested CAPTCHA',running:true,
  owner:'owner_A',account:'ig_A',total:1,progress:0};
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(robotElements.igcCountsAuthFallback.style.display,'none',
  'Owner A CAPTCHA warning must not leak into owner B workspace');
 statusOverride=null;
 assert.equal(Array.from(bridgeStore.keys()).filter(k=>k.startsWith('igc_profile_counts_v1__')).length,1,
  'Polling another active Instagram must not save foreign profile-count results');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/another Instagram/);
 for(const id of ['igcCountsMetricAnalyzed','igcCountsMetricSuccess','igcCountsMetricPending','igcCountsMetricErrors','igcCountsMetricUnavailable','igcCountsMetricRemaining','igcCountsRobotCurrent','igcCountsRobotPercent'])
  assert.equal(robotElements[id].textContent,'—','Foreign workspace must clear '+id);
 assert.equal(robotElements.igcCountsRobotProgress.value,0);
 assert.equal(robotElements.igcCountsPause.disabled,true);
 assert.equal(robotElements.igcCountsResume.disabled,true);
 bridgeIdentity.active='ig_A';bridgeIdentity.generation=1;
 const beforeForeign=JSON.stringify([...bridgeStore.entries()]);
 // Native A-B-A is independent of renderer generation. The following
 // response is from the observed job, while results come from a later job.
 for(const endpoint of ['following','results','history']){
  responseOverride=async(action,value)=>{
   if(action==='status')return {...value,queue_source:'instagram'};
   if(action==='following')return {...value,usernames:['new.native.profile'],complete:true,
    job_id:endpoint==='following'?'job_A_2':'job_A_1'};
   if(action==='results'&&endpoint==='results')return {...value,job_id:'job_A_2',
    rows:[{...value.rows[0],followers:'9999',checked_at:'2026-12-10T00:00:00Z'}]};
   if(action.startsWith('history?')&&endpoint==='history')return {...value,job_id:'job_A_2',
    rows:[{...value.rows[0],followers:'9999',checked_at:'2026-12-10T00:00:00Z'}]};
   return value;
  };
  if(endpoint==='history')await bridgeCtx.window.igcCountsRobotSyncHistory();
  else await bridgeCtx.window.igcCountsRobotPoll();
  assert.equal(JSON.stringify([...bridgeStore.entries()]),beforeForeign,'Mixed native jobs must not publish '+endpoint+' evidence');
  assert.match(robotElements.igcCountsRobotStatus.textContent,/native collection changed/i);
 }
 responseOverride=async(action,value)=>action==='results'?{...value,owner:'owner_A',account:'ig_B',rows:[{...value.rows[0],followers:'9999',checked_at:'2026-12-10T00:00:00Z'}]}:value;
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(JSON.stringify([...bridgeStore.entries()]),beforeForeign,'Bridge evidence identity must match in the same response');
 let releaseResults,entered;
 const inResults=new Promise(resolve=>entered=resolve);
 responseOverride=async(action,value)=>{if(action!=='results')return value;entered();return new Promise(resolve=>releaseResults=()=>resolve(value))};
 const delayedPoll=bridgeCtx.window.igcCountsRobotPoll();await inResults;
 bridgeIdentity.active='ig_B';bridgeIdentity.generation++;bridgeIdentity.active='ig_A';bridgeIdentity.generation++;
 robotElements.igcCountsRobotStatus.textContent='New workspace status';
 releaseResults();await delayedPoll;
 assert.equal(JSON.stringify([...bridgeStore.entries()]),beforeForeign,'A-B-A delayed robot results cannot mutate latest or archive');
 assert.equal(robotElements.igcCountsRobotStatus.textContent,'New workspace status','Late error must not overwrite the new workspace status');
 responseOverride=async(action,value)=>action==='results'?{...value,rows:[
  {...value.rows[0],followers:'5000',checked_at:'2026-12-05T00:00:00Z'},
  {...value.rows[0],followers:'4000',checked_at:'2026-12-04T00:00:00Z'}
 ]}:value;
 await bridgeCtx.window.igcCountsRobotPoll();
 assert.equal(bridgeCtx.window.igcCountsGetRecord('public.user').followers,'5000','Out-of-order repeated profile rows cannot downgrade latest');
 const orderedArchive=JSON.parse(bridgeStore.get(robotHistoryKey));
 const beforeBridgeTie=JSON.stringify([...bridgeStore.entries()]);
 for(const reverse of [false,true]){
  responseOverride=async(action,value)=>{
   if(action!=='results')return value;
   const rows=['6000','7000'].map(followers=>({...value.rows[0],followers,checked_at:'2026-12-06T00:00:00Z'}));
   return {...value,rows:reverse?rows.reverse():rows};
  };
  await bridgeCtx.window.igcCountsRobotPoll();
  assert.equal(JSON.stringify([...bridgeStore.entries()]),beforeBridgeTie,'Bridge latest conflict must not change either ledger');
  assert.match(robotElements.igcCountsRobotStatus.textContent,/conflicting latest/i);
 }
 assert(orderedArchive.some(row=>row.followers==='5000')&&orderedArchive.some(row=>row.followers==='4000'),'Both distinct dated observations survive');
 responseOverride=async(action,value)=>action.startsWith('history?')?{...value,rows:[
  {...value.rows[0],followers:'7777',checked_at:'2026-12-01T00:00:00Z'},
  {...value.rows[0],followers:'8888',checked_at:'2026-12-02T00:00:00'}
 ]}:value;
 const beforeBadPage=JSON.stringify([...bridgeStore.entries()]);
 await bridgeCtx.window.igcCountsRobotSyncHistory();
 assert.equal(JSON.stringify([...bridgeStore.entries()]),beforeBadPage,'A malformed dated bridge page is not partially admitted');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/invalid dated history/i);
 responseOverride=async(action,value)=>action.startsWith('history?')?{...value,rows:[
  {...value.rows[0],followers:'7777',checked_at:'2026-12-01T00:00:00Z'},
  {...value.rows[0],status:'invalid_evidence',checked_at:'2026-12-02T00:00:00',evidence_warning:'Historical evidence incomplete.'}
 ]}:value;
 await bridgeCtx.window.igcCountsRobotSyncHistory();
 assert(JSON.parse(bridgeStore.get(robotHistoryKey)).some(row=>row.followers==='7777'),'Explicitly unverifiable legacy row does not block unrelated verified history');
 assert.match(robotElements.igcCountsRobotStatus.textContent,/Partial synchronization: 1 verified.*1 unverifiable retained/i);
 // Invalid continuation is rejected before the page can mutate history.
 for(const cursor of [0,2,undefined]){
  const before=JSON.stringify([...bridgeStore.entries()]);
  responseOverride=async(action,value)=>action.startsWith('history?')?{...value,rows:[
   {...value.rows[0],followers:'9191',checked_at:'2026-12-09T00:00:00Z'}
  ],next_offset:cursor}:value;
  await bridgeCtx.window.igcCountsRobotSyncHistory();
  assert.equal(JSON.stringify([...bridgeStore.entries()]),before,'Invalid history cursor must not admit a page');
  assert.match(robotElements.igcCountsRobotStatus.textContent,/invalid history cursor/i);
 }
 // A contiguous short page counts physical rows, including unknown legacy.
 const offsets=[];
 responseOverride=async(action,value)=>{
  if(!action.startsWith('history?'))return value;
  const offset=Number(/offset=(\d+)/.exec(action)[1]);offsets.push(offset);
  if(offset===0)return {...value,rows:[
   {...value.rows[0],followers:'9292',checked_at:'2026-12-08T00:00:00Z'},
   {...value.rows[0],status:'invalid_evidence',evidence_warning:'Legacy timestamp unknown'}
  ],next_offset:2};
  return {...value,rows:[{...value.rows[0],followers:'9393',checked_at:'2026-12-09T00:00:00Z'}],next_offset:null};
 };
 await bridgeCtx.window.igcCountsRobotSyncHistory();
 assert.deepEqual(offsets,[0,2],'Continuation advances by all physical rows, including legacy unknown');
 assert(JSON.parse(bridgeStore.get(robotHistoryKey)).some(row=>row.followers==='9393'));
 assert.match(robotElements.igcCountsRobotStatus.textContent,/Partial synchronization: 2 verified.*1 unverifiable retained/i);
 responseOverride=null;
 console.log('Profile Counts local bridge Start/Poll, token and account isolation: PASS');
 console.log('Profile Counts UI source parsing, CSV, and owner/profile isolation: PASS');
})().catch(e=>{console.error(e);process.exitCode=1});
