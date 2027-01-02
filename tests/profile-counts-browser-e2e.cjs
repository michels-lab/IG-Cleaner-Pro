"use strict";
/* Real file:// Chromium ↔ authorized 127.0.0.1 controller acceptance.
   Instagram itself is NOT contacted; test uses an honest local fixture. */
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const http=require("node:http");
const {pathToFileURL}=require("node:url");
const {chromium}=require("playwright");

(async()=>{
 const html=path.resolve(process.argv[2]||"");
 assert(fs.existsSync(html) && html.endsWith(".html"),"Pass generated standalone HTML");
 const token="integration-test-only-secret-abcdefghijklmnopqrstuvwxyz";
 let identity=null,queries=0,staging=null,appendCalls=0,holdAppend=null;
 const results=[{username:"public.user",followers:"8765",following:"432",
  checked_at:"2026-10-12T02:00:00+00:00",source:"instagram_visible_profile_browser",
  approximate:"false",status:"ok"}];
 const server=http.createServer(async(req,res)=>{
  const h={
   "Access-Control-Allow-Origin":"null",
   "Access-Control-Allow-Headers":"Content-Type, X-IGC-Bridge-Token",
   "Access-Control-Allow-Methods":"GET, POST, OPTIONS",
   "Access-Control-Allow-Private-Network":"true",
   "Cache-Control":"no-store","Content-Type":"application/json; charset=utf-8"
  };
  function send(code,payload){res.writeHead(code,h);res.end(JSON.stringify(payload))}
  if(req.method==="OPTIONS"){res.writeHead(204,h);res.end();return}
  if(req.headers.origin && req.headers.origin!=="null"){send(403,{error:"Non-local Origin"});return}
  if(req.headers["x-igc-bridge-token"]!==token){send(403,{error:"Invalid token"});return}
  if(req.url==="/api/status"){send(200,identity?{status:"running",running:true,message:"Running fixture",
   owner:identity.owner,account:identity.account,job_id:identity.job_id,progress:1,total:1,remaining:0,attempt_count:1,queue_source:"imported",max_per_window:8000,window_minutes:20,min_delay_seconds:6,pause_every:80,pause_minutes:6,per_hour:50}:
   {status:"idle",running:false,message:"Ready",owner:"",account:"",progress:0,total:0,per_hour:50});return}
  if(req.url==="/api/results"){send(200,{...identity,rows:results});return}
  if(req.url==="/api/following"){send(200,{...identity,handle:"fixture.owner",complete:false,usernames:[]});return}
  if(req.url==="/api/queue/init"&&req.method==="POST"){
   const chunks=[];for await(const chunk of req)chunks.push(chunk);
   const body=JSON.parse(Buffer.concat(chunks).toString("utf8"));
   assert.equal(body.total,1);
   staging={owner:body.owner,account:body.account,transfer:"test-transfer",usernames:[]};
   send(200,{transfer:staging.transfer,total:body.total,received:0});
   return;
  }
  if(req.url==="/api/queue/append"&&req.method==="POST"){
   const chunks=[];for await(const chunk of req)chunks.push(chunk);
   const body=JSON.parse(Buffer.concat(chunks).toString("utf8"));
   assert.equal(body.transfer,staging.transfer);
   assert.equal(body.offset,staging.usernames.length);
   staging.usernames.push(...body.usernames);
   appendCalls++;
   if(holdAppend){const hold=holdAppend;holdAppend=null;hold.entered();await hold.wait}
   send(200,{received:staging.usernames.length,total:1});
   return;
  }
  if(req.url==="/api/auto"&&req.method==="POST"){
   const chunks=[];for await(const chunk of req)chunks.push(chunk);
   const body=JSON.parse(Buffer.concat(chunks).toString("utf8"));
   assert.deepEqual(body.usernames,[],"Imported list is transferred through validated chunks");
   assert.equal(body.use_staged_import,true);
   assert.equal(body.transfer,staging.transfer);
   assert.deepEqual(staging.usernames,["public.user"],"All imported usernames must reach the robot");
   assert.equal(body.discover_following,false,"Following browser discovery must be opt-in");
   assert.equal(body.max_per_window,8000);
   assert.equal(body.window_minutes,20);
   assert.equal(body.min_delay_seconds,6);
   assert.equal(body.pause_every,80);
   assert.equal(body.pause_minutes,6);
   identity={owner:body.owner,account:body.account,job_id:"fixture-job-"+(queries+1)};
   queries++;
   send(200,{...identity,message:"Starting fixture",status:"starting",total:1,progress:0});
   return;
  }
  send(404,{error:"Unknown route"});
 });
 await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
 const port=server.address().port;
 const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
 try{
  const context=await browser.newContext({viewport:{width:1360,height:900}});
  const page=await context.newPage();
  const errors=[];page.on("pageerror",e=>errors.push(e.message));
  await page.goto(pathToFileURL(html).href+"#igc-robot="+port+"."+token,
   {waitUntil:"domcontentloaded",timeout:60000});
  await page.locator("#igcAppShell").waitFor({state:"visible",timeout:15000});
  await page.evaluate(()=>{
   followingRaw=[{username:"public.user"}]; // Use existing imported Following list.
   showPage("automations");
   window.igcAutomationNavigate("analysis");
   window.igcCountsRender();
  });
  assert.equal(await page.locator("#igcAutomationTabAnalysis").getAttribute("aria-selected"),"true",
   "Profile Counts fixtures must explicitly select Analyze rather than exposing every robot");
  assert(!await page.locator("#igcActionRobotSection").isVisible(),
   "Read-only analysis never duplicates or exposes Unfollow action controls");
  assert(await page.locator("#page-automations #igcCountsRobotActions").isVisible(),
   "Pacing, Pause and Resume controls must be visible in Analyze");
  assert(await page.locator("#page-automations #igcCountsResume").isVisible());
  assert(await page.locator("#page-profileStats #igcCountsRobotActions").count()===0,
   "Insights must not contain robot controls");
  assert(await page.locator("#page-profileStats #igcCountsSummary").count()===0,
   "Insights must not host individual Profile Counts results");
  assert(await page.locator("#page-automations #igcCountsSummary").count()===1,
   "Automations must host all Profile Counts results and monitoring controls");
  // Hold the real localhost acknowledgment, renew the actual renderer
  // generation (A-B-A without reload in the fixture), then release it.
  let entered,release;
  const enteredPromise=new Promise(resolve=>entered=resolve);
  holdAppend={entered,wait:new Promise(resolve=>release=resolve)};
  const delayed=page.evaluate(()=>window.igcCountsRobotConnect());
  let timer;
  try{
   await Promise.race([enteredPromise,new Promise((_,reject)=>timer=setTimeout(()=>reject(Error("Staged append not reached")),8000))]);
   await page.evaluate(()=>{const original=igcActiveInstagramProfile;igcActiveInstagramProfile="ig_fixture_b";igcInstagramSwitchGeneration++;igcActiveInstagramProfile=original;igcInstagramSwitchGeneration++});
  }finally{clearTimeout(timer);release()}
  await delayed;
  assert.equal(queries,0,"A-B-A during real staged acknowledgment must not launch the controller");
  assert.equal(appendCalls,1);
  await page.locator("#page-automations #igcCountsRobotConnect button").first().click();
  // Explicit connect starts counts on the existing import; no Following dialog.

  const deadline=Date.now()+8000;
  while(queries<1&&Date.now()<deadline)
    await new Promise(resolve=>setTimeout(resolve,100));
  if(queries!==1){
    const diagnostics=await page.evaluate(()=>({
      status:document.getElementById("igcCountsRobotStatus")?.textContent,
      preview:document.getElementById("igcCountsRobotPaceNote")?.textContent,
      config:["igcCountsRobotMax","igcCountsRobotWindow","igcCountsRobotGap","igcCountsRobotRestEvery","igcCountsRobotRestMinutes"]
         .map(x=>[x,document.getElementById(x)?.value]),
      active:window.IGC_INSTAGRAM_PROFILES?.active
    }));
    throw Error("Real browser never automatically connected: "+JSON.stringify({diagnostics,queries,errors}));
  }
  assert.equal(appendCalls,2,"A fresh explicit request must restage the imported profile after stale upload");
  await page.evaluate(()=>{showPage("automations");return window.igcCountsRobotPoll()});
  await page.waitForFunction(()=>document.querySelector("#igcCountsRows")?.textContent.includes("8,765"),
   {timeout:10000});
  assert(await page.locator("#igcCountsEta").isVisible(),"Time remaining must be visible next to Profile Counts progress");
  assert.match(await page.locator("#igcCountsEta").innerText(),/finishing current pass/);
  const row=await page.locator("#igcCountsRows").innerText();
  assert(row.includes("public.user")&&row.includes("8,765")&&row.includes("432"),
   "Actual rendered profile counts missing: "+row);
  const storedRecord=await page.evaluate(async()=>{
   const ctx=window.IGC_INSTAGRAM_PROFILES;
   await window.igcCountsStorageReady();
   const scope="igc_profile_counts_v1__"+encodeURIComponent(ctx.owner)+"__"+encodeURIComponent(ctx.active);
   return new Promise((resolve,reject)=>{
    const q=indexedDB.open("ig_cleaner_profile_counts_v2",1);
    q.onsuccess=()=>{
     const db=q.result,tx=db.transaction("records","readonly");
     const item=tx.objectStore("records").get(scope+String.fromCharCode(0)+"public.user");
     item.onsuccess=()=>{resolve(item.result?.record);db.close()};
     item.onerror=()=>reject(item.error);
    };q.onerror=()=>reject(q.error)
   });
  });
  assert.equal(storedRecord.followers,"8765","Visible results must persist to IndexedDB");
  assert(errors.filter(e=>e.includes("igcCounts")).length===0,
   "UI JavaScript exceptions: "+JSON.stringify(errors));
  console.log("PASS: real file:// Chromium sent imported Following to robot without rediscovery and stored follower counts.");
  await context.close();
 }finally{await browser.close();await new Promise(resolve=>server.close(resolve))}
})().catch(err=>{console.error(err);process.exitCode=1});
