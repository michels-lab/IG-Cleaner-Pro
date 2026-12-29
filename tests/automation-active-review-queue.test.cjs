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
// Exercise the exact queue selector used by Review, not a duplicate test implementation.
function runSuite(html,label){
 assert(html.includes('id="igcAutomationActiveReviewPanel"'),label+': separate Review section exists');
 assert(html.includes('id="igcAutomationActiveReviewBatchSize"'),label+': independent batch size control exists');
 assert(html.includes("evidence?.status!=='ok'"),label+': only explicit Available evidence enters the queue');
 assert(html.includes("'automation_active_review'"),label+': dedicated queue review provenance is persisted');
 assert(html.includes("'automation-active'"),label+': dedicated Focus batch kind is supported');
 const first=html.indexOf('function igcAutomationActiveReviewRows()');
 const end=html.indexOf('window.igcAutomationActiveReviewTargets=',first);
 assert(first>=0&&end>first,label+': queue selector exists');
 const rows=[
  {username:'high',dateMain:1,href:'https://www.instagram.com/high/'},
  {username:'small',dateMain:2,href:'https://www.instagram.com/small/'},
  {username:'equal',dateMain:3,href:'https://www.instagram.com/equal/'},
  {username:'follower',dateMain:4,href:'https://www.instagram.com/follower/'},
  {username:'unknown',dateMain:5,href:'https://www.instagram.com/unknown/'},
  {username:'unavailable',dateMain:6,href:'https://www.instagram.com/unavailable/'},
  {username:'alreadydone',dateMain:7,href:'https://www.instagram.com/alreadydone/'},
  {username:'historical',dateMain:8,href:'https://www.instagram.com/historical/'},
  {username:'sticky',dateMain:9,href:'https://www.instagram.com/sticky/'}
 ];
 const evidence=new Map(['high','small','equal','follower','unknown','alreadydone','historical','sticky'].map(u=>[u,{status:'ok',followers:10,following:11}]));
 evidence.set('unavailable',{status:'unavailable',followers:10,following:50});
 const counts={high:{status:'ok',followers:2000,following:2100},small:{status:'ok',followers:100,following:101},equal:{status:'ok',followers:300,following:300},follower:{status:'ok',followers:500,following:400}};
 const ctx={profileHistoryOf:r=>r.username==='historical'?{events:[{event:'review',details:{kind:'automation-active'}}]}:null,window:{IGC_INSTAGRAM_PROFILES:{accounts:[],active:'a'},igcCountsGetRecord:u=>counts[u]?{...counts[u],checked_at:new Date(1000).toISOString()}:null},doubleAvailabilityCache:{identity:'scope',records:evidence},doubleAvailabilityTargets:()=>({usernames:rows.map(r=>r.username)}),captureCountsScope:()=>({identity:'scope'}),withTempMode:(_m,fn)=>fn(),buildRowsForMode:()=>rows,protectedSet:new Set(),isSnoozed:()=>false,reviewedMeta:{alreadydone:{reviewSource:'automation_active_review'},sticky:{automationActiveReviewedAt:100}},followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,Number,Math,String,Set,Map};
 vm.createContext(ctx);const ratioStart=html.indexOf('function igcMutualRatioInfo('),ratioEnd=html.indexOf('function igcMutualRatioBonus(',ratioStart);vm.runInContext(html.slice(ratioStart,ratioEnd),ctx);vm.runInContext(html.slice(first,end)+';this.result=igcAutomationActiveReviewRows();',ctx);
 const names=Array.from(ctx.result,r=>r.username);
 ctx.doubleAvailabilityCache.error=true;assert.equal(ctx.igcAutomationActiveReviewRows(),null,'failed refresh cannot admit new batches');
 assert.deepEqual(names,['high','small','equal','follower','unknown'],label+': only available profiles, queue-completed excluded, strict Following>Followers priority');
 assert(!names.includes('unavailable')&&!names.includes('alreadydone')&&!names.includes('historical')&&!names.includes('sticky'),label+': unavailable and already completed profiles excluded');
}
console.log('PASS: Automations active profiles use a separate persisted Review queue in source and packaged HTML');
