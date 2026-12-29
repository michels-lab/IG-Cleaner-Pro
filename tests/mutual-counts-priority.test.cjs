"use strict";
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process'),os=require('node:os');
const source=fs.readFileSync(path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'igc-mutuals-standalone-'));
const standalone=path.join(temp,'IG-Cleaner-Pro-Desktop.html');
try {
 const version=JSON.parse(fs.readFileSync(path.join(__dirname,'../release/android-signing.json'),'utf8')).versionName;
 execFileSync('python3',[path.join(__dirname,'../tools/build_standalone_desktop_html.py'),'--source',path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'--assets-root',path.join(__dirname,'../desktop'),'--output',standalone,'--version',version],{stdio:'pipe'});
 const packaged=fs.readFileSync(standalone,'utf8');assert(packaged.length>source.length);
 for(const [label,html] of [['source',source],['packaged standalone',packaged]]){runSuite(html,label);runCohortSuite(html,label);runSavedCohortSuite(html,label);}
} finally {fs.rmSync(temp,{recursive:true,force:true});}

function runSuite(html,label){
 const first=html.indexOf('// Saved, same-workspace Profile Counts guides human review'),end=html.indexOf('function followersMutualSmartBatch(',first);
 assert(first>=0&&end>first,label+': priority functions exist');
 const now=Date.now(),profile=(followers,following,extra={})=>({status:'ok',followers,following,checked_at:new Date(now-86400000).toISOString(),approximate:false,...extra});
 const records={high:profile(100,3500),balanced:profile(2000,2100),tiny:profile(1,8),older:profile(100,3500,{checked_at:new Date(now-100*86400000).toISOString()}),approx:profile(100,3500,{approximate:'true'}),exact:profile(100,3500,{approximate:'false'}),malformed:profile('',2000),zero:profile(0,2000),future:profile(100,3000,{checked_at:new Date(now+86400000).toISOString()}),blocked:profile(1,9999),failed:profile(100,2000,{status:'error'}),popular:profile(3000,2000),equal:profile(500,500),historyOnly:profile(900,800)};
 const rows=Object.keys(records).concat('missing').map((username,i)=>({username,dateMain:i+1,protected:username==='blocked'}));
 const ctx={window:{igcCountsGetRecord:u=>records[u]},isMutualOpenableForFocus:r=>!r.protected,historyFocusScore:r=>r.username==='balanced'?500:r.username==='popular'?900:r.username==='historyOnly'?10000:0,followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,recentlyFailedHistory:()=>false,followersMutualRows:()=>rows,Date,Math,Number};
 vm.createContext(ctx);vm.runInContext(html.slice(first,end),ctx);const info=u=>ctx.igcMutualRatioInfo({username:u},now);
 assert(info('high').recommended);assert(info('balanced').recommended,'2100/2000 qualifies without 3:1');assert(info('tiny').recommended,'8/1 qualifies');
 assert.equal(info('popular').recommended,false);assert.equal(info('equal').recommended,false);
 assert(info('high').score>info('balanced').score);assert(info('high').score>info('older').score);assert(info('exact').score>info('approx').score);
 assert.equal(info('malformed'),null);assert.equal(info('future'),null);assert.equal(info('failed'),null);assert.equal(info('missing'),null);assert(info('zero').recommended);
 const sorted=Array.from(ctx.igcMutualReviewOrder(rows),r=>r.username);
 assert(sorted.indexOf('balanced')<sorted.indexOf('popular'),'imbalance outranks follower-heavy with history 900');
 assert(sorted.indexOf('tiny')<sorted.indexOf('historyOnly'),'any imbalance outranks history-only 10000');
 assert.equal(sorted.at(-1),'blocked');assert(!Array.from(ctx.followersMutualSmartCandidates(),r=>r.username).includes('blocked'));
 assert.equal(ctx.igcMutualReviewOrder(rows,true)[0].username,'high');
 assert(html.includes("filter==='count_imbalance'"));assert(html.includes('id="mutualCountsSummary"'));assert(html.includes('Saved Profile Counts</th>'));
 assert(html.includes('Reviewing or protecting a profile updates your review queue, not your Instagram relationship.'));
}
console.log('PASS: source + built standalone enforce ordered Mutuals cohorts; unknown counts reviewed after known');

