// Offline exact native Vault script: no Chrome account, server or network.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
const source=fs.readFileSync('tools/ig_cleaner_desktop.py','utf8');
const script=source.split('WINDOWS_RECOVERY_PANEL = r"""')[1].split('"""')[0].split('<script>')[1].split('</script>')[0];
const protectedKey='ig_v13_protected', reviewedKey='ig_v13_done';
const scope={owner:'u_fixture_17',active:'ig_fixture_a',generation:0,verified:true,accounts:[{account_key:'ig_fixture_a'}]};
function harness(initial={},generation=null){
 const data=new Map(Object.entries(initial)), nodes=Object.fromEntries(['save','preview','export','restore','status','import','abandon','history','generation','export-history','history-status','export-live','live-status','compare','compare-status','compare-report'].map(x=>[x,{disabled:false,textContent:''}]));
 const state={reload:0,requests:[],confirm:0,failKey:null,pending:null,exported:null,audit:null,restorePending:null,failFinish:false,timers:[],intervals:[],blocked:false,failRequest:null,liveReceipt:null,comparison:null,inventory:[],historical:null};
 const p=structuredClone(scope);
 const context={window:{IGC_INSTAGRAM_PROFILES:p,igcAutoSwitchGuard:()=>true},
   location:{hash:'#igc-robot=12345.fixture_capability_token_12345',reload:()=>state.reload++},
   document:{querySelector:()=>({append(){}}),createElement:()=>({querySelector:key=>nodes[key.slice(6,-1)]}),addEventListener(){}},
   localStorage:{getItem:k=>data.get(k)??null,setItem:(k,v)=>{if(k===state.failKey)throw Error('fixture quota');data.set(k,v)},removeItem:k=>data.delete(k)},
   setTimeout(fn,ms){if(ms===1500)state.timers.push(fn)},setInterval(fn){state.intervals.push(fn)},clearTimeout(){},AbortController:class{constructor(){this.signal={}}abort(){}},confirm:()=>{state.confirm++;return true;},
   downloadFile:(name,body)=>state.exported=JSON.parse(body),
   fetch:async(url,opt)=>{
     const body=JSON.parse(opt.body);state.requests.push({url,body});
     if(state.pending){const callback=state.pending;state.pending=null;await callback();}
     if(state.failRequest&&url.endsWith(state.failRequest))throw Error('fixture network failure');
     if(url.endsWith('/finish-restore')&&state.failFinish){state.restorePending=null;throw Error('fixture lost response');}
     return {ok:true,json:async()=>state.blocked&&(url.endsWith('/preview')||url.endsWith('/capture-status'))?{generation:null,corrupt_newer:1,restore_pending:state.restorePending,restore_blocked:true}:url.endsWith('/generations')?{entries:state.inventory}:url.endsWith('/export-generation')?{generation:state.historical}:url.endsWith('/compare-live')?state.comparison:url.endsWith('/export-live')?{generation:state.liveReceipt||{schema:1,scope:{owner:body.owner,account:body.account},created:'20261209123456000000',digest:'d'.repeat(64),values:body.values}}:url.endsWith('/inspect-import')?{generation:JSON.parse(body.raw),local_digest:generation?.digest||null}:url.endsWith('/preview')?{generation,corrupt_newer:0,restore_pending:state.restorePending}:url.endsWith('/capture-status')?{generation:generation&&{digest:generation.digest,created:generation.created,values:Object.fromEntries(Object.entries(generation.values).filter(([k])=>k==='igc_recovery_focus_evidence_v1')),has_counts:Object.hasOwn(generation.values,'igc_recovery_profile_counts_v1')},corrupt_newer:0,restore_pending:state.restorePending}:url.endsWith('/begin-restore')?(state.restorePending=body.generation,{generation:body.generation,pending:true}):url.endsWith('/finish-restore')||url.endsWith('/abandon-restore')?(state.restorePending=null,{pending:false}):{digest:'saved',created:'20261209123456000000'}};
   }
 };
 vm.runInNewContext(script,context);
 return {nodes,state,data,p,context};
}
const doc={schema:1,scope:{owner:scope.owner,account:scope.active},created:'20261209123456000000',digest:'fixture',values:{[protectedKey]:'["fixture_a"]',[reviewedKey]:'["fixture_b"]'}};
(async()=>{
 const h=harness(doc.values);
 await h.nodes.save.onclick();
 assert.equal(h.state.requests.length,2);
 assert.equal(h.state.requests[0].url.endsWith('/capture-status'),true);
 assert.equal(h.state.requests[1].body.expected,null);
 assert.deepEqual(h.state.requests[1].body.values,doc.values);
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
 const legacy=harness(doc.values);legacy.p.active='legacy';
 await legacy.nodes.save.onclick();assert.equal(legacy.state.requests.length,0);
 console.log('PASS: native recovery capture, verified export, explicit restore, conflict, quota rollback, stale A-B-A, legacy fence');
})().catch(e=>{console.error(e);process.exitCode=1});
