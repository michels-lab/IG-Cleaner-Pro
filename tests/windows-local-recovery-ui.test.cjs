// Offline exact native Vault script: no Chrome account, server or network.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
const source=fs.readFileSync('tools/ig_cleaner_desktop.py','utf8');
const script=source.split('WINDOWS_RECOVERY_PANEL = r"""')[1].split('"""')[0].split('<script>')[1].split('</script>')[0];
const protectedKey='ig_v13_protected', reviewedKey='ig_v13_done';
const scope={owner:'u_fixture_17',active:'ig_fixture_a',generation:0,verified:true,accounts:[{account_key:'ig_fixture_a'}]};
function harness(initial={},generation=null){
 const data=new Map(Object.entries(initial)), nodes=Object.fromEntries(['save','preview','export','restore','status','import','abandon','history','generation','export-history','history-status','export-live','live-status','compare','compare-status','compare-report','restore-mode','close-preview'].map(x=>[x,{disabled:false,textContent:''}]));
 const state={reload:0,requests:[],confirm:0,failKey:null,pending:null,exported:null,audit:null,restorePending:null,restoreMode:null,revision:'a'.repeat(64),badBegin:false,badFinish:false,failFinish:false,timers:[],intervals:[],blocked:false,failRequest:null,liveReceipt:null,comparison:null,inventory:[],historical:null};
 const p=structuredClone(scope);
 const context={window:{IGC_INSTAGRAM_PROFILES:p,igcAutoSwitchGuard:()=>true},
   location:{hash:'#igc-robot=12345.fixture_capability_token_12345',reload:()=>state.reload++},
   document:{querySelector:()=>({append(){}}),createElement:()=>({querySelector:key=>nodes[key.slice(6,-1)]}),addEventListener(){}},
   localStorage:{getItem:k=>data.get(k)??null,setItem:(k,v)=>{if(k===state.failKey)throw Error('fixture quota');data.set(k,v)},removeItem:k=>data.delete(k)},
   setTimeout(fn,ms){if(ms===1500||ms===250)state.timers.push(fn)},setInterval(fn){state.intervals.push(fn)},clearTimeout(){},AbortController:class{constructor(){this.signal={}}abort(){}},confirm:()=>{state.confirm++;return true;},
   downloadFile:(name,body)=>state.exported=JSON.parse(body),
   fetch:async(url,opt)=>{
     const body=JSON.parse(opt.body);state.requests.push({url,body});
     if(state.pending){const callback=state.pending;state.pending=null;await callback();}
     if(/\/(capture|begin-restore|finish-restore|abandon-restore|adopt-import)$/.test(url)&&body.revision!==state.revision)return {ok:false,json:async()=>({error:'Restore revision changed; preview again.'})};
     if(url.endsWith('/adopt-import')){generation={...JSON.parse(body.raw),digest:'adopted'};return {ok:true,json:async()=>({digest:generation.digest})};}
     if(url.endsWith('/capture')&&state.beforeCaptureReceipt){const callback=state.beforeCaptureReceipt;state.beforeCaptureReceipt=null;callback();}
     if(url.endsWith('/capture-status')&&state.beforeActiveCheck){const callback=state.beforeActiveCheck;state.beforeActiveCheck=null;callback();}
     if(state.failRequest&&url.endsWith(state.failRequest))throw Error('fixture network failure');
     if(url.endsWith('/finish-restore')&&state.failFinish){state.restorePending=null;state.revision='d'.repeat(64);throw Error('fixture lost response');}
     return {ok:true,json:async()=>state.blocked&&(url.endsWith('/preview')||url.endsWith('/capture-status'))?{generation:null,corrupt_newer:1,restore_pending:state.restorePending,restore_revision:state.revision,restore_mode:state.restorePending?(state.restoreMode||'full'):null,restore_blocked:true}:url.endsWith('/generations')?{entries:state.inventory}:url.endsWith('/export-generation')?{generation:state.historical}:url.endsWith('/compare-live')?state.comparison:url.endsWith('/export-live')?{generation:state.liveReceipt||{schema:1,scope:{owner:body.owner,account:body.account},created:'20261209123456000000',digest:'d'.repeat(64),values:body.values}}:url.endsWith('/inspect-import')?{generation:JSON.parse(body.raw),local_digest:generation?.digest||null,restore_revision:state.revision}:url.endsWith('/preview')?{generation,corrupt_newer:0,restore_pending:state.restorePending,restore_revision:state.revision,restore_mode:state.restorePending?(state.restoreMode||'full'):null}:url.endsWith('/capture-status')?{generation:generation&&{digest:generation.digest,created:generation.created,values:Object.fromEntries(Object.entries(generation.values).filter(([k])=>k==='igc_recovery_focus_evidence_v1')),has_counts:Object.hasOwn(generation.values,'igc_recovery_profile_counts_v1')},corrupt_newer:0,restore_pending:state.restorePending,restore_revision:state.revision,restore_mode:state.restorePending?(state.restoreMode||'full'):null}:url.endsWith('/begin-restore')?(state.revision=state.reuseBeginRevision?state.revision:(state.revision==='b'.repeat(64)?'c':'b').repeat(64),state.restorePending=body.generation,state.restoreMode=body.mode,{generation:body.generation,pending:true,mode:state.badBegin?'wrong':body.mode,revision:state.revision}):url.endsWith('/finish-restore')||url.endsWith('/abandon-restore')?(state.restorePending=null,state.restoreMode=null,state.revision='d'.repeat(64),{generation:body.generation,pending:false,mode:state.badFinish?'wrong':body.mode,revision:body.revision}):state.captureReceipt||{digest:'e'.repeat(64),created:'20261209123456000000',scope:{owner:body.owner,account:body.account},revision:body.revision,expected:body.expected,unchanged:false}};
   }
 };
 vm.runInNewContext(script,context);
 return {nodes,state,data,p,context};
}
const doc={schema:1,scope:{owner:scope.owner,account:scope.active},created:'20261209123456000000',digest:'fixture',values:{[protectedKey]:'["fixture_a"]',[reviewedKey]:'["fixture_b"]'}};
(async()=>{
 // Update admission uses the existing real Vault capture and its readback.
 const update=harness(doc.values);
 assert.equal(await update.context.window.igcPrepareWindowsUpdateRecovery(),true);
 assert.equal(update.state.requests.at(-1).url.endsWith('/capture'),true);
 const emptyUpdate=harness({'ig_v69_profile_history':'{"__igcHistoryCompact":3,"rows":[],"dictionary":[]}'});
 assert.equal(await emptyUpdate.context.window.igcPrepareWindowsUpdateRecovery(),true);
 assert.equal(emptyUpdate.state.requests.length,1);
 const missingUpdate=harness({},doc);
 await assert.rejects(()=>missingUpdate.context.window.igcPrepareWindowsUpdateRecovery(),/Update paused/);
 const blockedUpdate=harness(doc.values,doc);
 await blockedUpdate.nodes.preview.onclick();
 await assert.rejects(()=>blockedUpdate.context.window.igcPrepareWindowsUpdateRecovery(),/preview/);
 assert.equal(blockedUpdate.nodes.restore.disabled,false);
 assert.equal(blockedUpdate.state.requests.length,1);
 const staleUpdate=harness(doc.values);
 staleUpdate.state.beforeCaptureReceipt=()=>staleUpdate.p.generation+=2;
 await assert.rejects(()=>staleUpdate.context.window.igcPrepareWindowsUpdateRecovery(),/Update paused/);
 const deniedUpdate=harness(doc.values);
 deniedUpdate.state.failRequest='/capture';
 await assert.rejects(()=>deniedUpdate.context.window.igcPrepareWindowsUpdateRecovery(),/Update paused/);
 const runningUpdate=harness(doc.values);
 runningUpdate.context.window.igcAutoSwitchGuard=()=>false;
 await assert.rejects(()=>runningUpdate.context.window.igcPrepareWindowsUpdateRecovery(),/Pause automations/);
 assert.equal(runningUpdate.state.requests.length,0);
 const h=harness(doc.values);
 await h.nodes.save.onclick();
 assert.equal(h.state.requests.length,2);
 assert.equal(h.state.requests[0].url.endsWith('/capture-status'),true);
 assert.equal(h.state.requests[1].body.expected,null);
 assert.deepEqual(h.state.requests[1].body.values,doc.values);
 assert.equal(h.state.requests[1].body.revision,'a'.repeat(64));
 assert.match(h.nodes.status.textContent,/Verified Windows recovery saved/);
 // Native restore revision changes while the renderer reads durable stores.
 const restoreAba=harness(doc.values);
 restoreAba.context.window.igcWindowsReadDurableSnapshots=async()=>{restoreAba.state.revision='b'.repeat(64);return [];};
 await restoreAba.nodes.save.onclick();
 assert.match(restoreAba.nodes.status.textContent,/revision changed/i);
 assert.equal(restoreAba.state.requests[1].body.revision,'a'.repeat(64));
 // A native response is not permission to claim the current browser state
 // was captured when local bytes changed while the request was in flight.
 const changed=harness(doc.values);
 changed.state.beforeCaptureReceipt=()=>changed.data.set(protectedKey,'["newer"]');
 await changed.nodes.save.onclick();
 assert.match(changed.nodes.status.textContent,/evidence changed/i);
 assert.equal(changed.data.get(protectedKey),'["newer"]');
 for(const receipt of [{digest:'bad'}, {digest:'e'.repeat(64),created:'20261209123456000000',scope:{owner:scope.owner,account:'ig_fixture_b'},revision:'a'.repeat(64),expected:null,unchanged:false}]){
  const bad=harness(doc.values);bad.state.captureReceipt=receipt;await bad.nodes.save.onclick();
  assert.match(bad.nodes.status.textContent,/Unverified capture receipt/);
 }
 const badRevision=harness(doc.values);badRevision.state.revision='invalid';
 await badRevision.nodes.save.onclick();assert.equal(badRevision.state.requests.length,1);
 assert.match(badRevision.nodes.status.textContent,/Invalid recovery revision/);
 const empty=harness({},doc);
 await empty.nodes.preview.onclick();
 empty.nodes.export.onclick();
 assert.deepEqual(empty.state.exported,doc);
 await empty.nodes.restore.onclick();
 assert.equal(empty.state.reload,1);
 assert.equal(empty.data.get(protectedKey),doc.values[protectedKey]);
 const conflict=harness({[protectedKey]:'["newer"]'},doc);
 await conflict.nodes.preview.onclick();await conflict.nodes.restore.onclick();
 assert.equal(conflict.state.reload,0);assert.equal(conflict.state.confirm,0);
 assert.equal(conflict.data.get(protectedKey),'["newer"]');
 // Full restore must never replace a wrong-type empty ledger.
 for(const [key,raw] of [[protectedKey,'{}'],[reviewedKey,'{}'],['ig_v39_action_log','{}'],['ig_v47_pending_requests','{}'],['ig_v15_review_meta','[]'],['ig_v50_pending_snooze_map','[]']]){
  const typed={...doc,values:{...doc.values,[key]:key==='ig_v15_review_meta'||key==='ig_v50_pending_snooze_map'?'{"fixture_a":1}':'["fixture_a"]'}};
  const invalid=harness({[key]:raw},typed);
  await invalid.nodes.preview.onclick();await invalid.nodes.restore.onclick();
  assert.equal(invalid.state.confirm,0,key);assert.equal(invalid.data.get(key),raw);
  assert.equal(invalid.state.requests.some(x=>x.url.endsWith('/begin-restore')),false);
 }
 const emptyFullHistory=harness({'ig_v69_profile_history':'{"__igcHistoryCompact":3,"rows":[],"dictionary":[]}'},{...doc,values:{...doc.values,'ig_v69_profile_history':'{"fixture_a":{"opened":1}}'}});
 await emptyFullHistory.nodes.preview.onclick();await emptyFullHistory.nodes.restore.onclick();
 assert.equal(emptyFullHistory.state.reload,1,emptyFullHistory.nodes.status.textContent);
 const quota=harness({},doc);
 await quota.nodes.preview.onclick();quota.state.failKey=reviewedKey;await quota.nodes.restore.onclick();
 assert.equal(quota.data.size,0);assert.equal(quota.state.reload,0);
 assert.equal(quota.state.restorePending,doc.digest);
 await quota.nodes.preview.onclick();quota.state.failKey=null;await quota.nodes.restore.onclick();
 assert.equal(quota.state.reload,1);assert.equal(quota.state.restorePending,null);
 const aba=harness({},doc);
 await aba.nodes.preview.onclick();
 aba.state.pending=async()=>{aba.p.generation+=2;};
 await aba.nodes.restore.onclick();assert.equal(aba.data.size,0);assert.equal(aba.state.reload,0);
 const stale=harness(doc.values);
 stale.state.pending=async()=>{stale.p.generation+=2;};
 await stale.nodes.save.onclick();assert.equal(stale.state.requests.length,1);
 const imported=harness({});
 imported.nodes.import.files=[{size:100,text:async()=>JSON.stringify(doc)}];
 await imported.nodes.import.onchange();
 assert.equal(imported.data.size,0);
 assert.equal(imported.state.requests[0].url.endsWith('/inspect-import'),true);
 await imported.nodes.restore.onclick();
 assert.equal(imported.state.requests.some(x=>x.url.endsWith('/adopt-import')),true);
 assert.equal(imported.state.reload,1);
 assert.equal(imported.data.get(protectedKey),doc.values[protectedKey]);
 const archived={...doc,values:{...doc.values,igc_recovery_focus_evidence_v1:'{"rows":[["fixture"]]}'}};
 const focus=harness({},archived);
 await focus.nodes.preview.onclick();await focus.nodes.restore.onclick();
 assert.equal(focus.data.has('ig_v68_active_focus_batch'),false);
 assert.equal(focus.data.has('igc_recovery_focus_evidence_v1'),false);
 const interrupted=harness({},doc);
 interrupted.state.restorePending=doc.digest;
 await interrupted.nodes.save.onclick();
 assert.equal(interrupted.state.requests.length,2);
 assert.equal(interrupted.state.requests[0].url.endsWith('/capture-status'),true);
 assert.equal(interrupted.state.requests[1].url.endsWith('/preview'),true);
 assert.equal(interrupted.nodes.abandon.disabled,false);
 await interrupted.nodes.abandon.onclick();
 assert.equal(interrupted.state.restorePending,null);
 assert.equal(interrupted.data.size,0);
 const lost=harness({},doc);
 await lost.nodes.preview.onclick();lost.state.failFinish=true;await lost.nodes.restore.onclick();
 assert.equal(lost.data.get(protectedKey),doc.values[protectedKey]);
 assert.equal(lost.data.get(reviewedKey),doc.values[reviewedKey]);
 assert.equal(lost.state.reload,0);
 assert.match(lost.nodes.status.textContent,/completion is uncertain/);
 const startup=harness({},doc);
 startup.state.restorePending=doc.digest;
 await startup.state.timers[0]();
 await Promise.resolve();await Promise.resolve();await Promise.resolve();await Promise.resolve();
 assert.equal(startup.state.requests[0].url.endsWith('/capture-status'),true);

 const countsKey='igc_recovery_profile_counts_v1';
 const countRow={username:'fixture_a',followers:'42',following:'3',checked_at:'2026-12-09T12:00:00Z',status:'ok',source:'fixture',approximate:false};
 const counts={latest:[countRow],history:[countRow]};
 const withCounts={...doc,values:{...doc.values,[countsKey]:JSON.stringify(counts)}};
 const recovered=harness({},withCounts);
 let storedCounts={latest:[],history:[]};
 recovered.context.window.igcWindowsReadDurableCounts=async()=>storedCounts;
 recovered.context.window.igcWindowsMergeCounts=async(payload)=>{assert.deepEqual(JSON.parse(JSON.stringify(payload)),counts);storedCounts=counts;return {latest:['fixture_a'],history:[['fixture_a',countRow.checked_at,'42','3']]}};
 await recovered.nodes.preview.onclick();await recovered.nodes.restore.onclick();
 assert.equal(recovered.state.reload,1,recovered.nodes.status.textContent);
 assert.equal(recovered.data.has(countsKey),false);
 assert.deepEqual(recovered.state.requests.find(x=>x.url.endsWith('/finish-restore')).body.counts_receipt,{latest:['fixture_a'],history:[['fixture_a',countRow.checked_at,'42','3']]});
 const failedCounts=harness({},withCounts);
 failedCounts.context.window.igcWindowsReadDurableCounts=async()=>({latest:[],history:[]});
 failedCounts.context.window.igcWindowsMergeCounts=async()=>{throw Error('fixture counts conflict')};
 await failedCounts.nodes.preview.onclick();await failedCounts.nodes.restore.onclick();
 assert.equal(failedCounts.state.reload,0);
 assert.equal(failedCounts.state.restorePending,doc.digest);
 assert.equal(failedCounts.data.size,0);
 const captureCounts=harness(doc.values);
 captureCounts.context.window.igcWindowsReadDurableCounts=async()=>counts;
 await captureCounts.nodes.save.onclick();
 assert.deepEqual(JSON.parse(captureCounts.state.requests.find(x=>x.url.endsWith('/capture')).body.values[countsKey]),counts);

 const snapshotKey='igc_recovery_relation_snapshots_v1';
 const combined={...withCounts,values:{...withCounts.values,[snapshotKey]:'[]'}};
 const crossed=harness({},combined);
 let calledCounts=0;
 crossed.context.window.igcWindowsReadDurableSnapshots=async()=>[];
 crossed.context.window.igcWindowsReadDurableCounts=async()=>({latest:[],history:[]});
 crossed.context.window.igcWindowsMergeSnapshots=async()=>{crossed.p.generation+=2;return [];};
 crossed.context.window.igcWindowsMergeCounts=async()=>{calledCounts++;return null;};
 await crossed.nodes.preview.onclick();await crossed.nodes.restore.onclick();
 assert.equal(calledCounts,0);
 assert.equal(crossed.state.reload,0);
 assert.equal(crossed.state.restorePending,doc.digest);
 assert.equal(crossed.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 const stopped=harness({},combined);
 stopped.context.window.igcWindowsReadDurableSnapshots=async()=>[];
 stopped.context.window.igcWindowsReadDurableCounts=async()=>({latest:[],history:[]});
 stopped.context.window.igcWindowsMergeSnapshots=async()=>{stopped.context.window.igcAutoSwitchGuard=()=>false;return [];};
 stopped.context.window.igcWindowsMergeCounts=async()=>{calledCounts++;return null;};
 await stopped.nodes.preview.onclick();await stopped.nodes.restore.onclick();
 assert.equal(calledCounts,0);
 assert.equal(stopped.state.restorePending,doc.digest);
 assert.equal(stopped.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 const conflicting=harness({},withCounts);
 conflicting.context.window.igcWindowsReadDurableCounts=async()=>({latest:[{...countRow,source:'different'}],history:[countRow]});
 conflicting.context.window.igcWindowsMergeCounts=async()=>{throw Error('must not write');};
 await conflicting.nodes.preview.onclick();await conflicting.nodes.restore.onclick();
 assert.equal(conflicting.state.confirm,0);
 assert.equal(conflicting.data.size,0);
 assert.equal(conflicting.state.requests.some(x=>x.url.endsWith('/begin-restore')),false);
 const lying=harness({},withCounts);
 lying.context.window.igcWindowsReadDurableCounts=async()=>({latest:[],history:[]});
 lying.context.window.igcWindowsMergeCounts=async()=>({latest:['fixture_a'],history:[['fixture_a',countRow.checked_at,'42','3']]});
 await lying.nodes.preview.onclick();await lying.nodes.restore.onclick();
 assert.equal(lying.state.reload,0);
 assert.equal(lying.state.restorePending,doc.digest);
 assert.equal(lying.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 const auditKey='igc_recovery_audit_events_v1';
 const event={id:'a',action:'reviewed',ts:1,decision:'keep'};
 const withAudit={...doc,values:{...doc.values,[auditKey]:JSON.stringify([event])}};
 const audit=harness({},withAudit);
 let durableAudit=[];
 audit.context.window.igcWindowsReadDurableAudit=async()=>durableAudit;
 audit.context.window.igcAuditMergeRemoteEvents=async()=>{durableAudit=[{decision:'keep',ts:1,action:'reviewed',id:'a'}];return {ok:true};};
 await audit.nodes.preview.onclick();await audit.nodes.restore.onclick();
 assert.equal(audit.state.reload,1,audit.nodes.status.textContent);
 assert.deepEqual(audit.state.requests.find(x=>x.url.endsWith('/finish-restore')).body.durable_readback[auditKey],[event]);
 // Full mode must stop on an external ledger or Focus change while a
 // durable store is awaiting completion. Do not roll back over that writer.
 for(const [key,raw] of [['ig_v47_pending_requests','[["fixture_current",1]]'],['ig_v68_active_focus_batch','{"fixture_active":true}'],[protectedKey,'["fixture_changed"]']]){
  const driftFull=harness({}, {...withAudit,values:{...withAudit.values,[snapshotKey]:'[]'}});
  let snapshotWrites=0;
  driftFull.context.window.igcWindowsReadDurableAudit=async()=>[];
  driftFull.context.window.igcWindowsReadDurableSnapshots=async()=>[];
  driftFull.context.window.igcAuditMergeRemoteEvents=async()=>{driftFull.data.set(key,raw);return {ok:true};};
  driftFull.context.window.igcWindowsMergeSnapshots=async()=>{snapshotWrites++;};
  await driftFull.nodes.preview.onclick();await driftFull.nodes.restore.onclick();
  assert.equal(snapshotWrites,0,key);assert.equal(driftFull.data.get(key),raw,key);
  assert.equal(driftFull.state.restorePending,doc.digest);
  assert.equal(driftFull.state.reload,0);
  assert.equal(driftFull.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 }
 const carry=harness(doc.values,archived);
 await carry.nodes.save.onclick();
 assert.equal(carry.state.requests.find(x=>x.url.endsWith('/capture')).body.values.igc_recovery_focus_evidence_v1,archived.values.igc_recovery_focus_evidence_v1);
 const emptyCounts=harness(doc.values,withCounts);
 emptyCounts.context.window.igcWindowsReadDurableCounts=async()=>({latest:[],history:[]});
 await emptyCounts.nodes.save.onclick();
 assert.deepEqual(JSON.parse(emptyCounts.state.requests.find(x=>x.url.endsWith('/capture')).body.values[countsKey]),{latest:[],history:[]});
 const over=harness({});
 over.nodes.import.files=[{size:32*1024*1024+64*1024+1,text:async()=>{throw Error('must not read oversized file');}}];
 await over.nodes.import.onchange();assert.equal(over.state.requests.length,0);
 assert.match(over.nodes.status.textContent,/exceeds/);
 const older={...doc,digest:'a'.repeat(64),created:'20261209110000000000'};
 const archive=harness({},doc);
 archive.state.inventory=[{digest:older.digest,created:older.created,status:'verified',ledgers:2},{digest:null,created:'20261209120000000000',status:'unreadable',ledgers:null}];
 archive.state.historical=older;
 await archive.nodes.preview.onclick();
 await archive.nodes.history.onclick();
 assert.match(archive.nodes['history-status'].textContent,/1 unreadable/);
 archive.nodes.generation.value=older.digest;archive.nodes.generation.onchange();
 assert.equal(archive.nodes['export-history'].disabled,false);
 await archive.nodes['export-history'].onclick();
 assert.deepEqual(archive.state.exported,older);
 assert.equal(archive.data.size,0);
 assert.equal(archive.nodes.restore.disabled,false);
 assert.equal(archive.state.requests.some(x=>x.url.endsWith('/begin-restore')),false);
 archive.nodes.export.onclick();assert.deepEqual(archive.state.exported,doc);
 const drift=harness({},doc);
 drift.state.inventory=archive.state.inventory;drift.state.historical=older;
 await drift.nodes.history.onclick();drift.nodes.generation.value=older.digest;drift.nodes.generation.onchange();
 drift.state.pending=async()=>{drift.p.generation+=2;};
 await drift.nodes['export-history'].onclick();
 assert.equal(drift.state.exported,null);
 assert.equal(drift.nodes['export-history'].disabled,true);
 const staleArchive=harness({},doc);
 staleArchive.state.inventory=archive.state.inventory;staleArchive.state.historical={...older,digest:'b'.repeat(64)};
 await staleArchive.nodes.history.onclick();staleArchive.nodes.generation.value=older.digest;staleArchive.nodes.generation.onchange();
 await staleArchive.nodes['export-history'].onclick();
 assert.equal(staleArchive.state.exported,null);
 assert.match(staleArchive.nodes['history-status'].textContent,/changed/);
 for(const bad of [{...older,schema:2},{...older,values:null},{...older,values:{[protectedKey]:'[]'}},{...older,values:{[protectedKey]:[],[reviewedKey]:'[]'}}]){
    const malformed=harness({},doc);
    malformed.state.inventory=archive.state.inventory;malformed.state.historical=bad;
    await malformed.nodes.history.onclick();malformed.nodes.generation.value=older.digest;malformed.nodes.generation.onchange();
    await malformed.nodes['export-history'].onclick();
    assert.equal(malformed.state.exported,null);
    assert.equal(malformed.nodes['export-history'].disabled,true);
    assert.equal(malformed.state.requests.some(x=>x.url.endsWith('/begin-restore')),false);
  }
  const historicalWrongScope=harness({},doc);
 historicalWrongScope.state.inventory=archive.state.inventory;
 historicalWrongScope.state.historical={...older,scope:{owner:scope.owner,account:'ig_other'}};
 await historicalWrongScope.nodes.history.onclick();
 historicalWrongScope.nodes.generation.value=older.digest;
 historicalWrongScope.nodes.generation.onchange();
 await historicalWrongScope.nodes['export-history'].onclick();
 assert.equal(historicalWrongScope.state.exported,null);
 const blocked=harness({},doc);
 blocked.state.blocked=true;blocked.state.restorePending='b'.repeat(64);
 await blocked.nodes.save.onclick();
 assert.match(blocked.nodes.status.textContent,/Interrupted restore is blocked/);
 assert.equal(blocked.nodes.restore.disabled,true);
 assert.equal(blocked.nodes.export.disabled,true);
 assert.equal(blocked.nodes.abandon.disabled,false);
 assert.equal(blocked.state.requests.length,1);
 await blocked.state.intervals[0]();
 assert.equal(blocked.state.requests.length,1);
 blocked.context.window.igcAutoSwitchGuard=()=>false;
 await blocked.nodes.abandon.onclick();
 assert.equal(blocked.state.confirm,0);
 assert.equal(blocked.state.restorePending,'b'.repeat(64));
 blocked.context.window.igcAutoSwitchGuard=()=>true;
 await blocked.nodes.abandon.onclick();
 assert.equal(blocked.state.restorePending,null);
 assert.equal(blocked.data.size,0);
 const switched=harness(doc.values,doc);
 await switched.nodes.preview.onclick();
 switched.p.accounts.push({account_key:'ig_fixture_b'});
 switched.p.active='ig_fixture_b';switched.p.generation++;
 await switched.state.intervals[0]();
 assert.equal(switched.nodes.restore.disabled,true);
 assert.equal(switched.nodes.export.disabled,true);
 assert.equal(switched.state.requests.at(-1).body.account,'ig_fixture_b');
 assert.equal(switched.state.requests.at(-1).url.endsWith('/capture'),true);
 const failedA=harness(doc.values);
 failedA.state.failRequest='/capture-status';
 await failedA.nodes.save.onclick();
 assert.match(failedA.nodes.status.textContent,/fixture network failure/);
 await failedA.state.intervals[0]();
 assert.equal(failedA.state.requests.length,1);
 failedA.p.accounts.push({account_key:'ig_fixture_b'});
 failedA.p.active='ig_fixture_b';failedA.p.generation++;
 failedA.state.failRequest=null;
 await failedA.state.intervals[0]();
 assert.equal(failedA.state.requests.length,3);
 assert.equal(failedA.state.requests.at(-1).body.account,'ig_fixture_b');
 assert.match(failedA.nodes.status.textContent,/Verified Windows recovery saved/);
 const stalePending=harness({},doc);
 stalePending.state.blocked=true;stalePending.state.restorePending='c'.repeat(64);
 await stalePending.nodes.preview.onclick();
 stalePending.p.generation+=2;
 await stalePending.nodes.abandon.onclick();
 assert.equal(stalePending.state.confirm,0);
 assert.equal(stalePending.state.restorePending,'c'.repeat(64));
 // A conflict can be exported without any mutation or adoption. The
 // selected saved recovery still exports its original verified document.
 const live=harness({[protectedKey]:'["different"]',[reviewedKey]:'["fixture_b"]'},doc);
 await live.nodes.preview.onclick();
 await live.nodes['export-live'].onclick();
 assert.equal(live.state.requests.at(-1).url.endsWith('/export-live'),true);
 assert.equal(live.state.requests.at(-1).body.values[protectedKey],'["different"]');
 assert.equal(live.state.exported.values[protectedKey],'["different"]');
 assert.match(live.nodes['live-status'].textContent,/1 matching, 0 current-only, 0 saved-only, 1 different/);
 assert.equal(live.nodes.restore.disabled,false);
 assert.equal(live.state.requests.some(x=>/\/(capture|adopt-import|begin-restore)$/.test(x.url)),false);
 live.nodes.export.onclick();assert.deepEqual(live.state.exported,doc);
 const blockedLive=harness(doc.values,doc);
 blockedLive.state.blocked=true;blockedLive.state.restorePending='b'.repeat(64);
 await blockedLive.nodes.preview.onclick();
 await blockedLive.nodes['export-live'].onclick();
 assert.equal(blockedLive.state.exported.values[protectedKey],doc.values[protectedKey]);
 assert.equal(blockedLive.state.restorePending,'b'.repeat(64));
 assert.equal(blockedLive.nodes.abandon.disabled,false);
 assert.equal(blockedLive.nodes.restore.disabled,true);
 for(const receipt of [
  {...doc,digest:'d'.repeat(64),scope:{owner:scope.owner,account:'ig_other'}},
  {...doc,digest:'d'.repeat(64),values:{[protectedKey]:'["tampered"]'}},
  {...doc,digest:'d'.repeat(64),schema:2},
  {...doc,digest:'bad'}
 ]){
  const bad=harness(doc.values,doc);bad.state.liveReceipt=receipt;
  await bad.nodes['export-live'].onclick();
  assert.equal(bad.state.exported,null);
  assert.match(bad.nodes['live-status'].textContent,/receipt differs/);
 }
 const liveDrift=harness(doc.values,doc);
 liveDrift.state.pending=async()=>{liveDrift.p.generation+=2;};
 await liveDrift.nodes['export-live'].onclick();
 assert.equal(liveDrift.state.exported,null);
 assert.equal(liveDrift.state.requests.length,1);
 const liveMutation=harness(doc.values,doc);
 liveMutation.state.pending=async()=>liveMutation.data.set(protectedKey,'["newer"]');
 await liveMutation.nodes['export-live'].onclick();
 assert.equal(liveMutation.state.exported,null);
 assert.match(liveMutation.nodes['live-status'].textContent,/evidence changed/);
 const liveArchived=harness(doc.values,archived);
 await liveArchived.nodes.preview.onclick();await liveArchived.nodes['export-live'].onclick();
 assert.equal(Object.hasOwn(liveArchived.state.exported.values,'igc_recovery_focus_evidence_v1'),false);
 const readDrift=harness(doc.values);
 let fingerprint='before';
 readDrift.context.window.igcWindowsSnapshotFingerprint=()=>fingerprint;
 readDrift.context.window.igcWindowsReadDurableSnapshots=async()=>{fingerprint='after';return [];};
 await readDrift.nodes.save.onclick();
 assert.equal(readDrift.state.requests.length,1);
 assert.match(readDrift.nodes.status.textContent,/evidence changed/);
 const compareDoc={...doc,digest:'e'.repeat(64)};
 const comparison={schema:1,scope:compareDoc.scope,saved_digest:compareDoc.digest,rows:[
  {ledger:protectedKey,part:'records',mode:'indexed',current_present:true,saved_present:true,same:0,current_only:1,saved_only:1,changed:0,examples:{current_only:['fixture_c'],saved_only:['fixture_a'],changed:[]}},
  {ledger:'igc_recovery_focus_evidence_v1',part:'opaque',mode:'archive-only',current_present:false,saved_present:true}
 ]};
 const cmp=harness({[protectedKey]:'["fixture_c"]'},compareDoc);
 cmp.state.comparison=comparison;
 await cmp.nodes.preview.onclick();await cmp.nodes.compare.onclick();
 assert.equal(cmp.state.requests.at(-1).url.endsWith('/compare-live'),true);
 assert.equal(cmp.state.requests.at(-1).body.generation,compareDoc.digest);
 assert.match(cmp.nodes['compare-report'].textContent,/Protected profiles: 0 matching · 1 current only · 1 saved only · 0 different/);
 assert.match(cmp.nodes['compare-report'].textContent,/fixture_c/);
 assert.match(cmp.nodes['compare-report'].textContent,/archive only/);
 assert.equal(cmp.nodes.restore.disabled,false);
 assert.equal(cmp.data.get(protectedKey),'["fixture_c"]');
 assert.equal(cmp.state.exported,null);
 cmp.p.generation+=2;await cmp.state.intervals[0]();
 assert.equal(cmp.nodes['compare-report'].textContent,'');
 for(const bad of [{...comparison,saved_digest:'f'.repeat(64)},{...comparison,scope:{owner:scope.owner,account:'ig_other'}},
   {...comparison,rows:[{...comparison.rows[0],changed:-1}]},{...comparison,rows:[{...comparison.rows[0],examples:{changed:['<script>']}}]},
   {...comparison,rows:[comparison.rows[0],comparison.rows[0]]},
   {...comparison,rows:[{...comparison.rows[1],ledger:reviewedKey}]},
   {...comparison,rows:[{...comparison.rows[0],ledger:'igc_recovery_audit_events_v1'}]}]){
   const c=harness(doc.values,compareDoc);c.state.comparison=bad;
   await c.nodes.preview.onclick();await c.nodes.compare.onclick();
   assert.equal(c.nodes['compare-report'].textContent,'');
   assert.match(c.nodes['compare-status'].textContent,/Comparison unavailable/);
 }
 const historicalCmp=harness(doc.values,doc);
 historicalCmp.state.inventory=[{digest:compareDoc.digest,created:compareDoc.created,status:'verified',ledgers:2}];
 historicalCmp.state.comparison=comparison;
 await historicalCmp.nodes.history.onclick();
 historicalCmp.nodes.generation.value=compareDoc.digest;historicalCmp.nodes.generation.onchange();
 await historicalCmp.nodes.compare.onclick();
 assert.match(historicalCmp.nodes['compare-report'].textContent,/Protected profiles/);
 assert.equal(historicalCmp.nodes.restore.disabled,true);
 const staleCmp=harness(doc.values,compareDoc);staleCmp.state.comparison=comparison;
 await staleCmp.nodes.preview.onclick();staleCmp.state.pending=async()=>{staleCmp.p.generation+=2;};
 await staleCmp.nodes.compare.onclick();
 assert.equal(staleCmp.nodes['compare-report'].textContent,'');
 // Independent evidence modes never touch current conflicting ordinary
 // ledgers and never activate Focus. Exact mode persists through a retry.
 const auditRow={id:'manual_1',action:'reviewed',ts:1};
 const independent={...withCounts,values:{...withCounts.values,[auditKey]:JSON.stringify([auditRow]),[snapshotKey]:'[{"id":"rel_a"}]'}};
 const local={[protectedKey]:'["different"]',[reviewedKey]:'["live"]','ig_v68_active_focus_batch':'{"live":true}'};
 const isolated=harness(local,independent);
 let auditStored=[],auditWrites=0,snapshotWrites=0,countWrites=0;
 isolated.context.window.igcWindowsReadDurableAudit=async()=>auditStored;
 isolated.context.window.igcAuditMergeRemoteEvents=async rows=>{auditWrites++;auditStored=rows;return {ok:true};};
 isolated.context.window.igcWindowsMergeSnapshots=async()=>{snapshotWrites++;};
 isolated.context.window.igcWindowsMergeCounts=async()=>{countWrites++;};
 await isolated.nodes.preview.onclick();
 isolated.nodes['restore-mode'].value='audit-only';
 await isolated.nodes.restore.onclick();
 assert.equal(isolated.state.reload,1,isolated.nodes.status.textContent);
 assert.equal(auditWrites,1);assert.equal(snapshotWrites,0);assert.equal(countWrites,0);
 assert.deepEqual(Object.fromEntries(isolated.data),local);
 const proof=isolated.state.requests.find(x=>x.url.endsWith('/finish-restore')).body;
 assert.equal(proof.mode,'audit-only');assert.deepEqual(proof.values,{});
 assert.deepEqual(proof.durable_readback,{[auditKey]:[auditRow]});
 const retryMode=harness(local,independent);
 let stored=[],failOnce=true;
 retryMode.context.window.igcWindowsReadDurableAudit=async()=>stored;
 retryMode.context.window.igcAuditMergeRemoteEvents=async rows=>{stored=rows;if(failOnce){failOnce=false;throw Error('fixture audit interruption');}return {ok:true};};
 await retryMode.nodes.preview.onclick();retryMode.nodes['restore-mode'].value='audit-only';
 await retryMode.nodes.restore.onclick();
 assert.equal(retryMode.state.restorePending,doc.digest);assert.equal(retryMode.state.restoreMode,'audit-only');
 assert.equal(retryMode.nodes['restore-mode'].disabled,true);assert.equal(retryMode.nodes['close-preview'].disabled,true);
 await retryMode.nodes.preview.onclick();assert.equal(retryMode.nodes['restore-mode'].value,'audit-only');
 await retryMode.nodes.restore.onclick();assert.equal(retryMode.state.reload,1);
 assert.deepEqual(Object.fromEntries(retryMode.data),local);
 const isolatedSnapshots=harness(local,independent);
 let snapshotsStored=[];
 isolatedSnapshots.context.window.igcWindowsReadDurableSnapshots=async()=>snapshotsStored;
 isolatedSnapshots.context.window.igcWindowsMergeSnapshots=async rows=>{snapshotsStored=rows;};
 isolatedSnapshots.context.window.igcAuditMergeRemoteEvents=async()=>{throw Error('must not touch audit');};
 isolatedSnapshots.context.window.igcWindowsMergeCounts=async()=>{throw Error('must not touch counts');};
 await isolatedSnapshots.nodes.preview.onclick();isolatedSnapshots.nodes['restore-mode'].value='snapshots-only';
 await isolatedSnapshots.nodes.restore.onclick();
 assert.equal(isolatedSnapshots.state.reload,1,isolatedSnapshots.nodes.status.textContent);
 assert.deepEqual(Object.fromEntries(isolatedSnapshots.data),local);
 assert.deepEqual(isolatedSnapshots.state.requests.find(x=>x.url.endsWith('/finish-restore')).body.durable_readback,{[snapshotKey]:[{id:'rel_a'}]});
 const isolatedCounts=harness(local,independent);
 let isolatedCountRows={latest:[],history:[]};
 isolatedCounts.context.window.igcWindowsReadDurableCounts=async()=>isolatedCountRows;
 isolatedCounts.context.window.igcWindowsMergeCounts=async rows=>{isolatedCountRows=rows;};
 isolatedCounts.context.window.igcWindowsMergeSnapshots=async()=>{throw Error('must not touch snapshots');};
 isolatedCounts.context.window.igcAuditMergeRemoteEvents=async()=>{throw Error('must not touch audit');};
 await isolatedCounts.nodes.preview.onclick();isolatedCounts.nodes['restore-mode'].value='counts-only';
 await isolatedCounts.nodes.restore.onclick();
 assert.equal(isolatedCounts.state.reload,1,isolatedCounts.nodes.status.textContent);
 assert.deepEqual(Object.fromEntries(isolatedCounts.data),local);
 assert.deepEqual(isolatedCounts.state.requests.find(x=>x.url.endsWith('/finish-restore')).body.durable_readback,{[countsKey]:counts});
 const abandonMode=harness(local,independent);
 abandonMode.state.restorePending=doc.digest;abandonMode.state.restoreMode='audit-only';
 await abandonMode.nodes.preview.onclick();
 assert.equal(abandonMode.nodes['restore-mode'].value,'audit-only');
 await abandonMode.nodes.abandon.onclick();
 assert.equal(abandonMode.state.requests.at(-1).body.mode,'audit-only');
 assert.equal(abandonMode.state.restorePending,null);
 assert.deepEqual(Object.fromEntries(abandonMode.data),local);
 const staleAbandon=harness(local,independent);
 staleAbandon.state.restorePending=doc.digest;staleAbandon.state.restoreMode='audit-only';staleAbandon.state.badFinish=true;
 await staleAbandon.nodes.preview.onclick();await staleAbandon.nodes.abandon.onclick();
 assert.match(staleAbandon.nodes.status.textContent,/Abandon receipt differs/);
 assert.equal(staleAbandon.nodes['close-preview'].disabled,true);
 assert.deepEqual(Object.fromEntries(staleAbandon.data),local);
 const conflictIndependent=harness(local,independent);
 conflictIndependent.context.window.igcWindowsReadDurableAudit=async()=>[{...auditRow,action:'different'}];
 conflictIndependent.context.window.igcAuditMergeRemoteEvents=async()=>{throw Error('unexpected audit write');};
 await conflictIndependent.nodes.preview.onclick();conflictIndependent.nodes['restore-mode'].value='audit-only';
 await conflictIndependent.nodes.restore.onclick();
 assert.equal(conflictIndependent.state.confirm,0);assert.equal(conflictIndependent.state.restorePending,null);
 assert.match(conflictIndependent.nodes.status.textContent,/conflicting durable evidence/);
 assert.deepEqual(Object.fromEntries(conflictIndependent.data),local);
 const changedOrdinary=harness(local,independent);
 changedOrdinary.context.window.igcWindowsReadDurableAudit=async()=>[];
 changedOrdinary.context.window.igcAuditMergeRemoteEvents=async()=>{changedOrdinary.data.set(protectedKey,'["later"]');return {ok:true};};
 await changedOrdinary.nodes.preview.onclick();changedOrdinary.nodes['restore-mode'].value='audit-only';
 await changedOrdinary.nodes.restore.onclick();
 assert.equal(changedOrdinary.data.get(protectedKey),'["later"]');assert.equal(changedOrdinary.state.reload,0);
 assert.equal(changedOrdinary.state.restoreMode,'audit-only');
 assert.equal(changedOrdinary.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 const badBegin=harness({},doc);badBegin.state.badBegin=true;
 await badBegin.nodes.preview.onclick();await badBegin.nodes.restore.onclick();
 assert.equal(badBegin.data.size,0);assert.equal(badBegin.state.reload,0);assert.match(badBegin.nodes.status.textContent,/intent receipt differs/);
 const badFinish=harness({},doc);badFinish.state.badFinish=true;
 await badFinish.nodes.preview.onclick();await badFinish.nodes.restore.onclick();
 assert.equal(badFinish.data.get(protectedKey),doc.values[protectedKey]);assert.equal(badFinish.state.reload,0);
 assert.match(badFinish.nodes.status.textContent,/completion is uncertain/);
 const sameResume=harness({},doc);
 sameResume.state.restorePending=doc.digest;sameResume.state.restoreMode='full';sameResume.state.reuseBeginRevision=true;
 await sameResume.nodes.preview.onclick();await sameResume.nodes.restore.onclick();
 assert.equal(sameResume.data.size,0);assert.equal(sameResume.state.reload,0);
 assert.match(sameResume.nodes.status.textContent,/intent receipt differs/);
 assert.equal(sameResume.state.restorePending,doc.digest);
 const freshResume=harness({},doc);
 freshResume.state.restorePending=doc.digest;freshResume.state.restoreMode='full';
 const previousRevision=freshResume.state.revision;
 await freshResume.nodes.preview.onclick();await freshResume.nodes.restore.onclick();
 assert.equal(freshResume.state.reload,1,freshResume.nodes.status.textContent);
 const terminal=freshResume.state.requests.find(x=>x.url.endsWith('/finish-restore')).body;
 assert.notEqual(terminal.revision,previousRevision);
 const lateBegin=harness({},doc);
 await lateBegin.nodes.preview.onclick();
 lateBegin.state.beforeActiveCheck=()=>{lateBegin.state.revision='e'.repeat(64);};
 await lateBegin.nodes.restore.onclick();
 assert.equal(lateBegin.data.size,0);assert.equal(lateBegin.state.reload,0);
 assert.match(lateBegin.nodes.status.textContent,/revision changed/);
 const lateAudit=harness({},withAudit);
 let lateAuditRows=[];
 lateAudit.context.window.igcWindowsReadDurableAudit=async()=>lateAuditRows;
 lateAudit.context.window.igcAuditMergeRemoteEvents=async rows=>{lateAuditRows=rows;lateAudit.state.revision='e'.repeat(64);throw Error('fixture stale audit callback');};
 await lateAudit.nodes.preview.onclick();await lateAudit.nodes.restore.onclick();
 assert.equal(lateAudit.data.get(protectedKey),doc.values[protectedKey]);
 assert.equal(lateAudit.state.reload,0);
 assert.equal(lateAudit.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 assert.match(lateAudit.nodes.status.textContent,/Restore interrupted/);
 const staleSelection=harness({},doc);
 await staleSelection.nodes.preview.onclick();staleSelection.state.revision='e'.repeat(64);
 await staleSelection.nodes.restore.onclick();
 assert.equal(staleSelection.data.size,0);assert.equal(staleSelection.state.confirm,0);
 assert.equal(staleSelection.state.requests.some(x=>x.url.endsWith('/begin-restore')),false);
 const staleTerminal=harness({},doc);
 staleTerminal.state.restorePending=doc.digest;staleTerminal.state.restoreMode='full';
 await staleTerminal.nodes.preview.onclick();staleTerminal.state.revision='f'.repeat(64);
 await staleTerminal.nodes.abandon.onclick();
 assert.equal(staleTerminal.state.restorePending,doc.digest);
 assert.match(staleTerminal.nodes.status.textContent,/revision changed/);
 const reviewMeta='ig_v15_review_meta',pendingOpened='ig_v47_pending_opened',pendingMeta='ig_v50_pending_review_meta',profileHistory='ig_v69_profile_history',pendingRaw='ig_v47_pending_requests';
 const ordinaryDoc={...independent,values:{...independent.values,[reviewMeta]:'{"fixture_b":{"reviewedAt":1}}',[pendingOpened]:'["fixture_pending","fixture_unconfirmed"]',[pendingMeta]:'{"fixture_pending":{"reviewedAt":2}}',[profileHistory]:'{"fixture_b":{"opened":2}}',[pendingRaw]:'["stale_pending"]'}};
 const ordinaryCases={
  'protected-only':[protectedKey],
  'review-decisions-only':[protectedKey,reviewedKey,reviewMeta],
  'pending-review-only':[pendingOpened,pendingMeta],
  'profile-history-only':[profileHistory]
 };
 for(const [mode,selectedKeys] of Object.entries(ordinaryCases)){
  const unrelated={[pendingRaw]:'["current_pending"]','ig_v68_active_focus_batch':'{"live":true}'};
  if(!selectedKeys.includes(protectedKey))unrelated[protectedKey]='["live_protection"]';
  if(!selectedKeys.includes(reviewedKey))unrelated[reviewedKey]='["live_review"]';
  const test=harness(unrelated,ordinaryDoc);
  test.context.window.igcWindowsMergeCounts=async()=>{throw Error('unexpected durable store write');};
  test.context.window.igcAuditMergeRemoteEvents=async()=>{throw Error('unexpected durable store write');};
  test.context.window.igcWindowsMergeSnapshots=async()=>{throw Error('unexpected durable store write');};
  await test.nodes.preview.onclick();test.nodes['restore-mode'].value=mode;
  await test.nodes.restore.onclick();
  assert.equal(test.state.reload,1,test.nodes.status.textContent);
  const selected=Object.fromEntries(selectedKeys.map(key=>[key,ordinaryDoc.values[key]]));
  assert.deepEqual(Object.fromEntries(test.data),{...unrelated,...selected});
  const result=test.state.requests.find(x=>x.url.endsWith('/finish-restore')).body;
  assert.deepEqual(result.values,selected);assert.deepEqual(result.durable_readback,{});
  assert.equal(result.mode,mode);
  const conflict=harness({...unrelated,[selectedKeys.at(-1)]:'["conflicting"]'},ordinaryDoc);
  await conflict.nodes.preview.onclick();conflict.nodes['restore-mode'].value=mode;await conflict.nodes.restore.onclick();
  assert.equal(conflict.state.confirm,0);assert.equal(conflict.state.restorePending,null);
  assert.equal(conflict.data.get(selectedKeys.at(-1)),'["conflicting"]');
 }
 const missingGroup=harness({},doc);
 await missingGroup.nodes.preview.onclick();missingGroup.nodes['restore-mode'].value='review-decisions-only';
 await missingGroup.nodes.restore.onclick();assert.equal(missingGroup.state.confirm,0);
 const groupQuota=harness({},ordinaryDoc);
 await groupQuota.nodes.preview.onclick();groupQuota.nodes['restore-mode'].value='review-decisions-only';groupQuota.state.failKey=reviewMeta;
 await groupQuota.nodes.restore.onclick();
 assert.equal(groupQuota.data.size,0);assert.equal(groupQuota.state.restoreMode,'review-decisions-only');
 await groupQuota.nodes.preview.onclick();groupQuota.state.failKey=null;await groupQuota.nodes.restore.onclick();
 assert.equal(groupQuota.state.reload,1);
 assert.equal(groupQuota.data.get(reviewMeta),ordinaryDoc.values[reviewMeta]);
 const wrongEmpty=harness({[reviewMeta]:'[]'},ordinaryDoc);
 await wrongEmpty.nodes.preview.onclick();wrongEmpty.nodes['restore-mode'].value='review-decisions-only';await wrongEmpty.nodes.restore.onclick();
 assert.equal(wrongEmpty.state.confirm,0);assert.equal(wrongEmpty.data.get(reviewMeta),'[]');
 const compactLocal=harness({[profileHistory]:'{"__igcHistoryCompact":3,"rows":[],"dictionary":[]}'},ordinaryDoc);
 await compactLocal.nodes.preview.onclick();compactLocal.nodes['restore-mode'].value='profile-history-only';await compactLocal.nodes.restore.onclick();
 assert.equal(compactLocal.state.reload,1,compactLocal.nodes.status.textContent);
 assert.equal(compactLocal.data.get(profileHistory),ordinaryDoc.values[profileHistory]);
 const malformedCompact=harness({[profileHistory]:'{"__igcHistoryCompact":3,"rows":[]}'},ordinaryDoc);
 await malformedCompact.nodes.preview.onclick();malformedCompact.nodes['restore-mode'].value='profile-history-only';await malformedCompact.nodes.restore.onclick();
 assert.equal(malformedCompact.state.confirm,0);
 const compactEmpty=harness({}, {...doc,values:{...doc.values,[profileHistory]:'{"__igcHistoryCompact":3,"rows":[],"dictionary":[]}' }});
 await compactEmpty.nodes.preview.onclick();compactEmpty.nodes['restore-mode'].value='profile-history-only';await compactEmpty.nodes.restore.onclick();
 assert.equal(compactEmpty.state.confirm,0);
 const v4=JSON.stringify({__igcHistoryCompact:3,__igcHistorySparse:4,dictionary:[],sparseRows:[["fixture_b",2,0,2,{}]]});
 const v4Doc={...ordinaryDoc,values:{...ordinaryDoc.values,[profileHistory]:v4}};
 const v4Restore=harness({},v4Doc);
 await v4Restore.nodes.preview.onclick();v4Restore.nodes['restore-mode'].value='profile-history-only';await v4Restore.nodes.restore.onclick();
 assert.equal(v4Restore.state.reload,1,v4Restore.nodes.status.textContent);
 assert.equal(v4Restore.data.get(profileHistory),v4);
 const v4Conflict=harness({[profileHistory]:v4},ordinaryDoc);
 await v4Conflict.nodes.preview.onclick();v4Conflict.nodes['restore-mode'].value='profile-history-only';await v4Conflict.nodes.restore.onclick();
 assert.equal(v4Conflict.state.confirm,0);assert.equal(v4Conflict.data.get(profileHistory),v4);
 for(const raw of [
  JSON.stringify({__igcHistoryCompact:3,__igcHistorySparse:4,sparseRows:[],dictionary:[]}),
  JSON.stringify({__igcHistoryCompact:3,rows:[],dictionary:[],__igcHistoryLegacyMode:true})
 ]){
  const candidate=harness({[profileHistory]:raw},ordinaryDoc);
  await candidate.nodes.preview.onclick();candidate.nodes['restore-mode'].value='profile-history-only';await candidate.nodes.restore.onclick();
  assert.equal(candidate.state.reload,1,candidate.nodes.status.textContent);
  assert.equal(candidate.data.get(profileHistory),ordinaryDoc.values[profileHistory]);
 }
 const ambiguous=JSON.stringify({__igcHistoryCompact:3,__igcHistorySparse:4,sparseRows:[],rows:[],dictionary:[]});
 const v4Malformed=harness({[profileHistory]:ambiguous},ordinaryDoc);
 await v4Malformed.nodes.preview.onclick();v4Malformed.nodes['restore-mode'].value='profile-history-only';await v4Malformed.nodes.restore.onclick();
 assert.equal(v4Malformed.state.confirm,0);assert.equal(v4Malformed.data.get(profileHistory),ambiguous);
 const close=harness(doc.values,doc);
 await close.nodes.preview.onclick();assert.equal(close.nodes['close-preview'].disabled,false);
 const requestsAtPreview=close.state.requests.length;
 await close.state.timers[0]();
 assert.equal(close.state.requests.length,requestsAtPreview);
 assert.equal(close.nodes.restore.disabled,false);
 assert.equal(close.nodes['close-preview'].disabled,false);
 close.nodes['close-preview'].onclick();assert.equal(close.nodes.restore.disabled,true);
 await close.state.intervals[0]();assert.equal(close.state.requests.at(-1).url.endsWith('/capture'),true);
 // A verified commit requests the existing native capture promptly; repeated
 // hints coalesce, and an A-B-A transition invalidates the queued callback.
 const hinted=harness(doc.values);
 hinted.context.window.igcScheduleWindowsRecovery();
 hinted.context.window.igcScheduleWindowsRecovery();
 assert.equal(hinted.state.timers.length,2);
 await hinted.state.timers[1]();
 assert.equal(hinted.state.requests.at(-1).url.endsWith('/capture'),true);
 assert.equal(hinted.state.requests.length,2);
 const abaHint=harness(doc.values);
 abaHint.context.window.igcScheduleWindowsRecovery();
 abaHint.p.generation+=2;
 await abaHint.state.timers[1]();
 assert.equal(abaHint.state.requests.length,0);
 const switchedHint=harness(doc.values);
 switchedHint.context.window.igcScheduleWindowsRecovery();
 switchedHint.p.accounts.push({account_key:'ig_fixture_b'});
 switchedHint.p.active='ig_fixture_b';switchedHint.p.generation++;
 switchedHint.context.window.igcScheduleWindowsRecovery();
 assert.equal(switchedHint.state.timers.length,3,"A stale A hint must not swallow the B commit");
 await switchedHint.state.timers[1]();
 assert.equal(switchedHint.state.requests.length,0,"Old account callback is inert");
 await switchedHint.state.timers[2]();
 assert.equal(switchedHint.state.requests.length,2);
 assert(switchedHint.state.requests.every(x=>x.body.account==='ig_fixture_b'));
 const abaReplacement=harness(doc.values);
 abaReplacement.context.window.igcScheduleWindowsRecovery();
 abaReplacement.p.generation+=2;
 abaReplacement.context.window.igcScheduleWindowsRecovery();
 assert.equal(abaReplacement.state.timers.length,3);
 await abaReplacement.state.timers[1]();
 assert.equal(abaReplacement.state.requests.length,0);
 await abaReplacement.state.timers[2]();
 assert.equal(abaReplacement.state.requests.length,2,"Fresh A generation gets its own capture");
 // A read-only native export is in flight when a verified local commit
 // wakes recovery. The wakeup must survive busy, but not a scope change.
 for(const changeScope of [false,true]){
  const during=harness(doc.values);
  during.state.pending=async()=>{
   during.context.window.igcScheduleWindowsRecovery();
   await during.state.timers[1]();
   assert.equal(during.state.requests.length,1,"No concurrent native capture while export is locked");
  };
  await during.nodes['export-live'].onclick();
  assert.equal(during.state.requests.length,1);
  assert.equal(during.state.timers.length,3,"Busy commit is rescheduled when the lock releases");
  if(changeScope)during.p.generation+=2;
  await during.state.timers[2]();
  assert.equal(during.state.requests.length,changeScope?1:3);
  if(!changeScope)assert(during.state.requests.at(-1).url.endsWith('/capture'));
 }
 const previewHint=harness(doc.values,doc);
 await previewHint.nodes.preview.onclick();
 previewHint.context.window.igcScheduleWindowsRecovery();
 await previewHint.state.timers[1]();
 assert.equal(previewHint.state.requests.length,1);
 assert.equal(previewHint.nodes.restore.disabled,false);
 // Full restore receipt must be confined to the ordinary target, not every
 // key currently in the browser (an empty unrelated ledger is not restored).
 const scopedReceipt=harness({ig_v43_snooze_map:'{}'},doc);
 await scopedReceipt.nodes.preview.onclick();
 await scopedReceipt.nodes.restore.onclick();
 assert.equal(scopedReceipt.state.reload,1,scopedReceipt.nodes.status.textContent);
 const finish=scopedReceipt.state.requests.find(x=>x.url.endsWith('/finish-restore'));
 assert.deepEqual(finish.body.values,doc.values);
 assert.equal(scopedReceipt.data.get('ig_v43_snooze_map'),'{}');
 const legacy=harness(doc.values);legacy.p.active='legacy';
 await legacy.nodes.save.onclick();assert.equal(legacy.state.requests.length,0);
 console.log('PASS: native recovery capture, verified export, explicit restore, conflict, quota rollback, stale A-B-A, legacy fence');
})().catch(e=>{console.error(e);process.exitCode=1});
