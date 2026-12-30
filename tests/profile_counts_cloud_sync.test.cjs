// Synthetic cross-device sync regression; no live Instagram, Supabase or account data.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {webcrypto}=require('node:crypto');
const {TextEncoder}=require('node:util');
const path=require('node:path');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8');
function part(start,end){const a=html.indexOf(start),b=html.indexOf(end,a+1);assert(a>=0&&b>a,'missing implementation: '+start);return html.slice(a,b)}
assert.match(html,/await window\.igcCountsCloudSync\(rest,assertSameWorkspace,manual,currentDevice\(\)\.type\)/);
const code=part('function historyId(','function historyDb()')+
 part('function countsSource(','async function historyPersist(')+
 part('function countsCompleteHistory(','async function profileTimeline(');
const make=(username,followers,following,day)=>({username,followers:String(followers),following:String(following),checked_at:'2026-10-'+day+'T00:00:00Z',status:'ok',source:'fixture',approximate:false});
const cloud=new Map();
function device(scope,seed=[]){
 let latest=Object.fromEntries(seed.map(x=>[x.username,x])),history=[],generation=0,posts=0;
 const s={key:scope,identity:scope};
 const context=vm.createContext({window:{igcCountsRender(){}},crypto:webcrypto,TextEncoder,
  console,normalize:u=>/^[a-z0-9_.]+$/.test(u)?u:'',validCount:v=>/^\d{1,15}$/.test(String(v??''))?String(v):v===''?'':null,
  captureCountsScope:()=>({...s,generation}),countsScopeCheck:ctx=>assert.equal(ctx.generation,generation,'scope changed'),
  countsReload:async()=>latest,countsIngest:async(_,fn)=>fn(),read:()=>latest,
  historyRead:async()=>history,historyPersist:async(rows,ctx,{guard})=>{guard();history.push(...rows);return rows.length},
  countsCommitHint(){},write:async(next)=>{latest=next}});
 vm.runInContext(code,context);
 let table=cloud.get(scope);if(!table){table=new Map();cloud.set(scope,table)}
 async function rest(url,opt={}){
  assert(url.startsWith('workspace_state?'));
  if(opt.method==='POST'){
   assert.match(opt.headers.Prefer,/ignore-duplicates/);posts++;
   for(const row of JSON.parse(opt.body))if(!table.has(row.state_key))table.set(row.state_key,row.payload);
   return null;
  }
  const query=new URLSearchParams(url.split('?')[1]),after=(query.getAll('state_key').find(s=>s.startsWith('gt.'))||'gt.').slice(3);
  return [...table.entries()].sort().filter(([key])=>key>after&&key.startsWith('profile-counts-v1-')).slice(0,Number(query.get('limit'))).map(([state_key,payload])=>({state_key,payload}));
 }
 return {sync:async(fn=rest)=>context.window.igcCountsCloudSync(fn,()=>{},true,'desktop'),
  latest:()=>latest,history:()=>history,posts:()=>posts,rest,switch:()=>generation++,table};
}
(async()=>{
 const a=make('example',10,30,'01'),b=make('example',11,31,'02');
 const windows=device('ownerA/profileA',[a]),htmlDevice=device('ownerA/profileA',[b]),other=device('ownerA/profileB');
 await windows.sync();await htmlDevice.sync();await windows.sync();
 assert.equal(windows.latest().example.followers,'11');
 assert.equal(htmlDevice.latest().example.followers,'11');
 assert.equal(windows.table.size,2);
 assert(windows.history().some(r=>r.checked_at===b.checked_at));
 await other.sync();assert.equal(other.latest().example,undefined);
 const posts=windows.posts();await windows.sync();assert.equal(windows.posts(),posts);
 const bulk=device('ownerB/profileA',Array.from({length:205},(_,i)=>make('fixture'+i,i,i+1,'01')));
 await bulk.sync();const receiver=device('ownerB/profileA');await receiver.sync();
 assert.equal(Object.keys(receiver.latest()).length,205);
 const stale=device('ownerC/profileA',[a]);
 await assert.rejects(stale.sync(async(...args)=>{const data=await stale.rest(...args);stale.switch();return data}),/scope changed/);
 assert.equal(stale.posts(),0);
 const corrupt=device('ownerD/profileA');corrupt.table.set('profile-counts-v1-fake',{schema:'igc-count-measurement-v1',record:a});
 await assert.rejects(corrupt.sync(),/identity mismatch/);assert.equal(Object.keys(corrupt.latest()).length,0);
 console.log('PASS: cross-device history/precedence, idempotence, isolation, 205-row pagination, scope switch, corrupted key');
})().catch(e=>{console.error(e);process.exitCode=1});
