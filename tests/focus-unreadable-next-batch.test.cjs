"use strict";
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
for(const entry of ['index.html','desktop/ig_cleaner_pro_v120_27_synced_companion.html']){
const html=fs.readFileSync(path.join(__dirname,'..',entry),'utf8');
const start=html.indexOf('function igcFocusStorageReady(){'),end=html.indexOf('\nfunction saveActiveFocusBatch()',start);
const scope={raw:'corrupt',scope:'A'};
const ctx={globalThis:{igcFocusUnreadableBatch:true,igcFocusStorageBaseline:scope},igcAssertFocusStorageCurrent:()=>{},msg(){},console,Error};
vm.createContext(ctx);vm.runInContext(html.slice(start,end),ctx);
assert.equal(ctx.igcFocusStorageReady(),true);
ctx.globalThis.igcFocusStorageBaseline=null;assert.equal(ctx.igcFocusStorageReady(),false);
const save=html.slice(end,html.indexOf('\nfunction loadActiveFocusBatch()',end));
assert(save.includes('arguments[1]!==observed'));assert(save.includes('!batch||!observed'));
const set=html.slice(html.indexOf('function setActiveFocusBatch('),html.indexOf('function clearActiveFocusBatch('));
assert(set.includes('replacementReceipt=observed'));assert(set.includes('saveActiveFocusBatch(activeFocusBatch,replacementReceipt)'));
}
console.log('PASS: unreadable snapshot permits selection, explicit verified replacement only; denied reads remain blocked.');
