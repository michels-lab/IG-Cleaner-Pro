"use strict";
/* Opens the exact distributable file in Chromium and clicks Switch Account.
 * No real Supabase / Instagram requests, credentials or account changes. */
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const {pathToFileURL}=require("node:url");
const {chromium}=require("playwright");

(async()=>{
 const file=path.resolve(process.argv[2]||"");
 assert(file.endsWith(".html")&&fs.existsSync(file),"Pass built standalone HTML");
 const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
 const now=Math.floor(Date.now()/1000);
 const session=(email,id)=>({access_token:"offline-token-"+id,
   refresh_token:"offline-refresh-"+id,expires_at:now+3600,
   user:{id:"fixture-user-"+id,email}});
 const first=session("first@example.test","first"),second=session("second@example.test","second");
 try{
  const context=await browser.newContext({viewport:{width:1366,height:900}});
  // Network isolation: this checks session selection, never a live backend.
  await context.route("**/*",async route=>{
   if(route.request().url().startsWith("file:"))await route.continue();
   else await route.abort("blockedbyclient");
  });
  const page=await context.newPage();
  const errors=[];
  page.on("pageerror",error=>errors.push(error.message));
  await page.goto(pathToFileURL(file).href,{waitUntil:"domcontentloaded",timeout:60000});
  // Seed once in file:// localStorage before reloading into the owner scope;
  // unlike addInitScript, this cannot accidentally overwrite the switch.
  await page.evaluate(({first,second})=>{
    localStorage.setItem("igc_v12027_supabase_session",JSON.stringify(first));
    localStorage.setItem("igc_v12027_supabase_config",JSON.stringify({email:first.user.email,auto:true}));
    localStorage.setItem("igc_v120_login_accounts_v1",JSON.stringify({
      [first.user.email]:first,[second.user.email]:second}));
    localStorage.setItem("ig_v13_done",'["review-stays-local"]');
  },{first,second});
  await page.reload({waitUntil:"domcontentloaded"});
  await page.locator("#igcAppShell").waitFor({state:"visible",timeout:15000});
  await page.evaluate(()=>showPage("sync"));
  await page.locator("#igcSyncSignedIn").waitFor({state:"visible"});
  assert.match(await page.locator("#igcSyncAccount").innerText(),/first@example\.test/);
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const modal=page.locator("#igcLoginChooser");
  // The chooser is scheduled by the UI after the button click; assert the
  // settled visible result, not a race against the next microtask/frame.
  await modal.waitFor({state:"visible",timeout:15000}).catch(async error=>{
   const snapshot=await page.evaluate(()=>({
    signedIn:document.querySelector("#igcSyncSignedIn")?.offsetParent!==null,
    chooser:document.querySelector("#igcLoginChooser")?.getAttribute("style"),
    owner:JSON.parse(localStorage.getItem("igc_v12027_supabase_session")||"null")?.user?.email
   }));
   throw new Error("Switch Account chooser never became visible: "+
      JSON.stringify(snapshot)+"; "+error.message);
  });
  assert(await modal.isVisible(),"Switch Account must open a chooser, not sign out");
  // An unrelated bootstrap reload can arrive AFTER the user's click, before
  // the chooser is fully displayed. Recover only that explicit READ-ONLY
  // chooser request; never automatically switch or discard the local review.
  await page.evaluate(()=>window.igcSyncSwitchAccount());
  const originalChooserAt=await page.evaluate(()=>
    JSON.parse(sessionStorage.getItem("igc_v120_login_chooser_intent_v1"))?.at);
  assert.equal(typeof originalChooserAt,"number");
  await page.reload({waitUntil:"domcontentloaded"});
  await page.locator("#igcLoginChooser").waitFor({state:"visible",timeout:15000});
  assert.equal(await page.evaluate(()=>
    JSON.parse(sessionStorage.getItem("igc_v120_login_chooser_intent_v1"))?.at),
    originalChooserAt,"Restoring a read-only chooser must NOT extend its 12s expiry");
  assert.equal(await page.locator("#igcLoginChooser").count(),1,
    "Cold-start reload restores exactly one read-only chooser");
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "first@example.test","Restoring a chooser must not choose a different account");
  assert.equal(await page.evaluate(()=>localStorage.getItem("ig_v13_done")),
    '["review-stays-local"]',"Restored chooser preserves prior review state");
  // A legitimate startup synchronization can be in progress when the chooser
  // is opened. The chooser is read-only; selecting an account is not permitted
  // until both the action robot and account sync report safe admission.
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().ready===true,
    null,{timeout:20000}).catch(async error=>{
    const gate=await page.evaluate(()=>window.igcSyncSwitchState?.()||{code:"missing"});
    throw new Error("Switch Account remained unsafe to select ("+gate.code+"): "+error.message);
  });
  const options=modal.locator("button");
  assert((await options.count())>=4,"Two logins, add and cancel expected");
  await options.filter({hasText:"second@example.test"}).click();
  // The account activation and reload are asynchronous. A Playwright click
  // may return before navigation; the old DOM is still valid at that moment.
  await page.waitForFunction(()=>{
   try{return JSON.parse(localStorage.getItem("igc_v12027_supabase_session")||"null")?.user?.email==="second@example.test"}
   catch{return false}
  },null,{timeout:15000}).catch(async error=>{
   const snapshot=await page.evaluate(()=>({
    owner:JSON.parse(localStorage.getItem("igc_v12027_supabase_session")||"null")?.user?.email,
    remembered:Object.keys(JSON.parse(localStorage.getItem("igc_v120_login_accounts_v1")||"{}")),
    chooser:!!document.querySelector("#igcLoginChooser"),
    status:document.querySelector("#igcSyncStatus")?.textContent,
    visibleAccount:document.querySelector("#igcSyncAccount")?.textContent,
    developer:!!window.igcDevAudit
   }));
   throw new Error("Saved account switch did not complete: "+
     JSON.stringify(snapshot)+"; page errors="+JSON.stringify(errors)+"; "+error.message);
  });
  await page.waitForFunction(()=>window.IGC_INSTAGRAM_PROFILES?.owner&&
      document.querySelector("#igcAppShell")?.offsetParent!==null,
      null,{timeout:15000});
  await page.evaluate(()=>showPage("sync"));
  await page.waitForFunction(()=>document.querySelector("#igcSyncAccount")?.textContent?.includes("second@example.test"),
   null,{timeout:15000});
  assert.match(await page.locator("#igcSyncAccount").innerText(),/second@example\.test/,
    "Switch should move into the selected owner, not Sign out");
  const stored=await page.evaluate(()=>({
    owner:JSON.parse(localStorage.getItem("igc_v12027_supabase_session")||"null")?.user?.email,
    wallet:Object.keys(JSON.parse(localStorage.getItem("igc_v120_login_accounts_v1")||"{}")),
    review:localStorage.getItem("ig_v13_done")
  }));
  assert.equal(stored.owner,"second@example.test");
  assert(stored.wallet.includes("first@example.test")&&stored.wallet.includes("second@example.test"));
  assert.equal(stored.review,'["review-stays-local"]');
  assert(!errors.some(x=>/igcSyncSwitchAccount|activateRemembered|SyntaxError/.test(x)),
      "No Switch Account script errors: "+JSON.stringify(errors));
  // Regression #264: a robot can become active AFTER the chooser checks its
  // admission gate but BEFORE the saved-account activation checks its own.
  // Previously the UI closed the chooser first and then silently vetoed the
  // account change, leaving the operator with no selector or explanation.
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const racedChooser=page.locator("#igcLoginChooser");
  await racedChooser.waitFor({state:"visible",timeout:5000});
  // Wait for startup sync to settle again after the real owner reload.
  // Arm the synthetic race at the actual click boundary; unrelated
  // background guard reads must not consume the one allowed admission.
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().ready===true,
    null,{timeout:20000});
  const raceTarget=racedChooser.locator("button").filter({hasText:"first@example.test"});
  await raceTarget.evaluate(button=>{
    window.__switchRaceChecks=0;
    button.addEventListener("click",()=>{
      window.igcAutoSwitchGuard=()=>++window.__switchRaceChecks===1;
    },{capture:true,once:true});
  });
  // A periodic sync may start between Playwright's readiness poll and its
  // mouse dispatch. Arm and dispatch the real DOM click in the same browser
  // task as a fresh production readiness check; do not bypass either guard.
  await page.waitForFunction(()=>{
    if(window.igcSyncSwitchState?.().ready!==true)return false;
    const button=[...document.querySelectorAll("#igcLoginChooser button")]
      .find(b=>b.textContent.includes("first@example.test"));
    if(!button||button.disabled)return false;
    button.click();return true;
  },null,{timeout:20000});
  await page.waitForFunction(()=>
    window.__switchRaceChecks>=2 &&
    document.querySelector("#igcLoginChooser")?.open &&
    document.querySelector("#igcLoginChooser")?.textContent?.includes("Pause the Instagram robot"),
    null,{timeout:10000}).catch(async error=>{
      const state=await page.evaluate(()=>({
        checks:window.__switchRaceChecks,
        open:document.querySelector("#igcLoginChooser")?.open,
        note:document.querySelector("#igcLoginChooser [role=status]")?.textContent
      }));
      throw new Error("Late guard veto not observed: "+JSON.stringify(state)+"; "+error.message);
    });
  assert(await racedChooser.isVisible(),
    "An activation denied by a LATE robot guard must keep saved accounts visible");
  assert(await racedChooser.locator("button").filter({hasText:"first@example.test"}).isEnabled(),
    "The rejected switch must restore controls for a later valid choice");
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","Late robot veto must NEVER mutate the signed-in user");
  assert.equal(await page.evaluate(()=>localStorage.getItem("ig_v13_done")),
    '["review-stays-local"]',"Late guard veto preserves local review history");
  await page.evaluate(()=>{window.igcAutoSwitchGuard=()=>true});
  await racedChooser.getByText("Cancelar",{exact:true}).click();
  assert.equal(await page.evaluate(()=>
    sessionStorage.getItem("igc_v120_login_chooser_intent_v1")),null,
    "Cancel must clear chooser intent synchronously, not await the close event");
  // Cancel means cancel: even a subsequent reload must NOT resurrect the
  // chooser or replay any pending account switch.
  await page.reload({waitUntil:"domcontentloaded"});
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().code!==undefined,
    null,{timeout:15000});
  await page.waitForTimeout(250);
  assert.equal(await page.locator("#igcLoginChooser").count(),0,
    "An explicitly dismissed chooser must not reappear after reload");
  await page.evaluate(()=>showPage("sync"));
  await page.locator("#igcSyncSignedIn").waitFor({state:"visible"});
  // Simulate a token refresh failure on a remembered but expired session.
  // Async failure must also keep the chooser; no phantom logout or change.
  await page.evaluate(()=>{
    const key="igc_v120_login_accounts_v1";
    const wallet=JSON.parse(localStorage.getItem(key));
    wallet["first@example.test"].expires_at=1;
    localStorage.setItem(key,JSON.stringify(wallet));
  });
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const expiredChooser=page.locator("#igcLoginChooser");
  await expiredChooser.waitFor({state:"visible",timeout:5000});
  await expiredChooser.locator("button").filter({hasText:"first@example.test"}).click();
  await page.waitForFunction(()=>
    document.querySelector("#igcLoginChooser")?.open &&
    document.querySelector("#igcLoginChooser")?.textContent?.includes("No se cambió de cuenta."),
    null,{timeout:15000});
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","Failed expired-session refresh cannot change owners");
  assert(await expiredChooser.locator("button").filter({hasText:"first@example.test"}).isEnabled());
  await expiredChooser.getByText("Cancelar",{exact:true}).click();
  // Regression: a REMEMBERED session refresh must NOT provisionally overwrite
  // the currently signed-in owner during a pending HTTP response. If a robot
  // starts in the meantime, the final gate denies switching after response.
  await page.evaluate(()=>{
    const original=window.fetch;
    window.__originalSwitchFetch=original;
    window.__switchRefreshRequested=false;
    window.fetch=(url,opts)=>{
      if(String(url).includes("/auth/v1/token?grant_type=refresh_token")){
        window.__switchRefreshRequested=true;
        return new Promise(resolve=>{
          window.__resolveSwitchRefresh=()=>resolve({ok:true,text:async()=>JSON.stringify({
            access_token:"offline-renewed-first",refresh_token:"offline-new-refresh",
            expires_at:Math.floor(Date.now()/1000)+3600,
            user:{id:"fixture-user-first",email:"first@example.test"}
          })});
        });
      }
      return original(url,opts);
    };
  });
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const pendingChooser=page.locator("#igcLoginChooser");
  await pendingChooser.waitFor({state:"visible"});
  await pendingChooser.locator("button").filter({hasText:"first@example.test"}).click();
  await page.waitForFunction(()=>window.__switchRefreshRequested &&
    typeof window.__resolveSwitchRefresh==="function",null,{timeout:10000});
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","An in-flight token refresh may NOT persist another owner early");
  assert.equal(await page.locator("#igcSyncAccount").innerText(),"second@example.test");
  await page.evaluate(()=>{
    window.igcAutoSwitchGuard=()=>false;
    window.__resolveSwitchRefresh();
  });
  await page.waitForFunction(()=>
    document.querySelector("#igcLoginChooser")?.open &&
    document.querySelector("#igcLoginChooser")?.textContent?.includes("Pause the Instagram robot"),
    null,{timeout:10000});
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","A newly activated robot vetoes a completed refresh before commit");
  await page.evaluate(()=>{
    window.fetch=window.__originalSwitchFetch;
    window.igcAutoSwitchGuard=()=>true;
  });
  await pendingChooser.getByText("Cancelar",{exact:true}).click();
  await page.evaluate(()=>{
    const key="igc_v120_login_accounts_v1";
    const wallet=JSON.parse(localStorage.getItem(key));
    wallet["first@example.test"].expires_at=Math.floor(Date.now()/1000)+3600;
    localStorage.setItem(key,JSON.stringify(wallet));
  });
  // Simulate a real action robot starting AFTER the chooser was displayed.
  // The account button must not close it or change session mid-action.
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().ready===true,
    null,{timeout:20000});
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const protectedChooser=page.locator("#igcLoginChooser");
  await protectedChooser.waitFor({state:"visible",timeout:5000});
  await page.evaluate(()=>{window.igcAutoSwitchGuard=()=>false});
  assert.equal(await page.evaluate(()=>window.igcSyncSwitchState().code),"automation_active");
  await protectedChooser.locator("button").filter({hasText:"first@example.test"}).click();
  assert(await protectedChooser.isVisible(),"Robot action veto must preserve the chooser for later manual review");
  assert.equal(await page.evaluate(()=>JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","Robot veto must not switch current saved owner");
  await page.evaluate(()=>{window.igcAutoSwitchGuard=()=>true});
  await protectedChooser.getByText("Cancelar",{exact:true}).click();
  // The robot may become active between paint of the account button and
  // the click. Showing the read-only chooser must not be vetoed; changing
  // accounts from it is still guarded on every selection.
  await page.evaluate(()=>{window.igcAutoSwitchGuard=()=>false});
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const activeChooser=page.locator("#igcLoginChooser");
  await activeChooser.waitFor({state:"visible",timeout:5000});
  assert.match(await activeChooser.innerText(),/Pause the Instagram robot/);
  await activeChooser.locator("button").filter({hasText:"first@example.test"}).click();
  assert.equal(await page.evaluate(()=>
    JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
    "second@example.test","An active robot must NEVER change the signed-in owner.");
  assert(await activeChooser.isVisible(),"A vetoed choice must leave the chooser readable");
  await page.evaluate(()=>{window.igcAutoSwitchGuard=()=>true});
  await activeChooser.getByText("Cancelar",{exact:true}).click();
  // An explicitly expired/malformed chooser intent cannot resurrect
  // stale dialogs on a later restart. Only recent user intent is recoverable.
  await page.evaluate(()=>{
    sessionStorage.setItem("igc_v120_login_chooser_intent_v1",
      JSON.stringify({owner:"second@example.test",at:Date.now()-60000,read_only:true}));
  });
  await page.reload({waitUntil:"domcontentloaded"});
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().code!==undefined,
    null,{timeout:15000});
  await page.waitForTimeout(250);
  assert.equal(await page.locator("#igcLoginChooser").count(),0,
    "Expired chooser intent must not silently re-open");
  assert.equal(await page.evaluate(()=>
    sessionStorage.getItem("igc_v120_login_chooser_intent_v1")),null,
    "Expired intent should be removed");
  // An intent from another Supabase owner must not appear in this
  // owner's window; this is a read-only visibility boundary as well as an
  // action-admission boundary.
  await page.evaluate(()=>{
    sessionStorage.setItem("igc_v120_login_chooser_intent_v1",
      JSON.stringify({owner:"first@example.test",at:Date.now(),read_only:true}));
  });
  await page.reload({waitUntil:"domcontentloaded"});
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().code!==undefined,
    null,{timeout:15000});
  await page.waitForTimeout(250);
  assert.equal(await page.locator("#igcLoginChooser").count(),0,
    "A stale chooser from account A must never appear for account B");
  assert.equal(await page.evaluate(()=>
    sessionStorage.getItem("igc_v120_login_chooser_intent_v1")),null);
  // Native Escape dismissal must also clear its intent synchronously,
  // before the dialog's asynchronous 'close' event can be interrupted.
  await page.evaluate(()=>showPage("sync"));
  await page.locator("#igcSyncSignedIn").waitFor({state:"visible"});
  await page.getByRole("button",{name:"Cambiar cuenta"}).click();
  const escapeChooser=page.locator("#igcLoginChooser");
  await escapeChooser.waitFor({state:"visible"});
  await escapeChooser.press("Escape");
  assert.equal(await page.evaluate(()=>
    sessionStorage.getItem("igc_v120_login_chooser_intent_v1")),null);
  await page.reload({waitUntil:"domcontentloaded"});
  await page.waitForFunction(()=>window.igcSyncSwitchState?.().code!==undefined,
    null,{timeout:15000});
  await page.waitForTimeout(250);
  assert.equal(await page.locator("#igcLoginChooser").count(),0,
    "Escape must not restore the dismissed selector on reload");
  // Repeat cold-start reloads after the legitimate account change. Both
  // sessions and local history must survive, with no phantom logout or
  // intermittent missing chooser while initialization/sync is settling.
  for(let cycle=1;cycle<=4;cycle++){
   await page.reload({waitUntil:"domcontentloaded"});
   await page.locator("#igcAppShell").waitFor({state:"visible",timeout:15000});
   await page.evaluate(()=>showPage("sync"));
   await page.locator("#igcSyncSignedIn").waitFor({state:"visible",timeout:15000});
   await page.getByRole("button",{name:"Cambiar cuenta"}).click();
   const reopened=page.locator("#igcLoginChooser");
   await reopened.waitFor({state:"visible",timeout:8000}).catch(async error=>{
    const gate=await page.evaluate(()=>window.igcSyncSwitchState?.()?.code||"missing");
    throw new Error("Cold-start cycle "+cycle+" failed to show chooser, gate="+gate+
      ": "+error.message);
   });
   assert.match(await reopened.innerText(),/first@example\.test/);
   assert.match(await reopened.innerText(),/second@example\.test/);
   assert.equal(await page.evaluate(()=>
     JSON.parse(localStorage.getItem("igc_v12027_supabase_session")).user.email),
     "second@example.test","The chooser must not switch owner without selecting one.");
   assert.equal(await page.evaluate(()=>
     localStorage.getItem("ig_v13_done")),'["review-stays-local"]');
   await reopened.getByText("Cancelar",{exact:true}).click();
  }
  console.log("PASS: four cold-start account chooser reloads, active robot read-only chooser, no unsafe change");
  console.log("PASS: real Chromium chooser supports startup sync, account change and late robot veto");
  await context.close();
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
