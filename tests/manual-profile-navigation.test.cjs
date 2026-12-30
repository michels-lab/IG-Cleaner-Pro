const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'../desktop/ig_cleaner_pro_v120_27_synced_companion.html'),'utf8').replace(/\r\n/g,'\n');
const section=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+1);assert(i>=0&&j>i,'missing '+a);return html.slice(i,j)};
const signIn=section("if(actionBridge){\n const loginControl=document.getElementById('igcActionLoginControl')","// Windows manual review uses the already-initialized normal Automations");
const countsSignIn=section('window.igcOpenCountsLogin=async function(){','function rememberCountsControl(s,state){');
assert.match(html,/id="igcActionLoginControl"/);assert.match(html,/id="igcCountsLoginControl"/);
const hook=section('// Windows manual review uses the already-initialized normal Automations','// Owner-authorized on-demand LIVE relationship snapshot.');
const router=section('function igcRequestFocusTabs(','function igcPendingReviewMatches(');
const row=u=>({username:u,href:'https://www.instagram.com/'+u+'/'});
function fixture(native=true){
 let generation=1,account='ig_accounta',owner='u_ab_8',requests=[],tabs=[],messages=[],handlers={};
 let modal={style:{display:'flex'}},label={textContent:''},batch={rows:[row('one')]};
 let gate=null,reply=body=>({...body,status:'opening',relationship_action:false});
 const registry={get owner(){return owner},get active(){return account},get generation(){return generation},verified:true};
 const window={IGC_INSTAGRAM_PROFILES:registry,open:(...args)=>tabs.push(args)};
 const c=vm.createContext({window,document:{getElementById:id=>id==='safeFocusPopup'?modal:label,addEventListener:(name,fn)=>handlers[name]=fn},URL,
  actionBridge:native?{port:1}:null,activeFocusBatch:batch,actionOwner:()=>({owner,account}),igcOwnerFingerprint:()=>owner,
  igcLocalLedgerScope:()=>JSON.stringify([owner,account,generation]),msg:(m)=>messages.push(m),
  requestAction:async(endpoint,body)=>{requests.push({endpoint,body});if(gate)await gate;return reply(body)}});
 vm.runInContext(signIn+'\n'+hook+'\n'+router,c);
 return {window,requests,tabs,messages,handlers,label,c,switch:()=>{generation++;account=account==='ig_accounta'?'ig_accountb':'ig_accounta'},reply:fn=>reply=fn,hold:p=>gate=p};
}
const tick=()=>new Promise(r=>setImmediate(r));
(async()=>{
 const login=fixture();login.reply(body=>({...body,status:'sign_in_requested',lane:'actions',relationship_action:false,login_verified:false}));
 await login.window.igcOpenActionLogin();assert.equal(login.requests[0].endpoint,'open-login');
 assert.match(login.label.textContent,/Chrome sign-in requested/);
 const countsNote={textContent:''},countRequests=[],countScope={owner:'u_ab_8',account:'ig_accountb'};
 const countContext=vm.createContext({window:{},document:{getElementById:()=>countsNote},captureCountsScope:()=>countScope,
  scopedCountsBridge:async(s,endpoint,body)=>{countRequests.push({endpoint,body});return {...body,status:'sign_in_requested',lane:'counts',relationship_action:false,login_verified:false}},
  countsEvidenceScope:(s,r)=>assert.equal(s.account,r.account),countsScopeCurrent:()=>true});
 vm.runInContext(countsSignIn,countContext);await countContext.window.igcOpenCountsLogin();
 assert.deepEqual(JSON.parse(JSON.stringify(countRequests)),[{endpoint:'open-login',body:countScope}]);
 assert.match(countsNote.textContent,/Chrome sign-in requested/);
 const a=fixture();
 let result=a.c.igcRequestFocusTabs([row('one'),row('two')],()=>true);
 assert.equal(result.requested.length,2);await tick();
 assert.equal(a.tabs.length,0);assert.equal(a.requests.length,1);
 assert.equal(a.requests[0].endpoint,'open-manual-profiles');
 assert.equal(a.requests[0].body.account,'ig_accounta');
 assert.match(a.label.textContent,/saved Automations Chrome session/);
 assert.throws(()=>a.window.igcNativeManualProfileRequest([{username:'fake',href:'https://example.com/fake/'}]),/Invalid/);
 const b=fixture();let unblock;b.hold(new Promise(r=>unblock=r));
 b.window.igcNativeManualProfileRequest(Array.from({length:101},(_,i)=>row('fixture'+i)));await tick();
 assert.equal(b.requests.length,1);assert.equal(b.requests[0].body.usernames.length,100);
 b.switch();b.switch();unblock();await tick();
 assert.equal(b.requests.length,1,'stale A-B-A request must not send future chunks');
 const pending=fixture();pending.reply(body=>({...body,status:'sign_in_requested',usernames:[],relationship_action:false,login_verified:false}));
 pending.window.igcNativeManualProfileRequest([row('one')]);await tick();
 assert.match(pending.label.textContent,/No target profiles were opened/);
 assert.equal(pending.requests.length,1);assert.equal(pending.tabs.length,0);
 const d=fixture();d.reply(body=>({...body,account:'ig_other',status:'opening',relationship_action:false}));
 d.window.igcNativeManualProfileRequest([row('one')]);await tick();
 assert.match(d.label.textContent,/response does not match/);assert.equal(d.tabs.length,0);
 const web=fixture(false);assert.equal(web.window.igcNativeManualProfileRequest,undefined);
 web.c.igcRequestFocusTabs([row('one')],()=>true);assert.equal(web.tabs.length,1);assert.equal(web.requests.length,0);
 const link=fixture();let prevented=false;
 link.handlers.click({button:0,target:{closest:()=>({href:row('one').href,target:'_blank',classList:{contains:()=>false}})},preventDefault:()=>prevented=true});
 await tick();assert(prevented);assert.equal(link.requests.length,1);
 console.log('PASS: native scoped batch, no default fallback, stale A-B-A, response validation, standalone and manual anchor');
})().catch(e=>{console.error(e);process.exitCode=1});
