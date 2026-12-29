"use strict";
/* Real running Chromium screenshot acceptance of the distributable Desktop HTML. */
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const assert = require("node:assert/strict");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright");

(async () => {
  const root = path.resolve(__dirname, "..");
  const entry = process.env.IGC_VISUAL_HTML
    ? path.resolve(process.env.IGC_VISUAL_HTML)
    : path.join(root, "desktop/ig_cleaner_pro_v120_27_synced_companion.html");
  assert(fs.existsSync(entry), "Exact built candidate HTML is missing");
  const destination = path.join(root, "artifacts/desktop-visual");
  fs.mkdirSync(destination, {recursive:true});
  const sha = process.env.GITHUB_SHA || process.env.IGC_SOURCE_SHA;
  assert.match(sha || "", /^[0-9a-f]{40}$/i, "Full candidate source SHA required");
  const digest = v => crypto.createHash("sha256").update(v).digest("hex");
  const browser = await chromium.launch({headless:true, args:["--no-sandbox"]});
  const shots = [];
  try {
    for(const viewport of [
      {name:"compact",width:390,height:844},
      {name:"wide",width:1360,height:900}
    ]) {
      const context = await browser.newContext({viewport:{width:viewport.width,height:viewport.height}});
      const page = await context.newPage();
      const fileUrl=pathToFileURL(entry).href;
      await page.goto(fileUrl,{waitUntil:"domcontentloaded",timeout:60000});
      await page.locator("#igcAppShell").waitFor({state:"visible"});
      // Regression for screenshot where "Datos anteriores" was cropped to "Dat":
      // the active label must wrap in full, the selector has its own complete
      // row, and account actions cannot steal its horizontal width.
      await page.waitForFunction(() =>
        document.getElementById('igcInstagramCloudStatus')?.textContent?.includes('Cuenta'));
      const fullHandle='full_instagram_identity_987654';
      const identityGeometry=await page.evaluate(handle=>{
        const registry=window.IGC_INSTAGRAM_PROFILES;
        registry.setAccounts([
          {account_key:'legacy',username:handle,label:'Datos anteriores'},
          {account_key:'ig_preview_second123',username:'another_instagram_account_long'}
        ]);
        const full=document.getElementById('igcInstagramActiveFullName');
        const picker=document.getElementById('igcInstagramIdentity');
        const row=document.querySelector('.igc-profile-select-row');
        const buttons=document.querySelector('.igc-profile-actions');
        const status=document.getElementById('igcInstagramCloudStatus');
        const fullRect=full.getBoundingClientRect();
        const pickerRect=picker.getBoundingClientRect();
        const rowRect=row.getBoundingClientRect();
        const buttonsRect=buttons.getBoundingClientRect();
        return {
          selected:full.textContent,options:[...picker.options].map(o=>o.textContent),
          clipped:full.scrollWidth>full.clientWidth+2,
          fullVisible:fullRect.width>100&&fullRect.height>14,
          pickerWidth:pickerRect.width,rowWidth:rowRect.width,
          pickerBottom:pickerRect.bottom,buttonsTop:buttonsRect.top,
          buttonCount:buttons.querySelectorAll('button').length,
          status:status.textContent
        };
      },fullHandle);
      assert.equal(identityGeometry.selected,'@'+fullHandle+' · Datos anteriores',
        'P0: full active Instagram name is not shown');
      assert(identityGeometry.options.some(n=>n.includes('another_instagram_account_long')),
        'Another Instagram workspace is missing from visible switcher choices');
      assert(identityGeometry.fullVisible&&!identityGeometry.clipped,
        'P0: active Instagram profile name is cropped: '+JSON.stringify(identityGeometry));
      assert(identityGeometry.pickerWidth>=identityGeometry.rowWidth-4,
        'P0: account buttons are stealing width from Instagram selector: '+JSON.stringify(identityGeometry));
      assert(identityGeometry.pickerBottom<=identityGeometry.buttonsTop+2,
        'P0: account buttons overlap/drop into selector row: '+JSON.stringify(identityGeometry));
      assert.equal(identityGeometry.buttonCount,5,'Profile controls must remain accessible');
      assert(identityGeometry.status.includes('Cuenta'),
        'Signed-out Desktop should clearly ask users to connect their cloud account');

      // Real Chromium parses stray backslash-n outside <style> as visible
      // text nodes and lifts them above the shell. Source/PNG checks alone
      // previously missed this exact regression.
      const unexpectedText = await page.evaluate(() => {
        const shell = document.querySelector('#igcAppShell');
        const beforeShell = [];
        for (let node = document.body.firstChild; node && node !== shell; node = node.nextSibling) {
          if (node.nodeType === Node.TEXT_NODE && node.textContent.trim()) {
            beforeShell.push(node.textContent.trim());
          }
        }
        return {beforeShell, shellTop: shell.getBoundingClientRect().top};
      });
      assert.equal(unexpectedText.beforeShell.length, 0,
        'Unexpected raw text above the sidebar: ' + JSON.stringify(unexpectedText.beforeShell));
      assert(unexpectedText.shellTop >= -2 && unexpectedText.shellTop <= 2,
        'App shell displaced by stray HTML text: ' + JSON.stringify(unexpectedText));

      // A previously empty legacy Focus review was visible under Automations.
      const modalLifecycle=await page.evaluate(()=>{
        const modal=document.getElementById('extraFocusModal');
        const initial=getComputedStyle(modal).display;
        modal.classList.add('show');modal.style.display='flex';
        const open=getComputedStyle(modal).display,position=getComputedStyle(modal).position;
        closeExtraFocusModal();
        const closed=getComputedStyle(modal).display;
        showPage('list');
        modal.classList.add('show');modal.style.display='flex';
        showPage('automations');
        const navigated=getComputedStyle(modal).display;
        showPage('moduleDashboard');
        return {initial,open,position,closed,navigated};
      });
      assert.deepEqual(modalLifecycle,{initial:'none',open:'flex',position:'fixed',closed:'none',navigated:'none'});
      const headerAbout=page.locator(".igc-commandbar > #aboutDeveloperBtn");
      assert(await headerAbout.isVisible(), "About must be visible in the permanent top header");
      const initialBounds=await headerAbout.boundingBox();
      assert(initialBounds && initialBounds.x>=0 && initialBounds.x+initialBounds.width<=viewport.width,
        "Header About is clipped outside the viewport: "+JSON.stringify(initialBounds));
      await page.locator(".igc-workspace").evaluate(el=>el.scrollTop=el.scrollHeight);
      assert(await headerAbout.isVisible(), "About disappeared after scrolling workspace");
      async function capture(surface, section) {
        const name=`${surface}-${viewport.name}-${section}.png`;
        const file=path.join(destination,name);
        await page.screenshot({path:file, animations:"disabled", fullPage:false});
        const data=fs.readFileSync(file);
        assert(data.length>3000, "Screenshot unexpectedly empty");
        assert(data.subarray(0,8).equals(Buffer.from([137,80,78,71,13,10,26,10])), "Invalid PNG");
        assert.equal(data.readUInt32BE(16), viewport.width, "Screenshot width mismatch");
        assert.equal(data.readUInt32BE(20), viewport.height, "Screenshot height mismatch");
        shots.push({platform:"desktop",surface,section,viewport:viewport.name,
          width:viewport.width,height:viewport.height,path:name,sha256:digest(data),
          capture_method:"running-browser"});
      }
      await capture("home","initial");
      await page.locator("#aboutDeveloperBtn").click();
      const modal=page.locator("#aboutDeveloperOverlay");
      await modal.waitFor({state:"visible"});
      assert(await page.locator(".aboutDeveloperCard").isVisible(), "Developer panel absent");
      assert.equal(await page.locator(".aboutBrandRow > div").count(), 2, "Brand logos must be adjacent");
      const brandLogos=await page.locator(".aboutBrandRow img").evaluateAll(ims=>ims.map(img=>{
        const r=img.getBoundingClientRect(); return {top:r.top,left:r.left,width:r.width,height:r.height};
      }));
      assert.equal(brandLogos.length,2);
      assert(Math.abs(brandLogos[0].top-brandLogos[1].top)<25,
        "App and Michel's Lab logos are not aligned horizontally");
      const face=await page.locator(".aboutPortraitImg").boundingBox();
      assert(face&&face.height>=180,"Developer portrait must be large and readable");
      const socialsBox=await page.locator(".aboutSocials").boundingBox();
      assert(socialsBox && socialsBox.x>face.x+face.width-5,
        "Social links must form a list alongside the portrait");
      assert(await page.locator(".aboutBrandMini").isVisible(), "Michel's Lab card absent");
      assert(await page.locator(".aboutBrandTag").innerText() === "TOOLS WITH IDENTITY.", "Brand slogan mismatch");
      assert.equal(await page.locator(".aboutSocial").count(),5,"All five socials must be present");
      const imgs=await page.locator("#aboutDeveloperOverlay img").evaluateAll(imgs =>
        imgs.map(im=>({alt:im.alt,loaded:im.complete && im.naturalWidth>0})));
      assert(imgs.length>=3 && imgs.every(im=>im.loaded), "Author/product/studio images must load in real browser");
      if (viewport.name === "compact") {
        const firstView = await page.evaluate(() => {
          const selectors=[
            ".aboutProductMark",".aboutAvatar",".aboutBrandMini",".aboutBrandTag",
            ...Array.from({length:5},(_,i)=>`.aboutSocial:nth-child(${i+1})`)
          ];
          return selectors.map(selector=>{
            const el=document.querySelector(selector);
            const r=el?.getBoundingClientRect();
            return {selector,visible:!!r&&r.width>0&&r.height>0
                &&r.top>=0&&r.bottom<=window.innerHeight-4,
                top:r?.top,bottom:r?.bottom};
          });
        });
        assert(firstView.every(v=>v.visible),
          "P0: compact About must show author, Lab/slogan and all five social links without scrolling: "+
          JSON.stringify(firstView.filter(v=>!v.visible)));
      }
      if (viewport.name === "compact") {
        const geometry=await page.evaluate(()=>{
          const mark=document.querySelector(".aboutProductMark")?.getBoundingClientRect();
          const image=document.querySelector(".aboutOfficialLockup")?.getBoundingClientRect();
          const close=document.querySelector("#aboutDeveloperClose")?.getBoundingClientRect();
          const shell=document.querySelector(".aboutShell")?.getBoundingClientRect();
          if(!mark||!image||!close||!shell)return {valid:false,reason:"missing geometry"};
          const contained=image.left>=mark.left && image.right<=mark.right &&
              image.top>=mark.top && image.bottom<=mark.bottom;
          const overlap=image.left < close.right && image.right > close.left &&
              image.top < close.bottom && image.bottom > close.top;
          const withinShell=mark.left>=shell.left && mark.right<=shell.right;
          return {valid:contained&&!overlap&&withinShell,contained,overlap,withinShell,
              mark:{x:mark.x,width:mark.width},image:{x:image.x,width:image.width}};
        });
        assert(geometry.valid, "P0: compact product logo spills/overlaps close action: "+JSON.stringify(geometry));
      }
      await capture("about","initial");
      const links=page.locator(".aboutSocial");
      const boxes=await links.evaluateAll(xs=>xs.map(e=>e.getBoundingClientRect().top));
      assert(boxes.every((y,i)=>i===0||y>boxes[i-1]),
        "Social links should be one vertical list, never a tile grid");
      await links.last().scrollIntoViewIfNeeded();
      for(let k=0;k<5;k++){
        const url=await links.nth(k).getAttribute("href");
        assert(/^https?:\/\/|^mailto:/.test(url||""), "Broken social link target");
        assert((await links.nth(k).innerText()).trim().length>4,"Social link missing readable label");
      }
      await capture("about","socials");
      await page.locator("#aboutDeveloperClose").click();
      assert(!(await modal.isVisible()),"About close action must work");

      // Capture the actual changed Automations screen at both viewports.
      // Fixture exposes the human-only recovery surface; no live Instagram
      // verification is attempted and no robot action is authorized.
      await page.evaluate(() => {
        showPage('automations');
        window.igcAutomationNavigate('analysis');
        document.getElementById('igcCountsAuthFallback').style.display='block';
        document.getElementById('igcActionAuthFallback').style.display='block';
        document.getElementById('igcCountsManualCSV').style.display='flex';
        document.getElementById('igcCountsManualHelp').style.display='block';
      });
      const recovery=page.locator('#igcCountsAuthFallback');
      const manual=page.locator('#igcCountsManualCSV');
      await recovery.scrollIntoViewIfNeeded();
      assert(await recovery.isVisible(), 'Automations must expose manual CAPTCHA recovery');
      assert(await manual.isVisible(), 'Manual CSV tools must remain available');
      const recoveryBox=await recovery.boundingBox();
      assert(recoveryBox && recoveryBox.width>=200 && recoveryBox.width<=viewport.width+2,
        'CAPTCHA recovery panel clips on '+viewport.name+': '+JSON.stringify(recoveryBox));
      const pendingManual=recovery.getByRole('button',{name:'Review Pending manually'});
      assert(await pendingManual.isVisible(), 'Manual Pending review action is missing');
      await capture('automations','manual-recovery');
      await pendingManual.click();
      assert(await page.locator('#page-pendingRequests').isVisible(),
        'Manual recovery must navigate to Pending, not start an action robot');
      await page.evaluate(() => {showPage('automations');window.igcAutomationNavigate('analysis');});
      if (viewport.name === "wide") {
        // Exercise real account switches and reload persistence without a real
        // Instagram export or backend credentials. Same usernames must never
        // inherit another Instagram identity's local review state.
        const idA="ig_aaaaaaaa12345678", idB="ig_bbbbbbbb12345678";
        await page.evaluate(() => {
          window.localStorage.setItem('igc_v12027_supabase_config',JSON.stringify({email:'qa-owner-one@example.test',auto:false}));
          window.location.reload();
        });
        await page.locator('#igcInstagramIdentity').waitFor({state:'visible'});
        const firstOwner=await page.evaluate(() => window.IGC_INSTAGRAM_PROFILES.owner);
        await page.evaluate(([a,b]) => {
          window.IGC_INSTAGRAM_PROFILES.setAccounts([
            {account_key:'legacy',label:'Datos anteriores'},
            {account_key:a,username:'profile.one'},
            {account_key:b,username:'profile.two'}
          ]);
          window.localStorage.setItem('ig_v13_done',JSON.stringify(['only_legacy']));
          window.IGC_INSTAGRAM_PROFILES.switch(a);
        },[idA,idB]);
        await page.waitForFunction(([key]) => window.IGC_INSTAGRAM_PROFILES.active===key,[idA]);
        const cleanA=await page.evaluate(() => ({
          old:localStorage.getItem('ig_v13_done'),
          selected:document.getElementById('igcInstagramIdentity')?.value
        }));
        assert.equal(cleanA.old,null,'New Instagram profile inherits legacy reviews');
        assert.equal(cleanA.selected,idA,'Desktop selected identity did not update');
        await page.evaluate(() => {
          localStorage.setItem('ig_v13_done',JSON.stringify(['only_profile_one']));
          window.IGC_INSTAGRAM_PROFILES.switch('ig_bbbbbbbb12345678');
        });
        await page.waitForFunction(([key]) => window.IGC_INSTAGRAM_PROFILES.active===key,[idB]);
        const cleanB=await page.evaluate(() => localStorage.getItem('ig_v13_done'));
        assert.equal(cleanB,null,'Instagram profile B inherited profile A reviews');
        await page.evaluate(() => window.IGC_INSTAGRAM_PROFILES.switch('ig_aaaaaaaa12345678'));
        await page.waitForFunction(([key]) => window.IGC_INSTAGRAM_PROFILES.active===key,[idA]);
        const recoveredA=await page.evaluate(() => JSON.parse(localStorage.getItem('ig_v13_done')||'[]'));
        assert.deepEqual(recoveredA,['only_profile_one'],'Profile A review history was lost on switching');
        await page.evaluate(() => window.IGC_INSTAGRAM_PROFILES.switch('legacy'));
        await page.waitForFunction(() => window.IGC_INSTAGRAM_PROFILES.active==='legacy');
        const recoveredLegacy=await page.evaluate(() => JSON.parse(localStorage.getItem('ig_v13_done')||'[]'));
        assert.deepEqual(recoveredLegacy,['only_legacy'],'Original legacy review history was changed');
        await page.evaluate(() => {
          window.localStorage.setItem('igc_v12027_supabase_config',JSON.stringify({email:'qa-owner-two@example.test',auto:false}));
          window.location.reload();
        });
        await page.locator('#igcInstagramIdentity').waitFor({state:'visible'});
        const otherOwner=await page.evaluate(() => ({
          owner:window.IGC_INSTAGRAM_PROFILES.owner,
          rows:window.IGC_INSTAGRAM_PROFILES.accounts,
          active:window.IGC_INSTAGRAM_PROFILES.active
        }));
        assert.notEqual(firstOwner,otherOwner.owner,'Two app logins shared the same local registry');
        assert.equal(otherOwner.rows.length,0,'Second app login can discover first login Instagram profiles');
        assert.equal(otherOwner.active,'legacy','Second app login inherited selected Instagram');
      }
      await context.close();
    }
  } finally {await browser.close();}
  const manifest={
    schema:"igc-desktop-runtime-visual-v1",
    source_commit:sha,
    html_sha256:digest(fs.readFileSync(entry)),
    screenshots:shots,
    reviewed_in:"automated real Chromium run",
    physical_device_acceptance:"not_claimed"
  };
  fs.writeFileSync(path.join(destination,"manifest.json"),JSON.stringify(manifest,null,2)+"\n");
  assert.equal(shots.length,8);
  console.log("SUCCESS: Desktop Home, About and Automations/manual recovery eight runtime screenshots verified");
})().catch(err=>{console.error(err);process.exitCode=1});