function runCohortSuite(html,label){
 const now=Date.now(), rec=(followers,following)=>({status:'ok',followers,following,checked_at:new Date(now).toISOString()});
 const records={report:rec(1937,824),positive:rec(100,2500),moderate:rec(1000,1100),equal:rec(100,100),protected:rec(1,5000)};
 const rows=['report','positive','moderate','equal','unknown','protected'].map((username,i)=>({username,href:'https://www.instagram.com/'+username+'/',dateMain:i,riskLevel:username==='positive'?'alto':'bajo',protected:username==='protected'}));
 const storage=new Map(),opens=[],messages=[],els=new Map();
 const elem=id=>{if(!els.has(id))els.set(id,{textContent:'',innerHTML:'',classList:{add(){},remove(){}},setAttribute(){}});return els.get(id)};
 let scope='account-a';
 const ctx={Date,Math,Number,console,localStorage:{getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},document:{getElementById:elem,querySelectorAll:()=>[],addEventListener(){}},setTimeout(){},followingRaw:[],followersRaw:[],pendingRequestsRaw:[],
   igcLocalLedgerScope:()=>scope,igcCommitLedgerPlan:(plan,owner)=>{if(owner!==scope)return false;for(const p of plan){if((storage.get(p.key)??null)!==p.expected)return false;storage.set(p.key,p.raw)}return true},
   igcCountsGetRecord:u=>records[u],isMutualOpenableForFocus:r=>!r.protected&&!r.done,historyFocusScore:r=>r.username==='report'?100000:0,followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,followersAnalysisRows:()=>rows.map(r=>({...r,iFollow:true})),renderFollowersMutualTab(){},msg:x=>messages.push(x),esc:x=>String(x),igcWhyOpened:r=>ctx.igcMutualCountsReason(r),igcProfileHistoryText:()=>'',focusContextHtml:()=> 'Manual review',igcBatchQuality:()=>({}),openConfirmedFocusRows:(r,l,k,n,o)=>{opens.push({users:Array.from(r,x=>x.username),label:l,opts:o});return true}};
 ctx.window=ctx;vm.createContext(ctx);
 const start=html.indexOf('function igcMutualRatioInfo('),end=html.indexOf('function renderFollowersMutualTab(){',start);
 vm.runInContext(html.slice(start,end),ctx);
 const preview=html.match(/<script id="igc-v12024-frozen-focus-preview-js">([\s\S]*?)<\/script>/);assert(preview,label+' prepared engine present');vm.runInContext(preview[1],ctx);
 const names=r=>Array.from(r,x=>x.username);
 assert.deepEqual(names(ctx.followersMutualCandidates()),['positive','moderate']);
 assert.deepEqual(names(ctx.followersMutualSmartCandidates()),['positive','moderate']);
 assert.deepEqual(names(ctx.followersMutualRiskCandidates()),['positive']);
 assert(ctx.igcMutualCountsReason(rows[0]).includes('1,937'));
 ctx.igcMutualCountsReady=()=>false;
 assert.equal(ctx.followersMutualFocusN(30),false);assert.equal(opens.length,0);
 assert.equal(ctx.followersMutualSmartBatch(30),false);assert.equal(opens.length,0);
 assert.equal(ctx.followersMutualRiskN(30),false);assert.equal(opens.length,0);
 
 ctx.igcMutualCountsReady=()=>true;
 ctx.followersMutualFocusN(30);assert.deepEqual(opens.at(-1).users,['positive','moderate']);assert(opens.at(-1).opts.exact);
 ctx.followersMutualSmartBatch(30);assert.deepEqual(opens.at(-1).users,['positive','moderate']);
 ctx.followersMutualRiskN(30);assert.deepEqual(opens.at(-1).users,['positive']);

 ctx.igcPreviewNextFocus('mutual',30);const k='ig_v12024_prepared_focus_batches',batchKey='mutual:30';
 assert.deepEqual(JSON.parse(storage.get(k))[batchKey].usernames,['positive','moderate']);
 assert(elem('igcFocusPreviewList').innerHTML.includes('2,500'));
 // The old saved cohort had the exact reporter plus a valid candidate.
 const old=JSON.parse(storage.get(k));old[batchKey].usernames=['report','positive'];old[batchKey].signature='old-list-only-signature';storage.set(k,JSON.stringify(old));
 ctx.igcPreviewNextFocus('mutual',30);const before=opens.length;
 assert.equal(ctx.igcOpenFocusPreviewBatch(),'stale');assert.equal(opens.length,before);
 assert.deepEqual(JSON.parse(storage.get(k))[batchKey].usernames,['positive','moderate']);
 // Same lists, new Profile Counts: prepared selection must be re-confirmed.
 records.positive=rec(5000,20);records.report=rec(20,6000);
 assert.equal(ctx.igcOpenFocusPreviewBatch(),'stale');assert.equal(opens.length,before);
 assert.deepEqual(JSON.parse(storage.get(k))[batchKey].usernames,['report','moderate']);
 ctx.igcOpenFocusPreviewBatch();assert.deepEqual(opens.at(-1).users,['report','moderate']);
 // No known imbalance candidates: exhaust all other known counts, then unknown.
 records.report=rec(1937,824);records.moderate=rec(5000,10);
 assert.equal(ctx.igcMutualQueue(rows).tier,'known');
 assert.deepEqual(names(ctx.igcMutualReviewOrder(rows)).slice(0,4),['equal','report','positive','moderate']);
 ctx.followersMutualFocusN(30);assert.deepEqual(new Set(opens.at(-1).users),new Set(['report','positive','moderate','equal']));
 for(const r of rows)if(records[r.username])r.done=true;
 assert.equal(ctx.igcMutualQueue(rows).tier,'unknown');
 ctx.followersMutualFocusN(30);assert.deepEqual(opens.at(-1).users,['unknown']);
 assert.deepEqual({...ctx.igcMutualQueue(rows).counts},{imbalance:0,known:0,unknown:1});
 // No remaining eligible profiles: no opening.
 rows.find(r=>r.username==='unknown').done=true;const count=opens.length;
 assert.equal(ctx.followersMutualFocusN(30),false);assert.equal(opens.length,count);
 for(const r of rows)r.done=false;records.positive=rec(100,2500);
 // Check the actual final opening boundary, not only the selector.
 const openStart=html.indexOf('function openConfirmedFocusRows('),openEnd=html.indexOf('\n</script>',openStart+5);
 vm.runInContext(html.slice(openStart,openEnd),ctx);
 Object.assign(ctx,{activeFocusBatch:null,currentMode:'followers',igcSavedFocusTargetsEligible:()=>true,activeBatchRowResolved:()=>false,
   igcConfirmBatchQuality:()=>{throw Error('low-priority profile reached confirmation')},setActiveFocusBatch:()=>{throw Error('must not persist stale selection')}});
 assert.equal(ctx.openConfirmedFocusRows([rows[0]],'Mutuals · Focus 30','mutual',30,{exact:true}),false);
 records.positive=rec(100,2500);let offered=[];
 ctx.igcConfirmBatchQuality=r=>{offered=names(r);return false};
 assert.equal(ctx.openConfirmedFocusRows([rows[1]],'Mutuals · Focus 30','mutual',30),false);assert.deepEqual(offered,['positive']);
 ctx.igcConfirmBatchQuality=r=>{records.positive=rec(5000,20);return true};
 assert.equal(ctx.openConfirmedFocusRows([rows[1]],'Mutuals · Focus 30','mutual',30,{exact:true}),false);
 // An unknown-count batch is allowed only when no other known profile is eligible.
 for(const r of rows)if(records[r.username])r.done=true;
 ctx.igcConfirmBatchQuality=r=>{offered=names(r);return false};
 assert.equal(ctx.openConfirmedFocusRows([rows[4]],'Mutuals · Focus 30','mutual',30,{exact:true}),false);assert.deepEqual(offered,['unknown']);
 ctx.igcConfirmBatchQuality=()=>{rows[0].done=false;return true};
 assert.equal(ctx.openConfirmedFocusRows([rows[4]],'Mutuals · Focus 30','mutual',30,{exact:true}),false);
 console.log('PASS '+label+': tier exhaustion, unknown after known, stale prepared counts, final boundary');
}


