"use strict";
// #371, #545: actual production codecs and transactions, synthetic records.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
for(const count of [10000,25000,50000]){
for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const take=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return html.slice(i,j)};
 const source=take("function safeBatchRow(","// The saved raw cohort is the last version")+
   take("function igcLocalLedgerScope(){","// Stage protection")+
   take("function igcStageHistoryEvents(","function igcCommitSnoozeRows(")+
   take("function igcHistoryFieldNames(","function profileHistoryOf(")+
   take("function igcCommitFocusDecision(","function confirmSafeFocusReviewed(){");
 const past=Object.fromEntries(Array.from({length:count},(_,i)=>{
   const username="fixture."+i;
   return [username,{username,opened:1,reopened:0,reviewed:1,unconfirmed:0,snoozed:0,
     lastOpened:1700000000000+i,lastReviewed:1700000001000+i,lastDecision:"reviewed",lastSection:"main",
     events:[{ts:1700000000000+i,event:"open",details:{kind:"main",label:"Focus 30"}},
       {ts:1700000001000+i,event:"review",details:{kind:"main",label:"Focus 30",decision:"reviewed"}}]}];
 }));
 const reviewed={"already.reviewed":{reviewedAt:17,decision:"keep"}};
 let ceiling=Infinity,scope="A",generation=0;
 const storage=new Map(),warnings=[];
 const key=k=>scope+"::"+k;
 const size=()=>[...storage].reduce((n,[k,v])=>n+k.length+v.length,0);
 const c={console:{warn(){},error(){}},JSON,Date,Set,Map,Math,Array,Number,Object,
   LS_PROFILE_HISTORY:"history",LS_ACTIVE_FOCUS_BATCH:"cohort",LS_DONE:"done",LS_REVIEW_META:"review",
   LS_PROT:"protected",LS_PENDING_OPENED:"pending-open",LS_PENDING_REVIEW_META:"pending-meta",
   profileHistory:{},igcProfileHistoryLoadError:false,reviewedMeta:{...reviewed},doneSet:new Set(["already.reviewed"]),
   protectedSet:new Set(["protected.fixture"]),pendingOpenedSet:new Set(),pendingReviewedMeta:{},
   activeFocusBatch:null,activeExtraReviewBatch:null,cleanUsername:x=>String(x).toLowerCase(),
   igcObserveFocusStorage(){},msg:m=>warnings.push(m),
   makeReviewMeta:(row,decision,reason)=>({reviewedAt:1800000000000,reviewReason:decision,reviewSource:reason}),
   window:{IGC_INSTAGRAM_PROFILES:{owner:"fixture-owner",get active(){return scope},get generation(){return generation}}},
   localStorage:{getItem:k=>storage.get(key(k))??null,
     setItem(k,v){v=String(v);const physical=key(k),previous=storage.get(physical);const target=size()-(previous===undefined?0:physical.length+previous.length)+physical.length+v.length;
       if(target>ceiling){const e=Error("full");e.name="QuotaExceededError";throw e}
       storage.set(physical,v)},
     removeItem:k=>storage.delete(key(k))}
 };
 vm.createContext(c);vm.runInContext(source,c);
 const old=JSON.stringify(c.igcPackProfileHistoryV3(past)),exact=JSON.stringify(past);
 storage.set("B::history",'{"other.fixture":{"opened":1}}');
 const other=storage.get("B::history");
 const rows=Array.from({length:30},(_,i)=>({username:"target."+i}));
 function seed(batch){
   storage.set(key("history"),old);storage.set(key("cohort"),JSON.stringify(batch));
   storage.set(key("review"),JSON.stringify(reviewed));storage.set(key("done"),'["already.reviewed"]');
   storage.set(key("protected"),'["protected.fixture"]');c.activeFocusBatch=batch;c.activeExtraReviewBatch=batch;
   c.reviewedMeta={...reviewed};c.doneSet=new Set(["already.reviewed"]);c.protectedSet=new Set(["protected.fixture"]);
   ceiling=size()+128;
 }
 const batch={kind:"main",label:"Focus 30",rows};
 const compact=c.igcCompactHistoryText;
 // Simulate the v120.97 encoding choice at the same near-full capacity.
 seed(batch);c.igcCompactHistoryText=history=>JSON.stringify(c.igcPackProfileHistoryV3(history));
 c.loadProfileHistory();assert.equal(JSON.stringify(c.profileHistory),exact);
 assert.equal(c.igcCommitFocusUnconfirmed(batch,true,"cancelled"),false,"old v3 quota blocks cancellation");
 assert(warnings.some(x=>x.includes("QuotaExceededError")&&x.includes("profile history")),"redacted quota diagnostic identifies logical ledger");
 assert.equal(storage.get(key("history")),old);assert(c.activeFocusBatch);
 assert.equal(c.igcCommitFocusDecision(batch,"reviewed",true),false,"old v3 quota blocks confirmation");
 assert.equal(storage.get(key("history")),old);assert(c.activeFocusBatch);assert.deepEqual([...c.doneSet],["already.reviewed"]);
 // Same original bytes and quota, new production lossless compaction.
 c.igcCompactHistoryText=compact;c.loadProfileHistory();
 const smaller=storage.get(key("history"));
 assert.equal(JSON.parse(smaller).__igcHistorySparse,4);
 assert(smaller.length<old.length*.90,"meaningful headroom on sparse large history");
 assert.equal(JSON.stringify(c.profileHistory),exact);
 assert.equal(c.igcCommitFocusDecision(batch,"reviewed",true),true,"new compaction permits normal completion");
 assert.equal(c.activeFocusBatch,null);assert(!storage.has(key("cohort")));assert.equal(c.doneSet.size,31);
 assert.equal(c.profileHistory["target.0"].reviewed,1);
 assert.equal(JSON.stringify(c.profileHistory["fixture."+(count-1)]),JSON.stringify(past["fixture."+(count-1)]));
 const confirmed=storage.get(key("history"));c.profileHistory={};c.loadProfileHistory();
 assert.equal(storage.get(key("history")),confirmed);assert.equal(c.profileHistory["target.0"].reviewed,1);
 // A newly active batch can now be cancelled without overwriting prior confirmed decisions.
 const next={kind:"main",label:"Focus 30",rows:[{username:"target.0"},...Array.from({length:29},(_,i)=>({username:"next."+i}))]};
 c.activeFocusBatch=next;c.activeExtraReviewBatch=next;storage.set(key("cohort"),JSON.stringify(next));
 assert.equal(c.igcCommitFocusUnconfirmed(next,true,"cancelled"),true);
 assert.equal(c.activeFocusBatch,null);assert(!storage.has(key("cohort")));assert(c.doneSet.has("target.0"));
 assert.equal(c.profileHistory["target.0"].reviewed,1);assert.equal(c.profileHistory["target.0"].unconfirmed,1);
 assert.equal(storage.get("B::history"),other);
 const saved=storage.get("A::history");scope="B";generation++;c.loadProfileHistory();assert(c.profileHistory["other.fixture"]);
 scope="A";generation++;c.loadProfileHistory();assert.equal(storage.get("A::history"),saved);
 assert(c.profileHistory["target.0"].reviewed===1);
 // Measure actual encoded length without asserting a universal browser quota.
 console.log("PASS "+entry+": "+count+" synthetic profiles; v3 quota blocks, v4 completion/cancel/reload and A-B-A recover; history chars "+old.length+" -> "+smaller.length+"; simulated shared quota, not physical acceptance");
}

}
