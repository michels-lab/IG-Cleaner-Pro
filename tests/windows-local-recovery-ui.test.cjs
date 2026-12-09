// Offline exact native Vault script: no Chrome account, server or network.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
const source=fs.readFileSync('tools/ig_cleaner_desktop.py','utf8');
const script=source.split('WINDOWS_RECOVERY_PANEL = r"""')[1].split('"""')[0].split('<script>')[1].split('</script>')[0];
const protectedKey='ig_v13_protected', reviewedKey='ig_v13_done';
const scope={owner:'u_fixture_17',active:'ig_fixture_a',generation:0,verified:true,accounts:[{account_key:'ig_fixture_a'}]};
function harness(initial={},generation=null){
 const data=new Map(Object.entries(initial)), nodes=Object.fromEntries(['save','preview','export','restore','status','import','abandon'].map(x=>[x,{disabled:false,textContent:''}]));
 const state={reload:0,requests:[],confirm:0,failKey:null,pending:null,exported:null,audit:null,restorePending:null,failFinish:false,timers:[]};
 const p=structuredClone(scope);
 const context={window:{IGC_INSTAGRAM_PROFILES:p,igcAutoSwitchGuard:()=>true},
   location:{hash:'#igc-robot=12345.fixture_capability_token_12345',reload:()=>state.reload++},
   document:{querySelector:()=>({append(){}}),createElement:()=>({querySelector:key=>nodes[key.slice(6,-1)]}),addEventListener(){}},
   localStorage:{getItem:k=>data.get(k)??null,setItem:(k,v)=>{if(k===state.failKey)throw Error('fixture quota');data.set(k,v)},removeItem:k=>data.delete(k)},
   setTimeout(fn,ms){if(ms===1500)state.timers.push(fn)},setInterval(){},clearTimeout(){},AbortController:class{constructor(){this.signal={}}abort(){}},confirm:()=>{state.confirm++;return true;},
   downloadFile:(name,body)=>state.exported=JSON.parse(body),
   fetch:async(url,opt)=>{
     const body=JSON.parse(opt.body);state.requests.push({url,body});
     if(state.pending){const callback=state.pending;state.pending=null;await callback();}
     if(url.endsWith('/finish-restore')&&state.failFinish){state.restorePending=null;throw Error('fixture lost response');}
     return {ok:true,json:async()=>url.endsWith('/inspect-import')?{generation:JSON.parse(body.raw),local_digest:generation?.digest||null}:url.endsWith('/preview')?{generation,corrupt_newer:0,restore_pending:state.restorePending}:url.endsWith('/capture-status')?{generation:generation&&{digest:generation.digest,created:generation.created,values:Object.fromEntries(Object.entries(generation.values).filter(([k])=>k==='igc_recovery_focus_evidence_v1')),has_counts:Object.hasOwn(generation.values,'igc_recovery_profile_counts_v1')},corrupt_newer:0,restore_pending:state.restorePending}:url.endsWith('/begin-restore')?(state.restorePending=body.generation,{generation:body.generation,pending:true}):url.endsWith('/finish-restore')||url.endsWith('/abandon-restore')?(state.restorePending=null,{pending:false}):{digest:'saved',created:'20261209123456000000'}};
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
 recovered.context.window.igcWindowsMergeCounts=async(payload)=>{assert.deepEqual(JSON.parse(JSON.stringify(payload)),counts);return {latest:['fixture_a'],history:[['fixture_a',countRow.checked_at,'42','3']]}};
 await recovered.nodes.preview.onclick();await recovered.nodes.restore.onclick();
 assert.equal(recovered.state.reload,1,recovered.nodes.status.textContent);
 assert.equal(recovered.data.has(countsKey),false);
 assert.deepEqual(recovered.state.requests.find(x=>x.url.endsWith('/finish-restore')).body.counts_receipt,{latest:['fixture_a'],history:[['fixture_a',countRow.checked_at,'42','3']]});
 const failedCounts=harness({},withCounts);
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
 crossed.context.window.igcWindowsMergeSnapshots=async()=>{crossed.p.generation+=2;return [];};
 crossed.context.window.igcWindowsMergeCounts=async()=>{calledCounts++;return null;};
 await crossed.nodes.preview.onclick();await crossed.nodes.restore.onclick();
 assert.equal(calledCounts,0);
 assert.equal(crossed.state.reload,0);
 assert.equal(crossed.state.restorePending,doc.digest);
 assert.equal(crossed.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
 const stopped=harness({},combined);
 stopped.context.window.igcWindowsMergeSnapshots=async()=>{stopped.context.window.igcAutoSwitchGuard=()=>false;return [];};
 stopped.context.window.igcWindowsMergeCounts=async()=>{calledCounts++;return null;};
 await stopped.nodes.preview.onclick();await stopped.nodes.restore.onclick();
 assert.equal(calledCounts,0);
 assert.equal(stopped.state.restorePending,doc.digest);
 assert.equal(stopped.state.requests.some(x=>x.url.endsWith('/finish-restore')),false);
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
 const legacy=harness(doc.values);legacy.p.active='legacy';
 await legacy.nodes.save.onclick();assert.equal(legacy.state.requests.length,0);
 console.log('PASS: native recovery capture, verified export, explicit restore, conflict, quota rollback, stale A-B-A, legacy fence');
})().catch(e=>{console.error(e);process.exitCode=1});
