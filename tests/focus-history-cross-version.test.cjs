"use strict";
// Exact previous release functions are pinned in fixtures, not a mock decoder.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const oldSource=fs.readFileSync(path.join(__dirname,"fixtures/v12097-history-codec.js"),"utf8");
for(const entry of ["index.html","desktop/ig_cleaner_pro_v120_27_synced_companion.html"]){
 const html=fs.readFileSync(path.join(__dirname,"..",entry),"utf8");
 const start=html.indexOf("function igcHistoryFieldNames("),end=html.indexOf("function profileHistoryOf(",start);
 const source=html.slice(start,end);
 assert(source.length>1000&&html.includes('onclick="igcPrepareHistoryForOlderVersion()"'));
 const records=Object.fromEntries(Array.from({length:700},(_,i)=>{
   const username="fixture."+i;
   return [username,{username,opened:1,reopened:0,reviewed:1,unconfirmed:0,snoozed:0,lastOpened:1700000000000+i,
    lastReviewed:1700000001000+i,lastDecision:"reviewed",lastSection:"main",
    events:[{ts:1700000000000+i,event:"open",details:{kind:"main",label:"Focus 30"}}]}];
 }));
 let account="A",gen=0,limit=Infinity,refuse=false;
 const disk=new Map([["B::history",'{"second.fixture":{"opened":1}}']]);
 const size=()=>[...disk].reduce((n,[k,v])=>n+k.length+v.length,0);
 const localStorage={
   getItem:k=>disk.get(account+"::"+k)??null,
   setItem(k,v){const key=account+"::"+k,old=disk.get(key);if(refuse)return;
    if(size()-(old===undefined?0:key.length+old.length)+key.length+v.length>limit){const e=Error("full");e.name="QuotaExceededError";throw e}
    disk.set(key,String(v))},
   removeItem:k=>disk.delete(account+"::"+k)
 };
 const notices=[];
 function ctx(script){
   const c={JSON,Date,Set,Map,Object,Array,Number,console:{warn(){},error(){}},localStorage,LS_PROFILE_HISTORY:"history",
    profileHistory:{},igcProfileHistoryLoadError:false,cleanUsername:s=>String(s).toLowerCase(),
    window:{IGC_INSTAGRAM_PROFILES:{owner:"fixture-owner",get active(){return account},get generation(){return gen}}},
    confirm:()=>true,msg:s=>notices.push(s)};
   vm.createContext(c);vm.runInContext(script,c);return c;
 }
 const current=ctx(source),previous=ctx(oldSource);
 disk.set("A::history",JSON.stringify(previous.igcPackProfileHistoryV3(records)));
 current.loadProfileHistory();
 const guarded=disk.get("A::history"),parsed=JSON.parse(guarded),other=disk.get("B::history");
 assert.equal(parsed.__igcHistoryCompact,3);assert.equal(parsed.__igcHistorySparse,4);assert(!Object.hasOwn(parsed,"rows"));
 assert.equal(JSON.stringify(current.profileHistory),JSON.stringify(records));
 // Accidental open of the actual v120.97 parser must reject before reading
 // envelope keys as fake profiles, and its history writers must fail closed.
 previous.loadProfileHistory();assert(previous.igcProfileHistoryLoadError);
 assert.equal(JSON.stringify(previous.profileHistory),"{}");
 assert.throws(()=>previous.saveProfileHistory(),/Cannot overwrite unreadable/);
 assert.throws(()=>previous.recordRowsHistory([{username:"not.saved"}],"open"),/Cannot modify unreadable/);
 assert.equal(disk.get("A::history"),guarded);
 // True quota failure and silent refusal both keep the guarded original.
 limit=size()+5;assert.equal(current.igcPrepareHistoryForOlderVersion(),false);
 assert.equal(disk.get("A::history"),guarded);assert(notices.some(s=>s.includes("Not enough storage")));
 limit=Infinity;refuse=true;assert.throws(()=>current.igcPrepareLegacyHistory(),/readback differs/);
 assert.equal(disk.get("A::history"),guarded);refuse=false;
 const rival=JSON.stringify(current.igcPackProfileHistoryV4({...records,"rival.fixture":{opened:1}}));
 disk.set("A::history",rival);assert.throws(()=>current.igcPrepareLegacyHistory(),/changed/);
 assert.equal(disk.get("A::history"),rival);disk.set("A::history",guarded);current.loadProfileHistory();
 assert.equal(current.igcPrepareHistoryForOlderVersion(),true);
 const pinned=disk.get("A::history");assert.equal(JSON.parse(pinned).__igcHistoryLegacyMode,true);
 current.loadProfileHistory();assert.equal(disk.get("A::history"),pinned,"new reader may not immediately undo a deliberate downgrade");
 previous.loadProfileHistory();assert.equal(previous.igcProfileHistoryLoadError,false);
 assert.equal(JSON.stringify(previous.profileHistory),JSON.stringify(records));
 previous.recordRowsHistory([{username:"old.reader.added"}],"open",{kind:"main"});
 const updated=disk.get("A::history");
 current.loadProfileHistory();assert.equal(current.profileHistory["old.reader.added"].opened,1);
 assert.equal(JSON.stringify(current.profileHistory["fixture.699"]),JSON.stringify(records["fixture.699"]));
 assert.equal(disk.get("B::history"),other);
 const aRaw=disk.get("A::history");account="B";gen++;current.loadProfileHistory();
 assert.equal(current.profileHistory["second.fixture"].opened,1);
 assert.equal(disk.get("A::history"),aRaw);
 account="A";gen++;current.loadProfileHistory();assert.equal(current.profileHistory["old.reader.added"].opened,1);
 // Naked future compact format and dual-envelope ambiguity must fail closed.
 for(const broken of [{__igcHistoryCompact:4,rows:[],dictionary:[]},{...parsed,rows:[]}]){
   const bytes=JSON.stringify(broken);disk.set("A::history",bytes);current.loadProfileHistory();
   assert(current.igcProfileHistoryLoadError);assert.throws(()=>current.saveProfileHistory(),/Cannot overwrite unreadable/);
   assert.equal(disk.get("A::history"),bytes);
 }
 console.log("PASS "+entry+": exact v120.97 guarded rejection, failed conversion preserves bytes, explicit downgrade and old-reader write/upgrade roundtrip, A-B-A");
}
