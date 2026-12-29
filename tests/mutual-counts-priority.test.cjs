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
 for(const [label,html] of [['source',source],['packaged standalone',packaged]])runSuite(html,label);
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
 const recommended=Array.from(ctx.igcMutualRecommendedFocusCandidates(rows),r=>r.username);
 assert(recommended.includes('high')&&recommended.includes('balanced')&&recommended.includes('tiny'));
 assert(!recommended.includes('popular')&&!recommended.includes('equal')&&!recommended.includes('missing')&&!recommended.includes('older'),
   'follower-heavy, balanced, unknown and stale counts must never pad recommended Mutuals Focus');
 assert.equal(Array.from(ctx.followersMutualCandidates(),r=>r.username).length,recommended.length);
 assert(html.includes("function followersMutualAnyFocusCandidates(){")&&html.includes("return igcMutualRecommendedFocusCandidates();"));
 assert.equal(ctx.igcMutualReviewOrder(rows,true)[0].username,'high');
 assert(html.includes("filter==='count_imbalance'"));assert(html.includes("function igcMutualRecommendedFocusCandidates"));assert(html.includes("if(kind==='mutual')return dedupe(followersMutualRecommendedFocusCandidates?.()||[]);"));assert(html.includes('id="mutualCountsSummary"'));assert(html.includes('Saved Profile Counts</th>'));
 assert(html.includes('Reviewing or protecting a profile updates your review queue, not your Instagram relationship.'));
}
console.log('PASS: source + built standalone enforce every Following>Followers profile first; safe evidence and exclusions');
