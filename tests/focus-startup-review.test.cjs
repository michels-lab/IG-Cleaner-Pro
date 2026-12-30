'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const html = fs.readFileSync(process.argv[2] || path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
const cut = (start,end) => {
  const i=html.indexOf(start), j=html.indexOf(end,i+start.length);
  assert(i>=0 && j>i, 'Expected source section: '+start);
  return html.slice(i,j);
};
const cohortKey='ig_v68_active_focus_batch', doneKey='ig_v13_done';
const row= i => ['fixture'+i,'https://www.instagram.com/fixture'+i+'/','','',0,'',[],0,0,0,true,false,false,false];
const batch=JSON.stringify({kind:'main',label:'Fixture',count:30,openedAt:12345,storageFormat:2,rows:Array.from({length:30},(_,i)=>row(i))});
const store=new Map([['A:'+doneKey,'["prior_a"]'],['B:'+cohortKey,batch]]);
const boot = account => {
  const warnings=[],messages=[];
  let closed=0;
  const no=()=>{};
  const context=vm.createContext({
    document:{getElementById:()=>({addEventListener:no,value:'reviewed'}),addEventListener:no},
    setTimeout:no,setInterval:no,renderLastActionClock:no,
    console:{error:(...v)=>warnings.push(v.map(String).join(' ')),warn:no},
    confirm:()=>true,msg:(m)=>messages.push(m),
    loadActionLog:no,loadSnoozeMap:no,loadDailyGoal:no,
    cleanUsername:u=>String(u).toLowerCase(),
    closeExtraFocusModal:()=>closed++,closeSafeFocusPopup:no,closeFocusDialogAfterDecision:no,
    buildRows:no,applyFilters:no,renderPendingRequests:no,renderFollowersMutualTab:no,
    renderModuleDashboard:no,cleanupResolvedActiveBatch:no,renderActiveBatchDock:no,
    forceLiveRefresh:no,logAction:no,maybeContinueGuidedSession:no,
    getClosed:()=>closed,
    localStorage:{
      getItem:k=>store.get(account+':'+k)??null,
      setItem:(k,v)=>store.set(account+':'+k,String(v)),
      removeItem:k=>store.delete(account+':'+k)
    }
  });
  context.window=context;
  context.IGC_INSTAGRAM_PROFILES={owner:'fixture',active:account,generation:0};
  context.igcQueueStateSync=()=>{throw Error('Offline fixture')};
  // Preserve original execution order, including startup calls, not just the decoder in isolation.
  const source=[
    cut('let followingRaw=[], followersRaw=[]','function activeBatchUserSet('),
    cut('function igcHistoryFieldNames()','function recordRowsHistory('),
    cut('function makeReviewMeta(','function isDoneValid('),
    cut('function igcLocalLedgerScope()','// The second-pass visit ledger'),
    cut('function igcStageHistoryEvents(','function igcCommitSnoozeRows('),
    cut('function loadSet(key)','function savePendingRequests('),
    cut('function pendingDecisionLabel(','function isPendingReviewed('),
    cut('function igcCommitFocusDecision(','function snoozeSafeFocusBatch(')
  ].join('\n');
  vm.runInContext(source,context);
  const run=expression=>vm.runInContext(expression,context);
  return {run,warnings,messages,closed:()=>closed};
};
const a=boot('A');
assert.equal(a.run('activeFocusBatch'),null);
assert.equal(a.run('doneSet.size'),1);
const b=boot('B');
assert.equal(b.warnings.length,0,'Cold boot must not reject valid v2 cohort: '+b.warnings.join('; '));
assert.equal(b.run('activeFocusBatch.rows.length'),30);
assert.equal(store.get('B:'+cohortKey),batch,'Boot preserves stored cohort bytes');
assert.equal(b.run('globalThis.igcFocusUnreadableBatch'),false);
// The modal adapter binds the exact recovered cohort, as the real UI does.
b.run('activeExtraReviewBatch=activeFocusBatch');
assert.equal(b.run('confirmSafeFocusReviewed()'),true,'Bulk confirmation must commit: '+b.messages.join('; '));
assert.equal(b.closed(),1);
assert.equal(store.has('B:'+cohortKey),false);
assert.equal(JSON.parse(store.get('B:'+doneKey)).length,30);
assert.equal(store.get('A:'+doneKey),'["prior_a"]');
const restarted=boot('B');
assert.equal(restarted.run('doneSet.size'),30);
assert.equal(restarted.run('activeFocusBatch'),null);
assert.equal(restarted.run('Object.keys(profileHistory).length'),30);
assert.equal(restarted.run('profileHistory.fixture0.reviewed'),1);
assert.equal(restarted.run('confirmSafeFocusReviewed()'),false);
assert.equal(JSON.parse(store.get('B:'+doneKey)).length,30);
// Test a concurrent write: don't falsely close or overwrite durable reasons.
store.set('C:'+cohortKey,batch);
const c=boot('C');
c.run('activeExtraReviewBatch=activeFocusBatch');
store.set('C:'+doneKey,'["rival"]');
assert.equal(c.run('confirmSafeFocusReviewed()'),false);
assert.equal(c.closed(),0);
assert.equal(store.get('C:'+doneKey),'["rival"]');
assert.equal(store.get('C:'+cohortKey),batch);
// Settings callbacks must be installed after the module defines the loader.
const panelTag=html.match(/<details\b[^>]*\bid="igcLiveSettingsPanel"[^>]*>/)?.[0];
assert(panelTag && !/ontoggle\s*=/.test(panelTag),'No eager inline toggle call');
const reloadTag=html.match(/<button\b[^>]*\bid="igcLiveConfigReload"[^>]*>/)?.[0];
assert(reloadTag && !/onclick\s*=/.test(reloadTag));
assert(html.indexOf('window.igcLiveConfigLoad=async function')<html.indexOf('const liveSettingsPanel=document.getElementById'));
let calls=0;const listeners={};
const panel={open:true,addEventListener:(name,fn)=>{listeners[name]=fn}};
const reload={addEventListener:(name,fn)=>{listeners[name]=fn}};
let visible=false;
const settingsContext={actionBridge:true,document:{getElementById:id=>id==='igcLiveSettingsPanel'?panel:id==='page-automations'?{classList:{contains:()=>visible}}:reload},window:{igcLiveConfigLoad:()=>{calls++}}};
vm.runInNewContext(cut('const liveSettingsPanel=document.getElementById','if(actionBridge&&typeof setInterval==="function")'),settingsContext);
assert.equal(calls,0,'Registration must not load an unselected workspace');
listeners.toggle();assert.equal(calls,0,'An initially open hidden panel must not trigger a request');
visible=true;panel.open=false;listeners.toggle();assert.equal(calls,0);
panel.open=true;listeners.toggle();listeners.click();assert.equal(calls,2);
console.log('PASS: v2 cold recovery, 30-review durable commit, offline sync, two-account isolation, restart, concurrent-write refusal and safe settings binding (Node VM adapters).');

const counts={};
vm.createContext(counts);
vm.runInContext(cut('function countsProgressPercentage(', 'window.igcCountsRobotPoll=async function(){'),counts);
assert.equal(counts.countsProgressPercentage(12324,12329),99.96);
assert.equal(counts.countsProgressPercentage(999999,1000000),99.99);
assert.equal(counts.countsProgressPercentage(12329,12329),100);
assert.equal(counts.countsProgressPercentage(0,0),0);
console.log('PASS: exact Profile Counts screenshot percentage and no premature 100%.');
