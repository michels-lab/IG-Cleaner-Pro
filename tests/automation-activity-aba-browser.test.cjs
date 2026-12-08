'use strict';
// Installed Windows History: reject late A -> B -> A and changed-owner
// action journals. The actual bundled native JavaScript is exercised in
// Chromium; all bridge replies are local fixtures and no IG action is sent.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');

const source=fs.readFileSync(path.join(__dirname,'..','tools','automation_activity_ui.py'),'utf8');
const match=source.match(/<script id="igc-automation-activity">([\s\S]*?)<\/script>/);
assert(match,'Native Windows Automations History script missing');
const script=match[1];
const A='ig_first_12345678',B='ig_second_12345678',OWNER='u_owner_42',SECOND='u_second_42';
const row=(username)=>({username,status:'ok',origin:'robot',at:new Date().toISOString()});
const pause=(ms)=>new Promise(r=>setTimeout(r,ms));

async function scenario(){
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 try{
  const page=await browser.newPage();
  await page.setContent('<main id="page-automations"><div class="igc-page-flow"><section id="igcAutomationCommandCenter"></section></div></main>');
  await page.evaluate(({A,B,OWNER})=>{
   window.location.hash='#igc-robot=1234.'+'a'.repeat(32);
   window.IGC_INSTAGRAM_PROFILES={
     owner:OWNER,
     active:A,
     accounts:[{account_key:A,username:'first.account'},{account_key:B,username:'second.account'}]
   };
   window.__historyRequests=[];
   window.fetch=async (url,options={})=>{
    if(String(url).includes('/api/actions/history')){
     const identity=JSON.parse(options.body);
     return new Promise(resolve=>window.__historyRequests.push({identity,resolve}));
    }
    // Read-only idle state, no supervisor or Instagram action.
    return {ok:true,json:async()=>({owner:window.IGC_INSTAGRAM_PROFILES.owner,lanes:[]})};
   };
   window.__releaseHistory=(index,rows)=>{
     const pending=window.__historyRequests[index];
     if(!pending)throw Error('Missing history request '+index);
     const {identity}=pending;
     pending.resolve({ok:true,json:async()=>({
       owner:identity.owner,account:identity.account,task:identity.task,history_rows:rows
     })});
   };
  },{A,B,OWNER});
  await page.addScriptTag({content:script});
  await page.waitForFunction(()=>window.__historyRequests.length===2);
  const first=await page.evaluate(()=>window.__historyRequests.map(r=>r.identity));
  assert(first.every(r=>r.owner===OWNER&&r.account===A),'First journal request belongs only to account A');

  // This precise ABA race fooled the previous check (same final account
  // value, but a different window session generation).
  await page.evaluate(({A,B})=>{
    window.IGC_INSTAGRAM_PROFILES.active=B;
    window.igcAutomationActivityRefresh();
    window.IGC_INSTAGRAM_PROFILES.active=A;
    window.igcAutomationActivityRefresh();
    window.__releaseHistory(0,[{username:'stale.old',status:'ok',
      origin:'robot',at:new Date().toISOString()}]);
    window.__releaseHistory(1,[]);
  },{A,B});
  await page.waitForFunction(()=>window.__historyRequests.length===6);
  const switched=await page.evaluate(()=>window.__historyRequests.slice(2).map(r=>r.identity.account));
  assert.deepEqual(switched,[B,B,A,A],'New accounts must query immediately without waiting for old journal');
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—',
    'Late first A journal must never render after A-B-A');
  await page.evaluate(()=>{window.__releaseHistory(2,[{username:'obsolete.b',status:'ok',origin:'robot',at:new Date().toISOString()}]);window.__releaseHistory(3,[])});
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  await page.evaluate(()=>{window.__releaseHistory(4,[{
    username:'fresh.current',status:'ok',origin:'robot',at:new Date().toISOString()
  }]);window.__releaseHistory(5,[])});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='1');

  // A fresh B refresh is allowed, but a previous A count must disappear.
  await page.evaluate(B=>{
    window.IGC_INSTAGRAM_PROFILES.active=B;
    window.igcAutomationActivityRefresh();
  },B);
  await page.waitForFunction(()=>window.__historyRequests.length===8);
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  await page.evaluate(()=>{window.__releaseHistory(6,[{
    username:'second.one',status:'ok',origin:'robot',at:new Date().toISOString()
  },{username:'second.two',status:'ok',origin:'robot',at:new Date().toISOString()}]);
    window.__releaseHistory(7,[])});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='2');

  // Switching authenticated app owner invalidates the previous account
  // snapshot and every still-pending owner-bound request.
  await page.evaluate(({A,SECOND})=>{
    window.IGC_INSTAGRAM_PROFILES={owner:SECOND,active:A,
      accounts:[{account_key:A,username:'another.owner'}]};
    window.igcAutomationActivityRefresh();
  },{A,SECOND});
  await page.waitForFunction(()=>window.__historyRequests.length===10);
  const afterOwner=await page.evaluate(()=>window.__historyRequests.slice(8).map(r=>r.identity));
  assert(afterOwner.every(r=>r.owner===SECOND&&r.account===A),
    'New requests must bind the new owner before async fetch');
  await page.evaluate(()=>{window.__releaseHistory(8,[]);window.__releaseHistory(9,[])});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='0');
  assert.equal(await page.locator('#igcActMetric_verified').innerText(),'0');
  await page.close();
  console.log('Windows Automations history A-B-A, new B, owner switch and fixed-owner request PASS');
 }finally{await browser.close()}
}
async function stalledBridgeScenario(){
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 try{
  const page=await browser.newPage();
  await page.setContent('<main id="page-automations"><div class="igc-page-flow"><section id="igcAutomationCommandCenter"></section></div></main>');
  await page.evaluate(({A,OWNER})=>{
   window.location.hash='#igc-robot=1234.'+'a'.repeat(32);
   window.IGC_INSTAGRAM_PROFILES={owner:OWNER,active:A,accounts:[{account_key:A,username:'first.account'}]};
   const realTimeout=window.setTimeout.bind(window);
   window.setTimeout=(callback,ms,...args)=>realTimeout(callback,ms===8000?1200:ms,...args);
   window.__mode='partial';window.__aborted=0;
   window.fetch=async (url,options={})=>{
    const stall=()=>new Promise((resolve,reject)=>{
     options.signal?.addEventListener('abort',()=>{window.__aborted++;reject(Error('aborted'));},{once:true});
    });
    if(String(url).includes('/api/actions/history')){
     const identity=JSON.parse(options.body);
     if(window.__mode==='all-timeout'||(window.__mode==='partial'&&identity.task==='cancel')){
      // A headers-only reply whose JSON body never arrives also needs a timeout.
      return {ok:true,json:stall};
     }
     return {ok:true,json:async()=>({...identity,history_rows:identity.task==='unfollow'?
      [{username:'confirmed.one',status:'ok',origin:'robot',at:new Date().toISOString()}]:[]})};
    }
    if(String(url).includes('dual-action-workspaces')){
     if(window.__mode==='all-timeout')return stall();
     return {ok:true,json:async()=>({owner:OWNER,lanes:[]})};
    }
    return {ok:true,json:async()=>({owner:OWNER,account:A,task:'unfollow',
      running:window.__mode==='partial',status:'running',processed:2,total:30,successful:1})};
   };
  },{A,OWNER});
  await page.addScriptTag({content:script});
  await page.waitForFunction(()=>document.querySelector('#igcActBatchTitle')?.textContent.includes('running'));
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—','Live state renders before stalled journal');
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='≥1');
  assert.match(await page.locator('#igcActStatus').innerText(),/PARTIAL/);
  assert.equal(await page.locator('#igcActRefresh').isEnabled(),true);
  assert.equal(await page.evaluate(()=>window.__aborted),1);
  await page.evaluate(()=>{window.__mode='all-timeout';window.igcAutomationActivityRefresh()});
  await page.waitForFunction(()=>document.querySelector('#igcActStatus')?.textContent.includes('No verifiable history'));
  await page.waitForFunction(()=>document.querySelector('#igcActBatchTitle')?.textContent.includes('Robot status unknown'));
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—','No stale or fabricated zero counts after outage');
  assert.equal(await page.locator('#igcActRefresh').isEnabled(),true);
  await page.evaluate(()=>{window.__mode='recovered';window.igcAutomationActivityRefresh()});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='1');
  assert.match(await page.locator('#igcActStatus').innerText(),/Updated/);
  await page.close();
  console.log('Windows Automations: stalled JSON, independent live batch, partial/unknown history and recovery PASS');
 }finally{await browser.close()}
}
async function pinnedIdentityScenario(){
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 try{
  const page=await browser.newPage();
  await page.setContent('<main id="page-automations"><div class="igc-page-flow"><section id="igcAutomationCommandCenter"></section></div></main>');
  await page.evaluate(({A,B,OWNER})=>{
   window.location.hash='#igc-robot=1234.'+'a'.repeat(32);
   window.IGC_INSTAGRAM_PROFILES={owner:OWNER,active:'legacy',generation:1,
     accounts:[{account_key:A,username:'first.account'},{account_key:B,username:'second.account'}]};
   window.__reads=[];
   window.fetch=async(url,options={})=>{
    if(String(url).includes('/api/actions/history')){
     const identity=JSON.parse(options.body);
     return new Promise(resolve=>window.__reads.push({identity,resolve}));
    }
    return {ok:true,json:async()=>({owner:OWNER,lanes:[]})};
   };
   window.__resolve=(index,rows)=>{
    const pending=window.__reads[index];
    pending.resolve({ok:true,json:async()=>({...pending.identity,history_rows:rows})});
   };
  },{A,B,OWNER});
  await page.addScriptTag({content:script});
  await page.waitForFunction(()=>document.querySelector('#igcActStatus')?.textContent.includes('Select a registered'));
  assert.equal(await page.evaluate(()=>window.__reads.length),0,'Unnamed active profile must not silently query first named account');
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  await page.evaluate(A=>{window.IGC_INSTAGRAM_PROFILES.active=A;window.IGC_INSTAGRAM_PROFILES.generation++;window.igcAutomationActivityRefresh()},A);
  await page.waitForFunction(()=>window.__reads.length===2);
  // No History refresh observes the intervening B. Only the canonical
  // workspace generation can reject the first A result before the poll.
  await page.evaluate(({A,B})=>{
   const p=window.IGC_INSTAGRAM_PROFILES;p.active=B;p.generation++;p.active=A;p.generation++;
   window.__resolve(0,[{username:'stale.first',status:'ok',origin:'robot',at:new Date().toISOString()}]);
   window.__resolve(1,[]);
  },{A,B});
  await page.waitForFunction(()=>window.__reads.length===4);
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  await page.evaluate(()=>{window.__resolve(2,[{username:'fresh.first',status:'ok',origin:'robot',at:new Date().toISOString()}]);window.__resolve(3,[])});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='1');
  // Change the canonical workspace and interact with a filter in the SAME
  // browser task, before the one-second observer could possibly run.
  const immediate=await page.evaluate(B=>{
   const p=window.IGC_INSTAGRAM_PROFILES;p.active=B;p.generation++;
   const filter=document.querySelector('#igcActOrigin');
   filter.value='robot';filter.dispatchEvent(new Event('change'));
   return {count:document.querySelector('#igcActCount_today').textContent,
     partial:document.querySelector('#igcAutomationActivityPanel').hasAttribute('data-history-partial'),
     history:document.querySelector('#igcActHistory').textContent};
  },B);
  assert.equal(immediate.count,'—','Filtering cannot display a previous account count');
  assert.equal(immediate.partial,false,'Previous scope history completeness must not survive account switch');
  assert(!immediate.history.includes('fresh.first'),'Filtering must clear previous account rows synchronously');
  await page.waitForFunction(()=>window.__reads.length===6);
  await page.evaluate(()=>{window.__resolve(4,[{username:'fresh.second',status:'ok',origin:'robot',at:new Date().toISOString()}]);window.__resolve(5,[])});
  await page.waitForFunction(()=>document.querySelector('#igcActHistory')?.textContent.includes('fresh.second'));
  await page.evaluate(()=>{window.IGC_INSTAGRAM_PROFILES.accounts=[];window.igcAutomationActivityRefresh()});
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  assert.equal(await page.evaluate(()=>window.__reads.length),6,'Empty registry cannot resurrect cached account');
  await page.close();
  console.log('Native History: unnamed profile, invisible ABA generation and empty registry PASS');
 }finally{await browser.close()}
}
async function explorerScenario(){
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 try{
  const page=await browser.newPage({viewport:{width:390,height:850}});
  // Match the real four-tab navigation: an existing History panel is
  // visible only after the user selects it. Do not force-click hidden controls.
  await page.setContent('<main id="page-automations"><div class="igc-page-flow"><section id="igcAutomationCommandCenter"><button id="historyTab" aria-controls="igcAutomationActivitySection">History</button></section><section id="igcAutomationActivitySection" hidden></section></div></main>');
  await page.evaluate(()=>{
   document.querySelector('#historyTab').addEventListener('click',()=>{
    document.querySelector('#igcAutomationActivitySection').hidden=false;
   });
  });
  await page.evaluate(({A,B,OWNER})=>{
   window.location.hash='#igc-robot=1234.'+'a'.repeat(32);
   window.IGC_INSTAGRAM_PROFILES={owner:OWNER,active:A,generation:1,accounts:[
    {account_key:A,username:'first.account'},{account_key:B,username:'second.account'}]};
   const at=new Date().toISOString(),old=new Date(Date.now()-60000).toISOString();
   window.__mode='full';window.__csv=[];
   const original=URL.createObjectURL.bind(URL);
   URL.createObjectURL=blob=>{window.__csv.push(blob.text());return original(blob)};
   HTMLAnchorElement.prototype.click=function(){};
   window.fetch=async(url,options={})=>{
    if(String(url).includes('/api/actions/history')){
     const identity=JSON.parse(options.body);
     if(identity.task==='cancel'&&window.__mode==='malformed')
      return {ok:true,json:async()=>({...identity,history_rows:[null]})};
     if(identity.task==='cancel'&&window.__mode==='invalid-key')
      return {ok:true,json:async()=>({...identity,history_rows:[],history_invalid_targets:1})};
     const rows=identity.account!==A?[]:identity.task==='cancel'?
      [{username:'cancelled.one',status:'ok',origin:'robot',at}]:[
       ...Array.from({length:35},(_,i)=>({username:'profile.'+String(i).padStart(2,'0'),status:'ok',origin:'robot',at})),
       {username:'old.conflict',status:'ok',origin:'robot',at:old},
       {username:'OLD.CONFLICT',status:'review',origin:'robot',at:'2026-02-30T12:00:00Z'},
       {username:'tie.conflict',status:'ok',origin:'robot',at},
       {username:'TIE.CONFLICT',status:'review',origin:'robot',at},
       {username:'future.record',status:'ok',origin:'robot',at:'2099-01-01T00:00:00Z'},
       {username:'legacy.record',status:'ok',origin:'unknown',at},
       {username:'no.click',status:'already_not_following',origin:'robot',at},
       {username:'warning.one',status:'review',origin:'robot',at}];
     return {ok:true,json:async()=>({...identity,history_rows:rows})};
    }
    return {ok:true,json:async()=>({owner:OWNER,lanes:[]})};
   };
  },{A,B,OWNER});
  await page.addScriptTag({content:script});
  assert.equal(await page.locator('#igcActNext').isVisible(),false,'History starts hidden until navigation');
  await page.locator('#historyTab').click();
  assert.equal(await page.locator('#igcActNext').isVisible(),true);
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='36');
  await page.waitForFunction(()=>!document.querySelector('#igcActExport').disabled);
  assert.equal(await page.locator('#igcActMetric_conflict').innerText(),'1');
  assert.equal(await page.locator('#igcActMetric_untimed').innerText(),'2');
  assert.equal(await page.locator('#igcActHistory .igc-act-history-row').count(),15);
  assert.match(await page.locator('#igcActPageInfo').innerText(),/1–15 of 42 records/);
  await page.locator('#igcActNext').click();
  assert.match(await page.locator('#igcActPageInfo').innerText(),/16–30 of 42 records/);
  await page.locator('#igcActNext').click();
  assert.equal(await page.locator('#igcActHistory .igc-act-history-row').count(),12);
  assert.equal(await page.locator('#igcActNext').isEnabled(),false);
  await page.locator('#igcActSearch').fill('@profile.34');
  assert.equal(await page.locator('#igcActHistory .igc-act-history-row').count(),1);
  assert.match(await page.locator('#igcActHistory').innerText(),/profile\.34/);
  assert.equal(await page.locator('#igcActCount_today').innerText(),'36','List search must not change verified account totals');
  await page.locator('#igcActExport').click();
  const csv=await page.evaluate(async()=>await window.__csv[0]);
  assert.match(csv,/"unfollow","profile\.34","verified","robot"/);
  assert(!csv.includes('profile.33')&&!csv.includes(OWNER)&&!csv.includes(A));
  await page.locator('#igcActSearch').fill('');
  await page.locator('#igcActOutcome').selectOption('untimed');
  assert.equal(await page.locator('#igcActHistory .igc-act-history-row').count(),2);
  assert.match(await page.locator('#igcActHistory').innerText(),/timestamp unavailable or future/);
  await page.locator('#igcActOrigin').selectOption('robot');
  assert.equal(await page.locator('#igcActHistory .igc-act-history-row').count(),2,'Provenance filter cannot hide conflicting time evidence');
  await page.evaluate(()=>{window.__mode='malformed';window.igcAutomationActivityRefresh()});
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='≥35');
  assert.equal(await page.locator('#igcActExport').isEnabled(),false,'No incomplete CSV presented as complete');
  await page.locator('#igcActTask').selectOption('cancel');
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  assert.match(await page.locator('#igcActPageInfo').innerText(),/unavailable/i);
  await page.evaluate(()=>{window.__mode='invalid-key';window.igcAutomationActivityRefresh()});
  await page.waitForFunction(()=>!document.querySelector('#igcActRefresh').disabled);
  assert.equal(await page.locator('#igcActCount_today').innerText(),'—');
  assert.equal(await page.locator('#igcActExport').isEnabled(),false);
  await page.evaluate(()=>{window.__mode='full';window.igcAutomationActivityRefresh()});
  await page.locator('#igcActTask').selectOption('all');
  await page.locator('#igcActOutcome').selectOption('all');
  await page.waitForFunction(()=>!document.querySelector('#igcActExport').disabled);
  await page.locator('#igcActSearch').fill('@profile.34');
  const stale=await page.evaluate(B=>{
   const p=window.IGC_INSTAGRAM_PROFILES;p.active=B;p.generation++;
   document.querySelector('#igcActExport').click();
   return {count:window.__csv.length,search:document.querySelector('#igcActSearch').value};
  },B);
  assert.equal(stale.count,1,'Export must reject stale account within same browser task');
  assert.equal(stale.search,'','Clear private search on account change');
  await page.waitForFunction(()=>document.querySelector('#igcActCount_today')?.textContent==='0');
  await page.close();
  console.log('History explorer: full paging, filtering, strict timestamps, partial data, local CSV and account-switch guard PASS');
 }finally{await browser.close()}
}
(async()=>{await scenario();await stalledBridgeScenario();await pinnedIdentityScenario();await explorerScenario()})().catch(error=>{console.error(error);process.exitCode=1});
