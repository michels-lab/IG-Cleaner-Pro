// Real Chromium, canonical packaged HTML, synthetic local bridge only.
const assert=require('node:assert/strict'),path=require('node:path'),{pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const source=process.argv[2]||path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html');
(async()=>{
 const browser=await chromium.launch({headless:true});
 try{
  const page=await browser.newPage(),requests=[],popups=[];
  page.on('popup',p=>popups.push(p.url()));
  const local='http://127.0.0.1:31111/',endpoint=local+'api/actions/open-manual-profiles',logins=[];
  await page.route('**/*',async route=>{
   const request=route.request(),url=request.url();
   if(url.startsWith('file:'))return route.continue();
   if(!url.startsWith(local))return route.abort();
   const headers={'Access-Control-Allow-Origin':'null','Access-Control-Allow-Methods':'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers':'content-type,x-igc-bridge-token','Access-Control-Allow-Private-Network':'true'};
   if(request.method()==='OPTIONS')return route.fulfill({status:204,headers});
   if(url===local+'api/actions/open-login'||url===local+'api/open-login'){
    const body=request.postDataJSON(),lane=url.includes('/actions/')?'actions':'counts';logins.push({lane,body});
    return route.fulfill({status:200,headers,json:{...body,status:'sign_in_requested',lane,login_verified:false,relationship_action:false}});
   }
   if(url===endpoint){
    const body=request.postDataJSON();requests.push(body);
    return route.fulfill({status:200,headers,json:{...body,status:'opening',relationship_action:false,login_verified:false}});
   }
   return route.fulfill({status:400,headers,json:{error:'offline fixture'}});
  });
  await page.goto(pathToFileURL(path.resolve(source)).href+'#igc-robot=31111.fixturetoken01234567890123456789',{waitUntil:'domcontentloaded'});
  await page.waitForFunction(()=>typeof window.igcNativeManualProfileRequest==='function');
  const selected=await page.evaluate(()=>({owner:IGC_INSTAGRAM_PROFILES.owner,account:IGC_INSTAGRAM_PROFILES.active}));
  await page.evaluate(async()=>{await window.igcOpenActionLogin();await window.igcOpenCountsLogin()});
  assert.deepEqual(logins,[{lane:'actions',body:selected},{lane:'counts',body:selected}]);
  assert.match(await page.locator('#igcActionLoginNote').textContent(),/Chrome sign-in requested/);
  assert.match(await page.locator('#igcCountsLoginNote').textContent(),/Chrome sign-in requested/);
  const response=page.waitForResponse(r=>r.url()===endpoint&&r.request().method()==='POST');
  const count=await page.evaluate(()=>igcRequestFocusTabs([
   {username:'synthetic.one',href:'https://www.instagram.com/synthetic.one/'},
   {username:'synthetic.two',href:'https://www.instagram.com/synthetic.two/'}],()=>true)?.requested.length);
  assert.equal(count,2);await response;
  assert.deepEqual(requests[0],{...selected,usernames:['synthetic.one','synthetic.two']});
  await page.evaluate(()=>{
   const a=document.createElement('a');a.id='fixture-manual-profile';a.href='https://www.instagram.com/synthetic.link/';
   a.target='_blank';a.textContent='Open fixture';a.style.cssText='position:fixed;top:10px;left:10px;z-index:2147483647;background:white';
   document.body.appendChild(a);
  });
  const anchorResponse=page.waitForResponse(r=>r.url()===endpoint&&r.request().method()==='POST');
  await page.locator('#fixture-manual-profile').click();await anchorResponse;
  assert.deepEqual(requests[1],{...selected,usernames:['synthetic.link']});
  assert.equal(popups.length,0,'Native manual profile must not open a default-browser popup');
  console.log('PASS: real Chromium packaged HTML, exact scoped Focus and manual anchor requests; no external Instagram navigation');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
