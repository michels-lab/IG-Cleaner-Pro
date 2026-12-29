"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../desktop/ig_cleaner_pro_v120_27_synced_companion.html"),"utf8");
const from=html.indexOf("function igcFocusStorageDiagnostic(");
const to=html.indexOf("function setActiveFocusBatch(",from);
assert(from>=0&&to>from,"Missing storage diagnostic implementation");
const localStorage={
 length:2,
 key:i=>["private_auth_token","ig_reviewed_history"][i],
 getItem:key=>key==="private_auth_token"?"very_secret_value":"reviewed-profile-123"
};
const ctx={
 localStorage,JSON,String,Math,Number,
 igcEncodeActiveFocusBatch:batch=>batch
};
vm.createContext(ctx);vm.runInContext(html.slice(from,to),ctx);
const text=ctx.igcFocusStorageDiagnostic({name:"QuotaExceededError"},{rows:[
 {username:"private_username",href:"https://instagram.com/private_username/"}
]});
assert.match(text,/QuotaExceededError/);
assert.match(text,/batch size/);
assert.match(text,/storage used/);
for(const secret of ["private_username","private_auth_token","very_secret_value","reviewed-profile-123"]){
 assert(!text.includes(secret),"Diagnostic must redact storage keys, values and profile identities");
}
ctx.window={igcFocusWriteAttempt:{key:"private_scope_owner_123",format:"v4",bytes:1234}};
const redacted=ctx.igcFocusStorageDiagnostic({name:"PrivateUsername"},{rows:[]});
assert.match(redacted,/StorageError/);assert.match(redacted,/key activeFocusBatch/);
assert(!redacted.includes("private_scope_owner_123"));assert(!redacted.includes("PrivateUsername"));
ctx.localStorage={get length(){throw Error("SecurityError")}};
assert.doesNotThrow(()=>ctx.igcFocusStorageDiagnostic({name:"SecurityError"},{rows:[]}));
console.log("PASS: redacted Focus storage diagnostics under quota and blocked storage");

for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const ui=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const from=ui.indexOf("function igcFailedFocusScopeMatches(");
 const to=ui.indexOf("function igcRetryFailedFocus(",from);
 assert(from>=0&&to>from,entry+": missing real scope-bound export");
 let payload="",downloads=0,revoked=0;
 const link={click(){downloads++},remove(){}};
 const identity={active:"private_account",owner:"private_owner",generation:3};
 const state={
  window:{IGC_INSTAGRAM_PROFILES:identity},currentMode:"following",
  igcFailedFocusBatch:{account:"private_account",owner:"private_owner",generation:3,mode:"following",rows:[{username:"private_user"}],diagnostic:redacted},
  Blob:class{constructor(parts){payload=parts.join("")}},
  URL:{createObjectURL(){return "blob:local-fixture"},revokeObjectURL(){revoked++}},
  document:{createElement(){return link},body:{appendChild(){}}},
  setTimeout:fn=>fn(),msg(){}
 };
 vm.createContext(state);vm.runInContext(ui.slice(from,to),state);
 assert.equal(state.igcDownloadFocusStorageDiagnostic(),true);
 assert.equal(downloads,1);assert.equal(revoked,1);
 assert.equal(link.download,"instacleaner-focus-storage-diagnostic.txt");
 for(const privateValue of ["private_account","private_owner","private_user","private_scope_owner_123","PrivateUsername"])
   assert(!payload.includes(privateValue),entry+": exported diagnostic leaks "+privateValue);
 identity.active="another";identity.generation++;
 identity.active="private_account";identity.generation++;
 assert.equal(state.igcDownloadFocusStorageDiagnostic(),false);
 assert.equal(downloads,1);
}
console.log("PASS: explicit redacted diagnostic download on both platforms and ABA rejection");

for(const entry of ["desktop/ig_cleaner_pro_v120_27_synced_companion.html","index.html"]){
 const ui=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const from=ui.indexOf("function igcFailedFocusScopeMatches("),start=ui.indexOf("function igcRetryFailedFocus(",from),end=ui.indexOf("\nfunction ",start+10);
 const identity={active:"fixture",owner:"owner",generation:5};
 let raw=JSON.stringify({rows:[{username:"newer"}]}),reload=0,opened=0,writes=0;
 const state={window:{IGC_INSTAGRAM_PROFILES:identity},currentMode:"following",activeFocusBatch:null,
   LS_ACTIVE_FOCUS_BATCH:"batch",igcFocusStorageScope:()=>JSON.stringify([identity.owner,identity.active,identity.generation]),
   igcFailedFocusBatch:{account:"fixture",owner:"owner",generation:5,mode:"following",rows:[{username:"old"}],diagnostic:"FocusRecoveryRequired · attempted unknown"},
   localStorage:{getItem:()=>raw,setItem:()=>writes++,removeItem:()=>writes++},
   igcDecodeActiveFocusBatch:x=>x,igcValidateFocusCohort:x=>{if(!x.rows?.length)throw Error("invalid");return x},
   location:{reload:()=>reload++},msg(){},openConfirmedFocusRows:()=>{opened++;return true}};
 vm.createContext(state);vm.runInContext(ui.slice(from,end),state);
 state.igcFocusStorageBaseline={scope:state.igcFocusStorageScope(),raw:null};
 assert.equal(state.igcRetryFailedFocus(),false);assert.equal(reload,1);assert.equal(opened,0);assert.equal(writes,0);
 raw=null;assert.equal(state.igcRetryFailedFocus(),false);assert.equal(reload,2);
 raw="corrupt";assert.equal(state.igcRetryFailedFocus(),false);assert.equal(reload,2);assert.equal(writes,0);
 identity.generation++;assert.equal(state.igcRetryFailedFocus(),false);assert.equal(reload,2);assert.equal(opened,0);
 identity.generation--;state.igcFocusStorageBaseline.scope="other";raw=null;assert.equal(state.igcRetryFailedFocus(),false);assert.equal(reload,2);
 state.igcFailedFocusBatch.diagnostic="QuotaExceededError";assert.equal(state.igcRetryFailedFocus(),true);assert.equal(opened,1);
}
const cause=ctx.igcFocusStorageDiagnostic({name:"FocusRecoveryRequired",focusReason:"cohort_changed"},{rows:[]});
assert.match(cause,/recovery cohort_changed/);
assert(!ctx.igcFocusStorageDiagnostic({name:"FocusRecoveryRequired",focusReason:"secret_value"},{rows:[]}).includes("secret_value"));
console.log("PASS: read-only reload on stale Focus, corrupt saved cohort and account ABA remain fenced; quota retry stays separate");
