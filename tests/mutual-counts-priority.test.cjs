"use strict";
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const first=html.indexOf('// Saved, same-workspace Profile Counts guides human review');
const end=html.indexOf('function followersMutualSmartBatch(',first);
assert(first>=0&&end>first);
const now=Date.now(),profile=(followers,following,extra={})=>({status:'ok',followers,following,checked_at:new Date(now-86400000).toISOString(),approximate:false,...extra});
const records={
 high:profile(100,3500),balanced:profile(2000,2100),tiny:profile(1,8),
 older:profile(100,3500,{checked_at:new Date(now-100*86400000).toISOString()}),
 approx:profile(100,3500,{approximate:'true'}),exact:profile(100,3500,{approximate:'false'}),
 malformed:profile('',2000),zero:profile(0,2000),
 future:profile(100,3000,{checked_at:new Date(now+86400000).toISOString()}),
 blocked:profile(1,9999),failed:profile(100,2000,{status:'error'})
};
const rows=Object.keys(records).concat('missing').map((username,i)=>({username,dateMain:i+1,protected:username==='blocked'}));
const ctx={window:{igcCountsGetRecord:u=>records[u]},isMutualOpenableForFocus:r=>!r.protected,
 historyFocusScore:r=>r.username==='balanced'?500:0,
 followerOldestFirstSort:(a,b)=>a.dateMain-b.dateMain,recentlyFailedHistory:()=>false,
 followersMutualRows:()=>rows,Date,Math,Number};
vm.createContext(ctx);vm.runInContext(html.slice(first,end),ctx);
const info=u=>ctx.igcMutualRatioInfo({username:u},now);
assert(info('high').recommended);
assert.equal(info('tiny').score,0);
assert.equal(info('balanced').score,0);
assert(info('high').score>info('older').score);
assert(info('exact').score>info('approx').score);
assert.equal(info('exact').approximate,false);
assert.equal(info('malformed'),null);
assert.equal(info('future'),null);
assert.equal(info('failed'),null);
assert.equal(info('missing'),null);
assert(info('zero').recommended);
const sorted=Array.from(ctx.igcMutualReviewOrder(rows),r=>r.username);
assert(sorted.indexOf('high')<sorted.indexOf('balanced'),'saved imbalance outranks username/age history');
assert(sorted.indexOf('high')<sorted.indexOf('tiny'));
assert.equal(sorted.at(-1),'blocked');
assert(!Array.from(ctx.followersMutualSmartCandidates(),r=>r.username).includes('blocked'));
assert.equal(ctx.igcMutualReviewOrder(rows,true)[0].username,'high');
assert(html.includes("filter==='count_imbalance'"));
assert(html.includes('id="mutualCountsSummary"'));
assert(html.includes('Saved Profile Counts</th>'));
assert(html.includes('Reviewing or protecting a profile updates your review queue, not your Instagram relationship.'));
console.log('PASS: scoped saved evidence, volume-aware review order, freshness, approximate/zero/missing guards, protected exclusion and alert copy');
