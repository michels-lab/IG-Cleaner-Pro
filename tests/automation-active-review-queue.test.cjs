"use strict";
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process'),os=require('node:os');
const source=fs.readFileSync(path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'igc-active-review-'));
const standalone=path.join(temp,'IG-Cleaner-Pro-Desktop.html');
try{
 const version=JSON.parse(fs.readFileSync(path.join(__dirname,'../release/android-signing.json'),'utf8')).versionName;
 execFileSync('python3',[path.join(__dirname,'../tools/build_standalone_desktop_html.py'),'--source',path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'--assets-root',path.join(__dirname,'../desktop'),'--output',standalone,'--version',version],{stdio:'pipe'});
 const packaged=fs.readFileSync(standalone,'utf8');
 for(const [label,html] of [['source',source],['packaged standalone',packaged]])runSuite(html,label);
}finally{fs.rmSync(temp,{recursive:true,force:true});}
// Exercise the exact queue selector and button handler used by Review.
function runSuite(html,label){
 assert(html.includes('data-focus-card="automationActive30" id="igcAutomationActiveReviewStart" onclick="igcAutomationActiveReviewStart()"'),label+': card opens profiles');
 assert(!html.includes('data-focus-card="reviewedBadNotClosed"'),label+': obsolete filter card removed');
 assert(!html.includes('id="igcAutomationActiveReviewBatchSize"'),label+': fixed size of thirty');
 const first=html.indexOf('function igcAutomationActiveReviewRows()');
 const end=html.indexOf('window.igcStartDoubleAvailability=',first);
 const guardStart=html.indexOf('function igcSavedFocusTargetsEligible('),guardEnd=html.indexOf('// Count a request only',guardStart);
 const ratioStart=html.indexOf('function igcMutualRatioInfo('),ratioEnd=html.indexOf('function followersMutualSmartCandidates(',ratioStart);
 assert(first>=0&&end>first&&ratioStart>=0);
 const now=Date.now(),rec=(followers,following,age=1000,status='ok')=>({status,followers,following,checked_at:new Date(now-age).toISOString()});
 const names=['high','small','report','equal','unknown','unavailable','error','alreadydone','historical','sticky','own','protected','paused'];
 const rows=names.map((username,i)=>({username,dateMain:i,href:'https://www.instagram.com/'+username+'/'}));
 const evidence=new Map([
  ['high',rec(100,2100)],['small',rec(100,101)],['report',rec(5377,4160)],['equal',rec(300,300)],
  ['unknown',{status:'ok'}],['unavailable',rec(10,50,1000,'unavailable')],['error',rec(10,50,1000,'error')],
  ...['alreadydone','historical','sticky','own','protected','paused'].map(u=>[u,rec(1,5000)])
 ]);
 // An older conflicting reading cannot outrank a more recent audit observation.
 const counts={report:rec(10,9000,100000),small:rec(100,100,100000)};
 const opens=[],messages=[];
 let identity='scope';
 const ctx={profileHistoryOf:r=>r.username==='historical'?{events:[{event:'review',details:{kind:'automation-active'}}]}:null,
  window:{IGC_INSTAGRAM_PROFILES:{accounts:[{account_key:'a',username:'own'}],active:'a'},igcCountsGetRecord:u=>counts[u]||null},
  doubleAvailabilityCache:{identity:'scope',records:evidence},doubleAvailabilityTargets:()=>({usernames:[...rows.map(r=>r.username),'high']}),
  captureCountsScope:()=>({identity}),countsScopeCheck:s=>{if(s.identity!==identity)throw Error('scope changed')},
  withTempMode:(_m,fn)=>fn(),buildRowsForMode:()=>rows,protectedSet:new Set(['protected']),isSnoozed:r=>r.username==='paused',
  reviewedMeta:{alreadydone:{reviewSource:'automation_active_review'},sticky:{automationActiveReviewedAt:100}},
  followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,activeFocusBatch:null,activeBatchRowResolved:()=>false,
  openConfirmedFocusRows:(r,l,k,n,o)=>{opens.push({names:Array.from(r,x=>x.username),k,n,o});return true},
  msg:x=>messages.push(x),Number,Math,String,Set,Map,Date};
 vm.createContext(ctx);vm.runInContext(html.slice(ratioStart,ratioEnd),ctx);vm.runInContext(html.slice(first,end),ctx);
 ctx.window.igcRenderAutomationActiveReview=()=>{};
 vm.runInContext(html.slice(guardStart,guardEnd),ctx);
 const queue=()=>ctx.igcAutomationActiveReviewRows(),users=()=>Array.from(queue().rows,r=>r.username);
 assert.deepEqual(users(),['high','small'],label+': no follower-heavy padding even when fewer than thirty');
 assert.equal(queue().total,5);
 assert.equal(ctx.window.igcAutomationActiveReviewStart(),true);
 assert.deepEqual(opens.at(-1).names,['high','small']);assert.equal(opens.at(-1).k,'automation-active');assert(opens.at(-1).o.exact);
 assert.deepEqual(Array.from(ctx.window.igcAutomationActiveReviewTargets()),['high','small']);
 assert(ctx.igcSavedFocusTargetsEligible('automation-active',[rows[0],rows[1]]));
 assert(!ctx.igcSavedFocusTargetsEligible('automation-active',[rows[0],rows[2]]),'actual admission refuses a mixed cohort');
 ctx.activeFocusBatch={rows:[rows[0]]};assert.equal(ctx.window.igcAutomationActiveReviewStart(),false);assert.equal(opens.length,1);ctx.activeFocusBatch=null;
 // Complete confirmed active reviews; the next group becomes eligible.
 for(const u of ['high','small'])ctx.reviewedMeta[u]={automationActiveReviewedAt:now};
 assert.deepEqual(users(),['equal','report']);ctx.window.igcAutomationActiveReviewStart();assert.deepEqual(opens.at(-1).names,['equal','report']);
 for(const u of ['equal','report'])ctx.reviewedMeta[u]={automationActiveReviewedAt:now};
 assert.deepEqual(users(),['unknown']);ctx.window.igcAutomationActiveReviewStart();assert.deepEqual(opens.at(-1).names,['unknown']);
 // More than thirty: exact cap and never another tier.
 for(let i=0;i<35;i++){const u='extra'+i;rows.push({username:u,dateMain:i,href:'https://www.instagram.com/'+u+'/'});evidence.set(u,rec(5,150+i))}
 ctx.window.igcAutomationActiveReviewStart();assert.equal(opens.at(-1).names.length,30);assert(opens.at(-1).names.every(u=>u.startsWith('extra')));
 assert(!ctx.igcSavedFocusTargetsEligible('automation-active',rows.filter(r=>r.username.startsWith('extra'))),'old oversized cohorts cannot automatically reopen');
 // Most recent valid evidence wins in either direction.
 counts.extra0=rec(10000,1,0);assert(!users().includes('extra0'));
 identity='other';assert.equal(queue(),null);assert.equal(ctx.window.igcAutomationActiveReviewStart(),false);identity='scope';
 ctx.doubleAvailabilityCache.error=true;assert.equal(queue(),null);assert.equal(ctx.window.igcAutomationActiveReviewStart(),false);
 assert.equal(opens.length,4);
 console.log('PASS '+label+': 30, strict tiers, newer evidence, review exclusion, scope and failure fences');
}
