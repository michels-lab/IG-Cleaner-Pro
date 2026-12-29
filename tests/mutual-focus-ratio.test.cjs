'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const start=html.indexOf('function igcMutualRatioInfo('),end=html.indexOf('function followersMutualSmartCandidates(',start);
assert(start>0&&end>start,'Mutuals ratio helper must exist');
const checked_at=new Date().toISOString(),records={underfollowed:{status:'ok',checked_at,followers:'12',following:'2400',approximate:false},slight:{status:'ok',checked_at,followers:'100',following:'101',approximate:false},popular:{status:'ok',checked_at,followers:'200000',following:'100',approximate:false},rounded:{status:'ok',checked_at,followers:'100',following:'400',approximate:true},invalid:{status:'unavailable',followers:'',following:''}};
const ctx={window:{igcCountsGetRecord:u=>records[u]||null},historyFocusScore:r=>r.username==='popular'?10000:0,followerOldestFirstSort:(a,b)=>a.username.localeCompare(b.username),isMutualOpenableForFocus:()=>true,Number,Math,Date};
vm.createContext(ctx);vm.runInContext(html.slice(start,end),ctx);
assert(ctx.igcMutualRatioBonus({username:'underfollowed'})>ctx.igcMutualRatioBonus({username:'popular'}));
assert(ctx.igcMutualRatioInfo({username:'slight'}).recommended,'101/100 must qualify');
assert(ctx.igcMutualFocusSort({username:'slight'},{username:'popular'})<0,'binary imbalance tier outranks history');
assert.equal(ctx.igcMutualRatioInfo({username:'invalid'}),null);assert.equal(ctx.igcMutualRatioInfo({username:'missing'}),null);assert(ctx.igcMutualRatioBonus({username:'rounded'})>0);
assert(html.includes("if(kind==='mutual')return dedupe("));assert(html.includes("igcMutualQueue(followersMutualRows()).rows"));
assert(html.includes("return igcMutualReviewOrder(rows,document.getElementById('mutualOrder')?.value==='oldest')"));
assert(!/window\.igcAutoChoose\('mutual'\)/.test(html),'Mutuals must remain manual review');
console.log('PASS: strict Following>Followers priority and missing-data safety');