function runSavedCohortSuite(html,label){
 const now=Date.now(),rec=(followers,following)=>({status:'ok',followers,following,checked_at:new Date(now).toISOString()});
 const records={report:rec(5377,4160),priority:rec(100,2500),unknown:null};
 const rows=['report','priority','unknown'].map((username,i)=>({username,href:'https://www.instagram.com/'+username+'/',dateMain:i,iFollow:true}));
 let ready=true,active=null;
 const messages=[],opened=[];
 const ctx={Date,Math,Number,Set,Map,console,window:{IGC_INSTAGRAM_PROFILES:{owner:'scope',active:'a',generation:1},
  igcCountsGetRecord:u=>records[u],igcMutualCountsReady:()=>ready,open:u=>opened.push(u)},
  followersMutualRows:()=>rows.filter(r=>r.iFollow),isMutualOpenableForFocus:r=>!r.done&&!r.protected&&!active?.rows.some(x=>x.username===r.username),
  activeBatchRowResolved:r=>!!r.done||!!r.protected,isSnoozed:()=>false,historyFocusScore:()=>0,followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,
  msg:x=>messages.push(x),igcLocalLedgerScope:()=> 'scope',igcFocusStorageReady:()=>true,igcPendingReviewMatches:()=>true,
  igcReadCohortForMutation:()=>({}),protectedSet:new Set(),showSafeFocusPopup:()=>{throw Error('Stale batch reached modal')}};
 Object.defineProperty(ctx,'activeFocusBatch',{get:()=>active,set:v=>{active=v}});
 Object.defineProperty(ctx,'activeExtraReviewBatch',{get:()=>active,set:v=>{active=v}});
 vm.createContext(ctx);
 const begin=html.indexOf('function igcMutualRatioInfo('),end=html.indexOf('function followersMutualSmartCandidates(',begin);
 vm.runInContext(html.slice(begin,end),ctx);
 const reopen=html.indexOf('function igcReopenSavedFocusBatch('),guard=html.indexOf('function igcSavedFocusTargetsEligible(',reopen),guardEnd=html.indexOf('// Count a request only',guard);
 vm.runInContext(html.slice(reopen,guardEnd),ctx);
 const one=html.indexOf('function igcOpenReviewedFocusMember('),oneEnd=html.indexOf('function igcSetFocusRecoveryUI(',one);
 vm.runInContext(html.slice(one,oneEnd),ctx);
 const batch=(members)=>({kind:'mutual',label:'old Mutuals Focus',openedAt:now-1000,rows:members});
 active=batch([rows[0]]);
 assert.equal(ctx.igcMutualSavedCohortValid(active),false,label+': follower-heavy saved target cannot bypass new priority');
 assert.equal(ctx.igcReopenSavedFocusBatch(active),false);
 assert.equal(ctx.igcOpenReviewedFocusMember(active,'scope',{...active,rows:active.rows.map(r=>({...r}))},0),false);
 assert.equal(opened.length,0);
 active=batch([rows[0],rows[1]]);assert.equal(ctx.igcMutualSavedCohortValid(active),false,'mixed saved cohort blocked as a unit');
 active=batch([rows[1]]);assert(ctx.igcMutualSavedCohortValid(active),'valid current priority remains recoverable');
 ready=false;assert.equal(ctx.igcMutualSavedCohortValid(active),false);ready=true;
 rows[1].done=true;active=batch([rows[0]]);assert(ctx.igcMutualSavedCohortValid(active),'other known counts enter only after priority tier');
 rows[0].done=true;active=batch([rows[2]]);assert(ctx.igcMutualSavedCohortValid(active),'unknown counts are deferred, not discarded');
 rows[2].iFollow=false;assert.equal(ctx.igcMutualSavedCohortValid(active),false,'relationship changed since save');
 console.log('PASS '+label+': stale Mutuals recovery and individual open cannot bypass current tier');
}
