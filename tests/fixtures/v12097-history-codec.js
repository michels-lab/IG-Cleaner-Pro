// Exact v120.97 released history functions, pinned to source blob 713e2eaeb7d417931e5b112a90b0b923eb116e3c; extracted verbatim.
function igcHistoryFieldNames(){
  return ['username','opened','reopened','reviewed','unconfirmed','snoozed','lastOpened','lastReviewed','lastDecision','lastSection','events'];
}
function igcPackHistoryEvents(events){
  if(!Array.isArray(events))return events;
  return events.map(ev=>{
    if(ev&&typeof ev==='object'&&!Array.isArray(ev)&&Object.keys(ev).length===3
      &&Object.prototype.hasOwnProperty.call(ev,'ts')
      &&Object.prototype.hasOwnProperty.call(ev,'event')
      &&Object.prototype.hasOwnProperty.call(ev,'details'))return [0,ev.ts,ev.event,ev.details];
    return [1,ev];
  });
}
function igcUnpackHistoryEvents(events){
  if(!Array.isArray(events))return events;
  return events.map(ev=>{
    if(!Array.isArray(ev)||!ev.length)throw Error('Invalid compact history event');
    if(ev[0]===0&&ev.length===4)return {ts:ev[1],event:ev[2],details:ev[3]};
    if(ev[0]===1&&ev.length===2)return ev[1];
    throw Error('Invalid compact history event tag');
  });
}
function igcPackProfileHistory(history){
  const fields=igcHistoryFieldNames();
  return {__igcHistoryCompact:2,rows:Object.entries(history||{}).map(([user,entry])=>{
    if(!entry||typeof entry!=='object'||Array.isArray(entry))return [user,-1,entry];
    let mask=0;
    const values=fields.map((field,i)=>{
      if(!Object.prototype.hasOwnProperty.call(entry,field))return null;
      mask|=(1<<i);
      return field==='events'?igcPackHistoryEvents(entry[field]):entry[field];
    });
    const extras={};
    for(const [key,value] of Object.entries(entry))if(!fields.includes(key))extras[key]=value;
    return [user,mask,...values,extras];
  })};
}
function igcUnpackProfileHistory(saved){
  // v3 shares v2's exact field-mask decoder. Re-expand only dictionary-backed
  // event details, then reuse its strict row validation and prototype-safe keys.
  if(saved&&saved.__igcHistoryCompact===3){
    if(!Array.isArray(saved.rows)||!Array.isArray(saved.dictionary))
      throw Error('Invalid v3 profile history');
    const eventField=2+igcHistoryFieldNames().indexOf('events');
    const rows=saved.rows.map(record=>{
      if(!Array.isArray(record))throw Error('Invalid v3 history row');
      if(record[1]===-1)return record;
      const events=record[eventField];
      if(!Array.isArray(events))return record;
      const expanded=events.map(ev=>{
        if(!Array.isArray(ev)||!ev.length)throw Error('Invalid v3 history event');
        if(ev[0]===1&&ev.length===2)return ev;
        if(ev[0]!==0||ev.length!==3||!Number.isSafeInteger(ev[2])||
           ev[2]<0||ev[2]>=saved.dictionary.length)
          throw Error('Invalid v3 event dictionary reference');
        const pair=saved.dictionary[ev[2]];
        if(!Array.isArray(pair)||pair.length!==2)
          throw Error('Invalid v3 event dictionary record');
        return [0,ev[1],pair[0],pair[1]];
      });
      const clone=record.slice();
      clone[eventField]=expanded;
      return clone;
    });
    return igcUnpackProfileHistory({__igcHistoryCompact:2,rows});
  }
  if(!saved||saved.__igcHistoryCompact!==2)return saved||{};
  if(!Array.isArray(saved.rows))throw Error('Invalid compact profile history');
  const fields=igcHistoryFieldNames(),result={};
  for(const record of saved.rows){
    if(!Array.isArray(record)||typeof record[0]!=='string')throw Error('Invalid compact profile history row');
    const [username,mask]=record;
    if(mask===-1&&record.length===3){Object.defineProperty(result,username,{value:record[2],enumerable:true,writable:true,configurable:true});continue;}
    if(!Number.isInteger(mask)||mask<0||mask>=1<<fields.length||record.length!==fields.length+3)throw Error('Invalid compact profile history fields');
    const entry={};
    fields.forEach((field,index)=>{
      if(mask&(1<<index))entry[field]=field==='events'?igcUnpackHistoryEvents(record[index+2]):record[index+2];
    });
    const extras=record[fields.length+2];
    if(!extras||typeof extras!=='object'||Array.isArray(extras))throw Error('Invalid compact profile history extras');
    for(const [key,value] of Object.entries(extras))Object.defineProperty(entry,key,{value,enumerable:true,writable:true,configurable:true});
    Object.defineProperty(result,username,{value:entry,enumerable:true,writable:true,configurable:true});
  }
  return result;
}
function igcPackProfileHistoryV3(history){
  // Shared dictionary for repeated (event, details) pairs across all users.
  // Nothing is discarded: unknown event shapes remain literal v2 records.
  const packed=igcPackProfileHistory(history);
  const eventField=2+igcHistoryFieldNames().indexOf('events');
  const dictionary=[],seen=new Map();
  const rows=packed.rows.map(record=>{
    if(!Array.isArray(record)||record[1]===-1)return record;
    const events=record[eventField];
    if(!Array.isArray(events))return record;
    const next=record.slice();
    next[eventField]=events.map(ev=>{
      if(!Array.isArray(ev)||ev[0]!==0||ev.length!==4)return ev;
      const pair=[ev[2],ev[3]],key=JSON.stringify(pair);
      let id=seen.get(key);
      if(id===undefined){id=dictionary.length;dictionary.push(pair);seen.set(key,id)}
      return [0,ev[1],id];
    });
    return next;
  });
  return {__igcHistoryCompact:3,dictionary,rows};
}
function igcCompactHistoryText(history){
  // Keep the smallest exact representation. Plain and v2 remain readable;
  // v3 never increases storage or changes exported in-memory history.
  const plain=JSON.stringify(history||{});
  const compact2=JSON.stringify(igcPackProfileHistory(history||{}));
  const compact3=JSON.stringify(igcPackProfileHistoryV3(history||{}));
  return [plain,compact2,compact3].reduce((best,text)=>text.length<best.length?text:best);
}
function igcHistoryStorageScope(){
  const p=typeof window==='undefined'?null:window.IGC_INSTAGRAM_PROFILES;
  return JSON.stringify([p?.owner??null,p?.active??null,p?.generation??null]);
}
function igcObserveProfileHistory(raw,scope=igcHistoryStorageScope()){
  globalThis.igcProfileHistoryBaseline={raw,scope};
}
function saveProfileHistory(){
  if(igcProfileHistoryLoadError)throw Error('Cannot overwrite unreadable saved profile history; restore a backup first');
  const scope=igcHistoryStorageScope(),value=igcCompactHistoryText(profileHistory);
  const observed=globalThis.igcProfileHistoryBaseline;
  if(igcHistoryStorageScope()!==scope)throw Error('History workspace changed');
  if(observed&&(observed.scope!==scope||localStorage.getItem(LS_PROFILE_HISTORY)!==observed.raw))
    throw Error('Saved profile history changed in another window or account; reload before continuing');
  if(igcHistoryStorageScope()!==scope)throw Error('History workspace changed');
  localStorage.setItem(LS_PROFILE_HISTORY,value);
  if(igcHistoryStorageScope()!==scope||localStorage.getItem(LS_PROFILE_HISTORY)!==value||igcHistoryStorageScope()!==scope)
    throw Error('Profile history storage readback differs');
  igcObserveProfileHistory(value,scope);
  try{if(typeof window!=='undefined')window.igcScheduleWindowsRecovery?.()}catch{}
}
function loadProfileHistory(){
  try{
    const scope=igcHistoryStorageScope(),saved=localStorage.getItem(LS_PROFILE_HISTORY);
    const raw=saved??'{}';
    const persisted=JSON.parse(raw);
    const decoded=igcUnpackProfileHistory(persisted);
    if(igcHistoryStorageScope()!==scope)throw Error('History workspace changed while loading');
    profileHistory=decoded;
    igcProfileHistoryLoadError=false;
    igcObserveProfileHistory(saved,scope);
    // Compaction follows the same stale-writer and exact readback contract.
    // Failure leaves the decoded history usable but never adopts rival bytes.
    const compact=igcCompactHistoryText(profileHistory);
    if(compact.length<raw.length){
      try{saveProfileHistory()}
      catch(e){console.warn('Focus history compaction deferred: browser storage write failed',e?.name||e)}
    }
  }catch(e){
    igcProfileHistoryLoadError=true;
    console.error('Focus: history storage could not be loaded; writes blocked to prevent losing confirmed history',e);
    profileHistory={};
  }
}
function saveGuidedSession100(){if(guidedSession100)localStorage.setItem(LS_GUIDED_SESSION_100,JSON.stringify(guidedSession100));else localStorage.removeItem(LS_GUIDED_SESSION_100)}
function loadGuidedSession100(){try{guidedSession100=JSON.parse(localStorage.getItem(LS_GUIDED_SESSION_100)||'null')}catch{guidedSession100=null}}
function ensureProfileHistory(username){
  username=cleanUsername(username);
  if(!username)return null;
  if(!profileHistory[username])profileHistory[username]={username,opened:0,reopened:0,reviewed:0,unconfirmed:0,snoozed:0,lastOpened:0,lastReviewed:0,lastDecision:'',lastSection:'',events:[]};
  return profileHistory[username];
}
function recordProfileHistory(username,event,details={}){
  const h=ensureProfileHistory(username); if(!h)return;
  const now=Date.now();
  h.lastSection=details.kind||details.section||h.lastSection||'';
  if(event==='open'){h.opened=(h.opened||0)+1;h.lastOpened=now;}
  if(event==='reopen'){h.reopened=(h.reopened||0)+1;h.lastOpened=now;}
  if(event==='review'){h.reviewed=(h.reviewed||0)+1;h.lastReviewed=now;h.lastDecision=details.decision||h.lastDecision||'';}
  if(event==='unconfirmed'){h.unconfirmed=(h.unconfirmed||0)+1;}
  if(event==='snooze'){h.snoozed=(h.snoozed||0)+1;}
  h.events=(h.events||[]).concat([{ts:now,event,details:{...details,label:details.label||''}}]).slice(-25);
}
function recordRowsHistory(rows,event,details={}){
  // A failed write must not leave phantom open/reopen events in RAM, which
  // could later be persisted by an unrelated action or vanish after reload.
  if(igcProfileHistoryLoadError)throw Error('Cannot modify unreadable saved profile history');
  const ledger=profileHistory,before=new Map();
  try{
    for(const row of rows||[]){
      const username=cleanUsername(row?.username||'');
      if(!username)continue;
      if(!before.has(username)){
        const original=ledger[username];
        before.set(username,original?{ref:original,fields:{...original}}:null);
      }
      recordProfileHistory(username,event,details);
    }
    saveProfileHistory();
  }catch(error){
    // Restore in-place so any existing consumers of a history record see the
    // previous counters, dates, metadata and original events array.
    for(const [username,saved] of before){
      if(!saved){delete ledger[username];continue}
      const original=saved.ref;
      for(const key of Object.keys(original)){
        if(!Object.prototype.hasOwnProperty.call(saved.fields,key))delete original[key];
      }
      Object.assign(original,saved.fields);
      ledger[username]=original;
    }
    throw error;
  }
}

