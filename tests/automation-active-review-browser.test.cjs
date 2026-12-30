'use strict';
// Exact standalone browser path: synthetic local controller + real UI, storage and manual-review confirmation.
// No Instagram navigation or relationship action is permitted.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {pathToFileURL}=require('node:url'),{chromium}=require('playwright');
(async()=>{
 const html=path.resolve(process.argv[2]||'');
 assert(fs.existsSync(html),'Supply the built standalone HTML');
 const token='active-review-browser-fixture-token-abcdefghijklmnopqrstuvwxyz';
 const positive=Array.from({length:35},(_,i)=>'fixture.high'+String(i).padStart(2,'0'));
 const other=['fixture.report','fixture.equal','fixture.other'],unavailable='fixture.unavailable';
 const users=[...positive,...other,unavailable],stamp=new Date().toISOString();
 const rec=(username,followers,following,status='ok')=>({username,followers:String(followers),following:String(following),status,checked_at:stamp,source:'instagram_visible_profile_browser',approximate:false});
 const rows=[...positive.map((u,i)=>rec(u,100,5000-i*50)),rec(other[0],5377,4160),rec(other[1],100,100),rec(other[2],4000,1000),rec(unavailable,'','','unavailable')];
 let auditRequests=0;const manualRequests=[];
 const server=http.createServer(async(req,res)=>{
  const headers={'Access-Control-Allow-Origin':'null','Access-Control-Allow-Headers':'Content-Type, X-IGC-Bridge-Token','Access-Control-Allow-Methods':'GET, POST, OPTIONS','Access-Control-Allow-Private-Network':'true','Cache-Control':'no-store','Content-Type':'application/json'};
  const send=(status,obj)=>{res.writeHead(status,headers);res.end(JSON.stringify(obj))};
  if(req.method==='OPTIONS')return send(204,{});
  if(req.headers['x-igc-bridge-token']!==token)return send(403,{error:'invalid fixture token'});
  if(req.url==='/api/double-check/availability'&&req.method==='POST'){
   let raw='';for await(const chunk of req)raw+=chunk;
   const b=JSON.parse(raw);auditRequests++;return send(200,{owner:b.owner,account:b.account,rows});
  }
  if(req.url==='/api/actions/open-manual-profiles'&&req.method==='POST'){
   let raw='';for await(const chunk of req)raw+=chunk;
   const b=JSON.parse(raw);manualRequests.push(b);
   return send(200,{...b,status:'opening',relationship_action:false,login_verified:false,session:'robot-persistent-chrome'});
  }
  if(req.url==='/api/status')return send(200,{status:'idle',message:'Synthetic fixture',owner:'',account:'',progress:0,total:0});
  return send(404,{error:'This read-only fixture does not implement the requested endpoint'});
 });
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 let browser;
 try{
  browser=await chromium.launch({headless:true,args:['--no-sandbox']});
  const out=path.resolve('artifacts/desktop-visual');fs.mkdirSync(out,{recursive:true});
  for(const width of [390,1280]){
   const ctx=await browser.newContext({viewport:{width,height:850}});
   await ctx.route(/^https?:\/\/(?!127\.0\.0\.1:)/,r=>r.abort());
   const page=await ctx.newPage();
   const dialogs=[];page.on('dialog',async d=>{dialogs.push(d.message());await d.accept()});
   await page.goto(pathToFileURL(html).href+'#igc-robot='+server.address().port+'.'+token,{waitUntil:'domcontentloaded',timeout:60000});
   await page.locator('#igcAppShell').waitFor({state:'visible',timeout:15000});
   await page.evaluate(async users=>{
    followingRaw=users.map((username,i)=>({username,href:'https://www.instagram.com/'+username+'/',timestamp:100+i}));
    followersRaw=[];followingMap=new Map(followingRaw.map(r=>[r.username,r]));followersMap=new Map();
    currentMode='following';buildRows();
    const imported=buildRowsForMode('following');
    if(!saveReviewedState(()=>{for(const row of imported){doneSet.add(row.username);reviewedMeta[row.username]=makeReviewMeta(row,'reviewed','fixture')}}))throw Error('Synthetic prior reviews did not persist');
    window.igcTestRequestedProfiles=[];window.open=url=>{window.igcTestRequestedProfiles.push(String(url));return null};
    showPage('list');await window.igcRefreshDoubleAvailability();
   },users);
   const card=page.locator('#igcAutomationActiveReviewStart');
   await card.scrollIntoViewIfNeeded();assert(await card.isVisible());
   assert.match(await card.innerText(),/Open 30 active profiles/);
   assert.equal(await page.locator('[data-focus-card="reviewedBadNotClosed"]').count(),0);
   await page.waitForFunction(()=>!document.getElementById('igcAutomationActiveReviewStart').disabled);
   const before=await page.evaluate(()=>window.igcAutomationActiveReviewState().rows.map(r=>r.username));
   assert.equal(before.length,35);assert(before.every(u=>u.startsWith('fixture.high')));
   await card.screenshot({path:path.join(out,'active-profiles-card-'+width+'.png'),animations:'disabled'});
   const manualBefore=manualRequests.length;
   await card.click();
   await page.waitForFunction(()=>document.getElementById('safeFocusText').textContent.includes('Requested 30 profiles'));
   const saved=await page.evaluate(()=>({kind:activeFocusBatch?.kind,rows:activeFocusBatch?.rows.map(r=>r.username),urls:window.igcTestRequestedProfiles,confirmed:Object.values(reviewedMeta).filter(r=>r.automationActiveReviewedAt).length}));
   assert.equal(saved.kind,'automation-active');assert.equal(saved.rows.length,30);assert.equal(saved.urls.length,0,'native manual review must never open the default browser');assert.equal(manualRequests.length,manualBefore+1);assert.deepEqual(manualRequests[manualBefore].usernames,saved.rows);assert.equal(saved.confirmed,0);
   assert(saved.rows.every(u=>u.startsWith('fixture.high')));assert.equal(new Set(manualRequests[manualBefore].usernames).size,30);
   assert(await card.isDisabled());
   await page.locator('#safeFocusDecision').selectOption('reviewed');
   await page.locator('#safeFocusConfirmBtn').click();
   // Must be enabled immediately by the durable transition, not a five-second polling refresh.
   assert(await card.isEnabled(),'Next batch must be immediately available after confirming saved reviews');
   assert.equal(await page.evaluate(()=>Object.values(reviewedMeta).filter(r=>r.automationActiveReviewedAt).length),30);
   await card.click();
   await page.waitForFunction(()=>document.getElementById('safeFocusText').textContent.includes('Requested 5 profiles'));
   const next=await page.evaluate(()=>activeFocusBatch?.rows.map(r=>r.username));
   assert.equal(next.length,5);assert(next.every(u=>u.startsWith('fixture.high')&&!saved.rows.includes(u)));
   await page.locator('#safeFocusDecision').selectOption('reviewed');
   await page.locator('#safeFocusConfirmBtn').click();
   assert(await card.isEnabled());
   await card.click();
   await page.waitForFunction(()=>document.getElementById('safeFocusText').textContent.includes('Requested 3 profiles'));
   const last=await page.evaluate(()=>activeFocusBatch?.rows.map(r=>r.username));
   assert.deepEqual(new Set(last),new Set(other));assert(!last.includes(unavailable));
   await page.evaluate(()=>cancelActiveFocusBatch());
   assert(await card.isEnabled(),'Cancel must immediately re-enable remaining unconfirmed profiles');
   assert.equal(await page.evaluate(()=>Object.values(reviewedMeta).filter(r=>r.automationActiveReviewedAt).length),35);
   assert.equal(await page.evaluate(()=>activeFocusBatch),null);
   assert(dialogs.some(x=>x.includes('BATCH PREVIEW')));assert(dialogs.some(x=>x.includes('BULK CONFIRMATION')));
   await ctx.close();
  }
  assert(auditRequests>=2);
  console.log('PASS active profile card: real Chromium 390/1280, persisted confirmation, 30 → 5 → 3, no duplicate or unavailable target; no Instagram navigation');
 }finally{if(browser)await browser.close();await new Promise(r=>server.close(r))}
})().catch(e=>{console.error(e);process.exitCode=1});
