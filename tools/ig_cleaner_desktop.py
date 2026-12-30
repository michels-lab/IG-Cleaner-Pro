#!/usr/bin/env python3
"""Insta Cleaner Pro: one-click Windows application with its own robot backend.

The application launches a dedicated, persistent Chrome app-mode window and
runs the token-protected loopback controller in this same process. The user
never needs to start a .cmd or a second backend program. Instagram itself
opens in the separate visible, owner-controlled browser only on request.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import time
import secrets
import http.client
from tempfile import TemporaryDirectory, NamedTemporaryFile

from profile_counts_bridge import Collector, build_server
from windows_updater import WindowsUpdater, numeric_version, _source_fingerprint
from automation_activity_ui import AUTOMATION_ACTIVITY_PANEL
from windows_workspace_picker import (chrome_workspace_path, instance_mutex_name,
                                      instagram_robot_session_path, ui_document_path,
                                      select_workspace, workspace_is_open, validate_workspace_paths)



# Windows-only Vault; the shared HTML and Android assets stay unchanged.
WINDOWS_RECOVERY_PANEL = r"""

<script>
(function(){
 const match=/(?:^|[&#])igc-robot=(\d{2,5})\.([A-Za-z0-9_-]{20,})(?:&|$)/.exec(location.hash);
 if(!match||window.AndroidBridge||location.hash.includes('igc-developer=1'))return;
 const keys=["ig_v13_protected","ig_v13_done","ig_v39_action_log","ig_v47_pending_requests","ig_v47_pending_opened","igc_pending_double_check_seen_v1","ig_cleaner_v96_double_check_seen","ig_cleaner_v96_recheck_seen","ig_cleaner_v95_recheck_seen","ig_v15_review_meta","ig_v43_snooze_map","ig_v50_pending_review_meta","ig_v50_pending_snooze_map","ig_v69_profile_history"];
 const focusKey='igc_recovery_focus_evidence_v1',auditKey='igc_recovery_audit_events_v1',snapshotKey='igc_recovery_relation_snapshots_v1',countsKey='igc_recovery_profile_counts_v1',activeFocusKey='ig_v68_active_focus_batch';
 const vault=document.querySelector('#page-backup .igc-page-flow');
 if(!vault)return;
 const panel=document.createElement('section');panel.id='igcWindowsRecoveryPanel';panel.className='panel';
 panel.innerHTML='<div class="title">Windows local recovery</div><p class="note">Three verified generations per window/account, outside Chrome storage. Reviews, protections, audit history, relationship snapshots, Profile Counts and archived Focus evidence. Up to 32 MiB of normalized data per generation. No login secrets, raw imports or automatic robot restart.</p><div class="btnrow"><button type="button" class="btn primary" data-save>Save recovery now</button><button type="button" class="btn" data-preview>Preview recovery</button><button type="button" class="btn" data-export disabled>Export verified JSON</button><label class="btn">Inspect recovery JSON <input type="file" accept=".json,application/json" data-import></label><select aria-label="Recovery restore scope" data-restore-mode disabled><option value="full">All missing ledgers</option></select><button type="button" class="btn purple" data-restore disabled>Restore missing ledgers</button><button type="button" class="btn" data-close-preview disabled>Close preview</button><button type="button" class="btn" data-abandon disabled>Abandon interrupted restore</button></div><p role="status" aria-live="polite" data-status>Checking local recovery…</p><div class="btnrow"><button type="button" class="btn" data-history>List saved generations</button><select aria-label="Verified historical generation" data-generation disabled><option value="">Select verified generation</option></select><button type="button" class="btn" data-export-history disabled>Export selected generation</button></div><p class="note" role="status" aria-live="polite" data-history-status>Historical generations are export-only; the latest restore selection is unchanged.</p><div class="btnrow"><button type="button" class="btn" data-export-live>Export current evidence</button></div><p class="note" role="status" aria-live="polite" data-live-status>Keep a separate verified copy of current browser evidence before reconciling a conflict. This does not replace any saved generation or activate a batch.</p><div class="btnrow"><button type="button" class="btn" data-compare>Compare current with saved</button></div><p class="note" role="status" aria-live="polite" data-compare-status>Preview a saved recovery or select a verified historical generation. Comparison is read-only.</p><pre class="note" style="white-space:pre-wrap;overflow-wrap:anywhere" data-compare-report></pre>';
 vault.append(panel);
 const status=panel.querySelector('[data-status]'),save=panel.querySelector('[data-save]'),preview=panel.querySelector('[data-preview]'),exp=panel.querySelector('[data-export]'),restore=panel.querySelector('[data-restore]'),input=panel.querySelector('[data-import]'),abandon=panel.querySelector('[data-abandon]');
 const history=panel.querySelector('[data-history]'),generationSelect=panel.querySelector('[data-generation]'),exportHistory=panel.querySelector('[data-export-history]'),historyStatus=panel.querySelector('[data-history-status]');
 const exportLive=panel.querySelector('[data-export-live]'),liveStatus=panel.querySelector('[data-live-status]');
 const compare=panel.querySelector('[data-compare]'),compareStatus=panel.querySelector('[data-compare-status]'),compareReport=panel.querySelector('[data-compare-report]');
 let historyScope=null,historyEntries=new Map(),liveScope=null,comparisonScope=null;
 const restoreMode=panel.querySelector('[data-restore-mode]'),closePreview=panel.querySelector('[data-close-preview]');
 const modeKeys={'audit-only':[auditKey],'snapshots-only':[snapshotKey],'counts-only':[countsKey],
  'protected-only':['ig_v13_protected'],
  'review-decisions-only':['ig_v13_protected','ig_v13_done','ig_v15_review_meta'],
  'pending-review-only':['ig_v47_pending_opened','ig_v50_pending_review_meta'],
  'profile-history-only':['ig_v69_profile_history']};
 const modeLabels={full:'All missing ledgers','audit-only':'Audit history only','snapshots-only':'Relationship snapshots only','counts-only':'Profile Counts only',
  'protected-only':'Protected profiles only','review-decisions-only':'Review decisions and protection','pending-review-only':'Pending review evidence only','profile-history-only':'Profile history only'};
 let busy=false,selected=null,selectedScope=null,imported=null,lastSaved=null,pending=null,pendingMode=null,selectedRevision=null,lastFullCapture=0,lastFailedAt=0,automaticScope=null;
 restoreMode.value='full';
 function scope(){
  const p=window.IGC_INSTAGRAM_PROFILES;
  if(!p)return null;
  // The registry owner is cached at page load; fence a changed login too.
  if(typeof igcOwnerFingerprint==='function'&&igcOwnerFingerprint()!==p.owner)return null;
  if(p.active==='legacy'&&p.owner==='signed_out')return {owner:p.owner,account:p.active,generation:p.generation};
  if(p.active!=='legacy'&&p.verified&&p.accounts.some(a=>a.account_key===p.active)&&/^u_/.test(p.owner))return {owner:p.owner,account:p.active,generation:p.generation};
  return null;
 }
 function same(s){const n=scope();return !!n&&n.owner===s.owner&&n.account===s.account&&n.generation===s.generation;}
 function collect(){const values={};for(const key of keys){const raw=localStorage.getItem(key);if(raw!==null)values[key]=raw;}return values;}
 function canonical(value){
  if(Array.isArray(value))return '['+value.map(canonical).join(',')+']';
  if(value&&typeof value==='object')return '{'+Object.keys(value).sort().map(k=>JSON.stringify(k)+':'+canonical(value[k])).join(',')+'}';
  return JSON.stringify(value);
 }
 function matchingRows(expected,actual,identity,complete,label){
  if(!Array.isArray(expected)||!Array.isArray(actual))throw Error(label+' durable ledger unavailable.');
  const index=rows=>{
   const map=new Map();
   for(const row of rows){
    const id=identity(row);
    if(typeof id!=='string'||!id||map.has(id))throw Error(label+' duplicate or invalid identity.');
    map.set(id,row);
   }
   return map;
  };
  const wanted=index(expected),found=index(actual),matched=[];
  for(const [id,row] of wanted){
   if(!found.has(id)){if(complete)throw Error(label+' durable readback missing.');continue;}
   if(canonical(row)!==canonical(found.get(id)))throw Error(label+' conflicting durable evidence; original preserved.');
   matched.push(found.get(id));
  }
  return matched;
 }
 const countIdentity=row=>JSON.stringify([row.username,row.checked_at,row.followers,row.following]);
 async function durableEvidence(audit,snapshots,counts,complete,guard){
  const proof={};
  if(audit!==null){
   if(typeof window.igcWindowsReadDurableAudit!=='function')throw Error('Durable audit reader unavailable.');
   const actual=await window.igcWindowsReadDurableAudit();guard();
   proof[auditKey]=matchingRows(audit,actual,row=>row.id,complete,'Audit');
  }
  if(snapshots!==null){
   if(typeof window.igcWindowsReadDurableSnapshots!=='function')throw Error('Durable snapshot reader unavailable.');
   const actual=await window.igcWindowsReadDurableSnapshots();guard();
   proof[snapshotKey]=matchingRows(snapshots,actual,row=>row.id,complete,'Snapshot');
  }
  if(counts!==null){
   if(typeof window.igcWindowsReadDurableCounts!=='function')throw Error('Durable Profile Counts reader unavailable.');
   const actual=await window.igcWindowsReadDurableCounts();guard();
   proof[countsKey]={latest:matchingRows(counts.latest,actual.latest,row=>row.username,complete,'Latest Profile Counts'),
    history:matchingRows(counts.history,actual.history,countIdentity,complete,'Historical Profile Counts')};
  }
  return proof;
 }
 function empty(raw){if(raw===null)return true;const v=JSON.parse(raw);return Array.isArray(v)?v.length===0:!!v&&typeof v==='object'&&Object.keys(v).length===0;}
 // All restore modes accept only a genuinely empty ledger of
 // the expected type. An empty compact history is not populated evidence.
 // Malformed/wrong-type local data is a conflict, not permission to replace.
 function historyEnvelopeRows(value){
  if(!value||typeof value!=='object'||Array.isArray(value))return null;
  const keys=Object.keys(value),version=value.__igcHistoryCompact;
  const dict=()=>Array.isArray(value.dictionary)&&value.dictionary.every(pair=>Array.isArray(pair)&&pair.length===2);
  if(Object.hasOwn(value,'__igcHistorySparse')){
   return version===3&&value.__igcHistorySparse===4&&!Object.hasOwn(value,'rows')&&
    Array.isArray(value.sparseRows)&&dict()&&keys.every(k=>['__igcHistoryCompact','__igcHistorySparse','sparseRows','dictionary'].includes(k))?value.sparseRows:null;
  }
  if(version===2)return Array.isArray(value.rows)&&keys.every(k=>['__igcHistoryCompact','rows'].includes(k))?value.rows:null;
  if(version===3)return Array.isArray(value.rows)&&dict()&&
   (!Object.hasOwn(value,'__igcHistoryLegacyMode')||value.__igcHistoryLegacyMode===true)&&
   keys.every(k=>['__igcHistoryCompact','rows','dictionary','__igcHistoryLegacyMode'].includes(k))?value.rows:null;
  return null;
 }
 function emptyOrdinary(key,raw){
  const value=JSON.parse(raw);
  if(['ig_v13_protected','ig_v13_done','ig_v39_action_log','ig_v47_pending_requests','ig_v47_pending_opened','igc_pending_double_check_seen_v1','ig_cleaner_v96_double_check_seen','ig_cleaner_v96_recheck_seen','ig_cleaner_v95_recheck_seen'].includes(key))return Array.isArray(value)&&value.length===0;
  if(!value||typeof value!=='object'||Array.isArray(value))return false;
  if(key==='ig_v69_profile_history'&&Object.hasOwn(value,'__igcHistoryCompact')){
   const rows=historyEnvelopeRows(value);
   return rows!==null&&rows.length===0;
  }
  return Object.keys(value).length===0;
 }
 function auditRows(){
  if(window.igcAuditHistoryReady?.()!==true||typeof window.igcAuditGetEvents!=='function')throw Error('Audit history is not ready; previous recovery retained.');
  const rows=window.igcAuditGetEvents();
  if(!Array.isArray(rows))throw Error('Invalid audit history.');
  return rows;
 }
 function evidence(values,prior){
  const result={...values};
  if(typeof window.igcAuditGetEvents==='function')result[auditKey]=JSON.stringify(auditRows());
  const raw=localStorage.getItem(activeFocusKey);
  if(raw!==null){
   if(typeof igcDecodeActiveFocusBatch!=='function'||typeof igcValidateFocusCohort!=='function')throw Error('Focus evidence decoder unavailable.');
   igcValidateFocusCohort(igcDecodeActiveFocusBatch(JSON.parse(raw)));
   result[focusKey]=raw;
  }else if(prior?.values?.[focusKey])result[focusKey]=prior.values[focusKey];
  return result;
 }
 async function request(action,s,extra={}){
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),90000);
  try{
   const r=await fetch('http://127.0.0.1:'+match[1]+'/api/recovery/'+action,{method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json','X-IGC-Bridge-Token':match[2]},body:JSON.stringify({owner:s.owner,account:s.account,...extra})});
   const body=await r.json();if(!r.ok)throw Error(body.error||'Recovery request failed');return body;
  }finally{clearTimeout(timer);}
 }
 function clearComparison(){comparisonScope=null;compareReport.textContent='';compareStatus.textContent='Preview a saved recovery or select a verified historical generation. Comparison is read-only.';}
 function modeAvailable(doc,mode){
  if(mode==='full')return !!doc;
  if(!doc||!Object.hasOwn(modeKeys,mode)||!modeKeys[mode].every(key=>Object.hasOwn(doc.values,key)))return false;
  const chosen=modeKeys[mode].filter(key=>mode!=='review-decisions-only'||key!=='ig_v13_protected');
  return chosen.some(key=>{
   const data=JSON.parse(doc.values[key]);
   if(key===countsKey)return Array.isArray(data.latest)&&Array.isArray(data.history)&&!!(data.latest.length||data.history.length);
   if(key==='ig_v69_profile_history'&&Object.hasOwn(data,'__igcHistoryCompact')){const rows=historyEnvelopeRows(data);return rows!==null&&rows.length>0;}
   return !empty(doc.values[key]);
  });
 }
 function refreshModes(){
  const modes=pendingMode?[pendingMode]:['full',...(!imported?Object.keys(modeKeys).filter(mode=>modeAvailable(selected,mode)):[])];
  restoreMode.innerHTML=modes.map(mode=>'<option value="'+mode+'">'+modeLabels[mode]+'</option>').join('');
  restoreMode.value=pendingMode||'full';
  restore.textContent=restoreMode.value==='full'?'Restore missing ledgers':'Restore '+modeLabels[restoreMode.value];
 }
 restoreMode.onchange=()=>{restore.textContent=restoreMode.value==='full'?'Restore missing ledgers':'Restore '+modeLabels[restoreMode.value];};
 function reset(){clearComparison();selected=null;selectedScope=null;imported=null;pending=null;pendingMode=null;selectedRevision=null;refreshModes();restoreMode.disabled=true;closePreview.disabled=true;exp.disabled=true;restore.disabled=true;abandon.disabled=true;}
 function validRevision(value){return typeof value==='string'&&/^[0-9a-f]{64}$/.test(value);}
 function display(doc,s,detail,restorePending=null,restorePendingMode=null,revision=null){
  if(!validRevision(revision))throw Error('Invalid recovery revision; preview again.');
  selectedRevision=revision;
  if(restorePending&&(!Object.hasOwn(modeLabels,restorePendingMode)||(doc&&!modeAvailable(doc,restorePendingMode))))throw Error('Invalid pending restore scope.');
  pending=restorePending;pendingMode=restorePending?restorePendingMode:null;abandon.disabled=!pending;
  selected=doc;selectedScope=s;
  refreshModes();exp.disabled=!doc;restore.disabled=!doc;
  status.textContent=doc?'Verified recovery: '+doc.created+' UTC · '+Object.keys(doc.values).length+' ledgers. '+detail+(pendingMode?' Pending scope: '+modeLabels[pendingMode]+'.':'')+' Focus evidence is export-only; no batch is activated.':detail+(pendingMode?' Pending scope: '+modeLabels[pendingMode]+'.':'');
 }
 function clearHistory(){
  clearComparison();historyScope=null;historyEntries=new Map();
  generationSelect.innerHTML='<option value="">Select verified generation</option>';
  generationSelect.value='';
  historyStatus.textContent='Historical generations are export-only; list again for this account.';
 }
 function historyControls(){
  const valid=!!historyScope&&same(historyScope);
  history.disabled=busy;
  generationSelect.disabled=busy||!valid||!historyEntries.size;
  exportHistory.disabled=busy||!valid||!historyEntries.has(generationSelect.value);
 }
 function clearLive(){liveScope=null;liveStatus.textContent='Export current evidence for this account; no saved generation is replaced.';}
 function lock(value){busy=value;exportLive.disabled=value;compare.disabled=value;if(!value&&comparisonScope&&!same(comparisonScope))clearComparison();if(!value&&liveScope&&!same(liveScope))clearLive();if(!value&&selectedScope&&!same(selectedScope)){reset();status.textContent='Workspace changed; preview this account again.';}if(!value&&historyScope&&!same(historyScope))clearHistory();save.disabled=value;preview.disabled=value;input.disabled=value;restore.disabled=value||!selected;exp.disabled=value||!selected;abandon.disabled=value||!pending;restoreMode.disabled=value||!selected||!!pending||!!imported;closePreview.disabled=value||!selected||!!pending;historyControls();if(!value)resumeCaptureHint();}
 generationSelect.onchange=()=>{clearComparison();historyControls();};
 history.onclick=async()=>{
  if(busy)return;
  clearHistory();
  const s=scope();
  if(!s){historyStatus.textContent='Select a verified account first.';historyControls();return;}
  lock(true);
  try{
   const result=await request('generations',s);
   if(!same(s))return;
   if(!Array.isArray(result.entries)||result.entries.length>32)throw Error('Invalid recovery inventory.');
   const seen=new Map(),unreadable=[];
   for(const entry of result.entries){
    if(!entry||typeof entry.created!=='string'||!/^\d{20}$/.test(entry.created))throw Error('Invalid generation date.');
    if(entry.status==='unreadable'){unreadable.push(entry.created);continue;}
    if(entry.status!=='verified'||typeof entry.digest!=='string'||!/^[0-9a-f]{64}$/.test(entry.digest)||seen.has(entry.digest)||!Number.isSafeInteger(entry.ledgers)||entry.ledgers<1||entry.ledgers>64)throw Error('Invalid verified generation.');
    seen.set(entry.digest,entry);
   }
   historyEntries=seen;historyScope=s;
   // Only validated digits, lowercase hex and integer counts enter markup.
   generationSelect.innerHTML='<option value="">Select verified generation</option>'+[...seen.values()].map(row=>'<option value="'+row.digest+'">'+row.created+' UTC · '+row.ledgers+' ledgers</option>').join('');
   generationSelect.value='';
   historyStatus.textContent=seen.size+' verified generation(s). '+unreadable.length+' unreadable generation(s) retained.'+(unreadable.length?' Dates: '+unreadable.join(', ')+'.':'')+' Select one to export without restoring.';
  }catch(e){if(same(s))historyStatus.textContent='Inventory unavailable: '+String(e.message||e);}
  finally{lock(false);}
 };
 exportHistory.onclick=async()=>{
  const s=historyScope,id=generationSelect.value;
  if(busy||!s||!same(s)||!historyEntries.has(id)){clearHistory();historyControls();return;}
  lock(true);
  try{
   const result=await request('export-generation',s,{generation:id});
   if(!same(s)){clearHistory();return;}
   const doc=result.generation,entry=historyEntries.get(id);
   if(!doc||doc.schema!==1||doc.digest!==id||doc.created!==entry.created||doc.scope?.owner!==s.owner||doc.scope?.account!==s.account||!doc.values||typeof doc.values!=='object'||Array.isArray(doc.values)||Object.keys(doc.values).length!==entry.ledgers||Object.values(doc.values).some(v=>typeof v!=='string'))throw Error('Historical generation changed; list again.');
   downloadFile('igc-windows-recovery-'+doc.created+'.json',JSON.stringify(doc),'application/json');
   historyStatus.textContent='Verified historical JSON exported. No browser data changed.';
  }catch(e){if(same(s)){clearHistory();historyStatus.textContent='Historical export unavailable: '+String(e.message||e);}}
  finally{lock(false);}
 };
 // Capture ordinary ledgers and actual durable stores using one scope fence.
 // Fingerprints are change detectors, not cross-store transactions.
 async function collectDurable(s,prior){
  const before=collect(),live=evidence(before,null),values={...live};
  if(!Object.hasOwn(values,focusKey)&&prior?.values?.[focusKey])values[focusKey]=prior.values[focusKey];
  const snapshotFingerprint=window.igcWindowsSnapshotFingerprint?.()??null,countsFingerprint=window.igcWindowsCountsFingerprint?.()??null;
  const check=()=>{
   if(!same(s)||JSON.stringify(before)!==JSON.stringify(collect())||
      localStorage.getItem(activeFocusKey)!==(live[focusKey]??null)||
      (window.igcWindowsSnapshotFingerprint?.()??null)!==snapshotFingerprint||
      (window.igcWindowsCountsFingerprint?.()??null)!==countsFingerprint||
      (Object.hasOwn(live,auditKey)&&JSON.stringify(auditRows())!==live[auditKey]))
     throw Error('Workspace or evidence changed during capture; retry.');
  };
  check();
  if(typeof window.igcAuditGetEvents==='function'){
   if(typeof window.igcWindowsReadDurableAudit!=='function')throw Error('Native durable audit reader unavailable.');
   values[auditKey]=JSON.stringify(await window.igcWindowsReadDurableAudit());check();
  }
  if(typeof window.igcWindowsReadDurableSnapshots==='function'){
   values[snapshotKey]=JSON.stringify(await window.igcWindowsReadDurableSnapshots());check();
  }
  if(typeof window.igcWindowsReadDurableCounts==='function'){
   const counts=await window.igcWindowsReadDurableCounts();
   if(counts.latest.length||counts.history.length||prior?.has_counts)values[countsKey]=JSON.stringify(counts);
   check();
  }
  return {values,live,snapshotFingerprint,countsFingerprint,check};
 }
 function compareLedgerBytes(current,saved){
  const result={matching:0,currentOnly:0,savedOnly:0,different:0};
  for(const key of new Set([...Object.keys(current),...Object.keys(saved)])){
   if(!Object.hasOwn(saved,key))result.currentOnly++;
   else if(!Object.hasOwn(current,key))result.savedOnly++;
   else if(current[key]===saved[key])result.matching++;
   else result.different++;
  }
  return result;
 }
 exportLive.onclick=async()=>{
  if(busy)return;
  clearLive();
  const s=scope();if(!s){liveStatus.textContent='Select a verified account first.';return;}
  // Preserve the selected restore document and any interrupted intent.
  // The live export never inherits archived Focus from a native generation.
  const comparison=selected&&selectedScope&&same(selectedScope)?selected:null;
  liveScope=s;lock(true);
  try{
   const capture=await collectDurable(s,null);capture.check();
   const result=await request('export-live',s,{values:capture.values});
   capture.check();
   const doc=result.generation;
   if(!doc||doc.schema!==1||typeof doc.digest!=='string'||!/^[0-9a-f]{64}$/.test(doc.digest)||
      typeof doc.created!=='string'||!/^[0-9]{20}$/.test(doc.created)||
      doc.scope?.owner!==s.owner||doc.scope?.account!==s.account||
      !doc.values||typeof doc.values!=='object'||Array.isArray(doc.values)||
      canonical(doc.values)!==canonical(capture.values))
     throw Error('Current evidence receipt differs; no file exported.');
   // A detached envelope may be inspected/imported under the existing
   // explicit rules, but this button does not capture, adopt or restore it.
   downloadFile('igc-windows-current-evidence-'+doc.created+'.json',JSON.stringify(doc),'application/json');
   let message='Verified current evidence exported. No saved or browser data changed.';
   if(comparison){
    const c=compareLedgerBytes(doc.values,comparison.values);
    message+=' Selected recovery comparison (serialized ledgers): '+c.matching+' matching, '+c.currentOnly+' current-only, '+c.savedOnly+' saved-only, '+c.different+' different. This is not a merge or restore recommendation.';
   }
   liveStatus.textContent=message;
  }catch(e){if(same(s))liveStatus.textContent='Current evidence export unavailable: '+String(e.message||e);else clearLive();}
  finally{lock(false);}
 };
 const comparisonLabels={
  ig_v13_protected:'Protected profiles',ig_v13_done:'Reviewed membership',ig_v39_action_log:'Action history',
  ig_v47_pending_requests:'Imported pending requests',ig_v47_pending_opened:'Opened pending profiles',
  igc_pending_double_check_seen_v1:'Pending double-check cycle',ig_cleaner_v96_double_check_seen:'Double-check cycle',
  ig_cleaner_v96_recheck_seen:'Recheck cycle',ig_cleaner_v95_recheck_seen:'Legacy recheck cycle',
  ig_v15_review_meta:'Review metadata',ig_v43_snooze_map:'Snoozed profiles',
  ig_v50_pending_review_meta:'Pending review metadata',ig_v50_pending_snooze_map:'Pending snoozes',
  ig_v69_profile_history:'Profile history',igc_recovery_focus_evidence_v1:'Archived Focus',
  igc_recovery_audit_events_v1:'Audit events',igc_recovery_relation_snapshots_v1:'Relationship snapshots',
  igc_recovery_profile_counts_v1:'Profile Counts'
 };
 function comparisonSelection(s){
  if(historyScope&&same(historyScope)&&historyEntries.has(generationSelect.value))return generationSelect.value;
  if(selected&&selectedScope&&same(selectedScope)&&!imported&&typeof selected.digest==='string'&&/^[a-f0-9]{64}$/.test(selected.digest))return selected.digest;
  return null;
 }
 function formatComparison(result,s,id){
  if(!result||result.schema!==1||result.scope?.owner!==s.owner||result.scope?.account!==s.account||
     result.saved_digest!==id||!Array.isArray(result.rows)||!result.rows.length||result.rows.length>19)
    throw Error('Comparison receipt differs.');
  const seen=new Set(),lines=[];
  for(const row of result.rows){
   if(!row||!Object.hasOwn(comparisonLabels,row.ledger)||!['indexed','unrecognized','archive-only'].includes(row.mode)||
      typeof row.current_present!=='boolean'||typeof row.saved_present!=='boolean'||(!row.current_present&&!row.saved_present))
     throw Error('Invalid comparison row.');
   const parts=row.ledger===countsKey?['latest','history']:['records'];
   if(row.mode==='indexed'?!parts.includes(row.part):row.part!=='opaque')throw Error('Invalid comparison collection.');
   if((row.mode==='archive-only')!==(row.ledger===focusKey))throw Error('Invalid archive comparison classification.');
   const identity=row.ledger+':'+row.part;
   if(seen.has(identity))throw Error('Duplicate comparison collection.');
   seen.add(identity);
   const label=comparisonLabels[row.ledger]+(row.ledger===countsKey&&row.mode==='indexed'?' · '+row.part:'');
   const presence=(!row.current_present?' [current ledger absent]':'')+(!row.saved_present?' [saved ledger absent]':'');
   if(row.mode!=='indexed'){
    lines.push(label+presence+': '+(row.mode==='archive-only'?'archive only; not compared as profiles':'unrecognized or duplicate identities; inspect original files'));
    continue;
   }
   const fields=['same','current_only','saved_only','changed'];
   if(fields.some(k=>!Number.isSafeInteger(row[k])||row[k]<0)||!row.examples||typeof row.examples!=='object'||Array.isArray(row.examples))throw Error('Invalid comparison counts.');
   if((!row.current_present&&(row.same||row.current_only||row.changed))||(!row.saved_present&&(row.same||row.saved_only||row.changed)))throw Error('Inconsistent comparison counts.');
   lines.push(label+presence+': '+row.same+' matching · '+row.current_only+' current only · '+row.saved_only+' saved only · '+row.changed+' different');
   const profileExamples=['ig_v13_protected','ig_v13_done','ig_v47_pending_requests','ig_v47_pending_opened','igc_pending_double_check_seen_v1','ig_cleaner_v96_double_check_seen','ig_cleaner_v96_recheck_seen','ig_cleaner_v95_recheck_seen','ig_v15_review_meta','ig_v43_snooze_map','ig_v50_pending_review_meta','ig_v50_pending_snooze_map','ig_v69_profile_history'].includes(row.ledger)||(row.ledger===countsKey&&row.part==='latest');
   if(!profileExamples&&Object.keys(row.examples).length)throw Error('Unexpected comparison examples.');
   for(const [key,examples] of Object.entries(row.examples)){
    if(!['current_only','saved_only','changed'].includes(key)||!Array.isArray(examples)||examples.length>8||examples.length>row[key]||
       new Set(examples).size!==examples.length||examples.some(name=>typeof name!=='string'||!/^[a-z0-9._]{1,30}$/.test(name)))throw Error('Invalid comparison examples.');
    if(examples.length)lines.push('  '+key.replaceAll('_',' ')+': '+examples.join(', ')+(row[key]>examples.length?' …':''));
   }
  }
  return lines.join('\n');
 }
 compare.onclick=async()=>{
  if(busy)return;
  clearComparison();
  const s=scope(),id=s&&comparisonSelection(s);
  if(!s||!id){compareStatus.textContent='Preview a native saved recovery or select a verified historical generation first.';return;}
  comparisonScope=s;lock(true);
  try{
   const capture=await collectDurable(s,null);capture.check();
   const result=await request('compare-live',s,{generation:id,values:capture.values});
   capture.check();
   if(comparisonSelection(s)!==id)throw Error('Saved selection changed; compare again.');
   const report=formatComparison(result,s,id);
   compareReport.textContent=report;
   compareStatus.textContent='Read-only comparison against saved '+id.slice(0,12)+'… · '+new Date().toISOString()+'. Up to 8 example profiles per difference. Missing is not a confirmed deletion; no changes applied.';
  }catch(e){if(same(s)){compareReport.textContent='';compareStatus.textContent='Comparison unavailable: '+String(e.message||e);}else clearComparison();}
  finally{lock(false);}
 };
 closePreview.onclick=()=>{
  if(busy||pending||!selected||!selectedScope||!same(selectedScope))return;
  reset();lastFullCapture=0;lastSaved=null;lastFailedAt=0;
  status.textContent='Preview closed. Automatic recovery may resume; conflicting evidence is still protected.';
  lock(false);
 };
 function bindCaptureScope(s){
  if(automaticScope&&!same(automaticScope)){lastSaved=null;lastFullCapture=0;lastFailedAt=0;}
  automaticScope=s;
 }
 async function run(mode){
  if(busy)return;
  const s=scope();reset();bindCaptureScope(s);
  if(!s){status.textContent='Select a verified named account or signed-out legacy data; reload after changing login.';return;}
  lock(true);
  try{
   const result=await request(mode==='preview'?'preview':'capture-status',s);
   if(!same(s))return;
   if(result.restore_blocked===true){
    if(result.generation!==null||typeof result.restore_pending!=='string'||!/^[0-9a-f]{64}$/.test(result.restore_pending))throw Error('Invalid interrupted restore status.');
    display(null,s,'Interrupted restore is blocked: the exact generation is missing or no longer current. List saved generations to export evidence, or explicitly abandon this intent. No substitute will be restored.',result.restore_pending,result.restore_mode,result.restore_revision);
    return;
   }
   if(mode==='preview'){
    display(result.generation,s,result.restore_pending?'Interrupted restore: resume or explicitly abandon the intent.':result.corrupt_newer?'Newer corrupt generation preserved.':'Restore only missing/identical ledgers; conflicts block.',result.restore_pending||null,result.restore_mode||null,result.restore_revision);
    return;
   }
   if(result.restore_pending){
    // Compact capture status is deliberately not a restorable document.
    const full=await request('preview',s);
    if(!same(s))return;
    if(full.restore_blocked||full.generation?.digest!==result.generation?.digest||full.restore_pending!==result.restore_pending||full.restore_mode!==result.restore_mode||full.restore_revision!==result.restore_revision)throw Error('Recovery changed; preview again.');
    display(full.generation,s,'Interrupted restore: resume or explicitly abandon the intent.',full.restore_pending,full.restore_mode,full.restore_revision);
    return;
   }
   if(result.corrupt_newer)throw Error('Corrupt recovery requires inspection; no automatic replacement.');
   const revision=result.restore_revision,expected=result.generation?.digest||null;
   if(!validRevision(revision))throw Error('Invalid recovery revision; collect fresh evidence.');
   const {values,live,snapshotFingerprint,countsFingerprint,check}=await collectDurable(s,result.generation);
   check();
   // Classify actual records, not the non-empty compact envelope.
   // Wrong-type empty ledgers remain invalid and go through native admission.
   const noEvidence=Object.entries(values).every(([key,raw])=>{
    if(keys.includes(key))return emptyOrdinary(key,raw);
    const value=JSON.parse(raw);
    if(key===countsKey)return !!value&&Array.isArray(value.latest)&&Array.isArray(value.history)&&!value.latest.length&&!value.history.length;
    return (key===auditKey||key===snapshotKey)&&Array.isArray(value)&&!value.length;
   });
   if(noEvidence){
    status.textContent=result.generation?'Browser ledgers are empty; saved recovery retained. Open Preview recovery.':'No saved decisions yet.';lastFullCapture=Date.now();
    return result.generation?null:check;
   }
   check();
   const receipt=await request('capture',s,{values,expected,revision});
   if(!same(s))return;
   if(!receipt||receipt.scope?.owner!==s.owner||receipt.scope?.account!==s.account||
      receipt.revision!==revision||receipt.expected!==expected||
      typeof receipt.digest!=='string'||!/^[0-9a-f]{64}$/.test(receipt.digest)||
      typeof receipt.created!=='string'||!/^\d{20}$/.test(receipt.created)||
      typeof receipt.unchanged!=='boolean'||(receipt.unchanged&&receipt.digest!==expected))
    throw Error('Unverified capture receipt; inspect saved recovery before retrying.');
   // The acknowledged snapshot may be valid, but it is not proof that the
   // browser still contains those bytes after the network round trip.
   check();
   lastSaved=JSON.stringify([s,live,snapshotFingerprint,countsFingerprint]);lastFullCapture=Date.now();lastFailedAt=0;status.textContent='Verified Windows recovery saved: '+receipt.created+' UTC.';
   return check;
  }catch(e){lastFailedAt=Date.now();if(same(s))status.textContent='Recovery not saved: '+String(e.message||e);else status.textContent='Workspace changed during recovery; original retained.';}
  finally{lock(false);}
 }
 // Reuse the existing capture path before an owner-confirmed Setup.
 // No hidden restore or new store; a blocked preview is never dismissed.
 window.igcPrepareWindowsUpdateRecovery=async function(){
  if(busy||selected||pending)throw Error('Finish or close the Windows recovery preview before updating.');
  if(window.igcAutoSwitchGuard?.()!==true)throw Error('Pause automations and verify they stopped before updating.');
  const check=await run('save');
  if(typeof check!=='function')throw Error('Update paused: '+status.textContent);
  check();
  if(window.igcAutoSwitchGuard?.()!==true)throw Error('Automation state changed; update paused.');
  return true;
 };
 save.onclick=()=>run('save');preview.onclick=()=>run('preview');
 input.onchange=async()=>{
  if(busy)return;
  const s=scope(),file=input.files?.[0];reset();
  if(!s||!file)return;
  lock(true);
  try{
   if(file.size>32*1024*1024+64*1024)throw Error('Recovery file exceeds the supported size.');
   const raw=await file.text();if(!same(s))return;
   const result=await request('inspect-import',s,{raw});if(!same(s))return;
   imported={raw,expected:result.local_digest};
   display(result.generation,s,'Imported file verified, not applied. Confirm restore to adopt it.',null,null,result.restore_revision);
  }catch(e){if(same(s))status.textContent='Import rejected: '+String(e.message||e);}
  finally{input.value='';lock(false);}
 };
 exp.onclick=()=>{
  if(busy||!selected||!selectedScope||!same(selectedScope)){reset();return;}
  downloadFile('igc-windows-recovery-'+selected.created+'.json',JSON.stringify(selected),'application/json');
 };
 abandon.onclick=async()=>{
  const s=selectedScope,id=pending,mode=pendingMode,revision=selectedRevision;
  if(busy||!s||!id||!same(s)||!Object.hasOwn(modeLabels,mode))return;
  if(window.igcAutoSwitchGuard?.()!==true){status.textContent='Confirm automations are stopped before abandoning the restore intent.';return;}
  if(!confirm('Abandon this interrupted restore intent ('+modeLabels[mode]+')? No saved recovery or browser data will be deleted or reverted.'))return;
  if(!same(s)||window.igcAutoSwitchGuard?.()!==true)return;
  lock(true);
  try{
   const abandoned=await request('abandon-restore',s,{generation:id,mode,revision,confirmation:'abandon_restore_intent'});
   if(!same(s))return;
   if(abandoned.generation!==id||abandoned.pending!==false||abandoned.mode!==mode||abandoned.revision!==revision)throw Error('Abandon receipt differs; preview again.');
   reset();status.textContent='Restore intent abandoned; all saved data retained. Inspect local data before continuing.';
  }catch(e){if(same(s))status.textContent=String(e.message||e);}
  finally{lock(false);}
 };
 restore.onclick=async()=>{
  const s=selectedScope,doc=selected,external=imported,mode=restoreMode.value,revision=selectedRevision;
  if(busy||!s||!doc||!same(s)){reset();return;}
  if(!Object.hasOwn(modeLabels,mode)||!modeAvailable(doc,mode)||(external&&mode!=='full')||(pending&&pendingMode!==mode)){status.textContent='Select an available restore scope or resume the exact pending scope.';return;}
  if(window.igcAutoSwitchGuard?.()!==true){status.textContent='Confirm automations are stopped before restoring.';return;}
  lock(true);
  try{
   const current=external?await request('inspect-import',s,{raw:external.raw}):await request('preview',s);
   if(!same(s)||!validRevision(revision)||current.restore_revision!==revision||current.generation?.digest!==doc.digest||(external&&current.local_digest!==external.expected))throw Error('Recovery changed; preview again. Nothing restored.');
   if(current.restore_pending&&current.restore_mode!==mode)throw Error('Another restore scope is pending; preview again.');
   if(window.igcAutoSwitchGuard?.()!==true)throw Error('Confirm automations are stopped before restoring.');
   const before=collect(),focusBefore=localStorage.getItem(activeFocusKey);
   const target=mode==='full'?doc.values:Object.fromEntries(modeKeys[mode].map(key=>[key,doc.values[key]]));
   const ordinaryTarget=keys.filter(key=>Object.hasOwn(target,key));
   const expectedOrdinary={...before};
   // All populated conflicting target bytes block before any intent.
   for(const key of mode==='full'?keys:ordinaryTarget){
    if(Object.hasOwn(before,key)&&before[key]!==target[key]&&!emptyOrdinary(key,before[key]))throw Error('Different local data exists; export for manual reconciliation. Nothing changed.');
   }
   const audit=target[auditKey]===undefined?null:JSON.parse(target[auditKey]);
   if(audit!==null&&typeof window.igcAuditMergeRemoteEvents!=='function')throw Error('Audit restore unavailable.');
   const snapshots=target[snapshotKey]===undefined?null:JSON.parse(target[snapshotKey]);
   if(snapshots&&typeof window.igcWindowsMergeSnapshots!=='function')throw Error('Snapshot restore unavailable.');
   const counts=target[countsKey]===undefined?null:JSON.parse(target[countsKey]);
   if(counts&&typeof window.igcWindowsMergeCounts!=='function')throw Error('Profile Counts restore unavailable.');
   // Preflight all actual durable stores before any browser write or intent.
   // Each store still rechecks its own identity in its write transaction.
   const requireRestoreScope=()=>{
    if(!same(s)||window.igcAutoSwitchGuard?.()!==true)throw Error('Workspace or automation changed; restore paused.');
    const live=collect();
    if(keys.some(key=>expectedOrdinary[key]!==live[key])||localStorage.getItem(activeFocusKey)!==focusBefore)throw Error('Ordinary ledgers or Focus changed; restore paused.');
   };
   requireRestoreScope();
   await durableEvidence(audit,snapshots,counts,false,requireRestoreScope);
   requireRestoreScope();
   if(JSON.stringify(before)!==JSON.stringify(collect()))throw Error('Local data changed during preflight; preview again.');
   const question=mode==='full'?'Restore verified missing ledgers, audit, historical snapshots and Profile Counts for this window/account? Focus evidence stays archived. No external actions will run.':ordinaryTarget.length?'Restore '+modeLabels[mode]+' for this window/account? Only selected saved ledgers will be written, and non-empty conflicting values block restoration. Pending request lists, Seen cycles, snoozes and active Focus are not restored in this mode. Opened is not confirmed. No external actions will run.':'Restore '+modeLabels[mode]+' for this window/account? Current Reviewed, Protected, Pending, Focus and other ordinary ledgers will not be written. Conflicting records in this store block restoration. No external actions will run.';
   if(!confirm(question))return;
   requireRestoreScope();
   if(JSON.stringify(before)!==JSON.stringify(collect()))throw Error('Workspace changed; nothing restored.');
   // Adopt imported evidence on disk before touching the browser, so an
   // interrupted restore can be retried from the native generation.
   let durableDigest=doc.digest;
   if(external){
    const adopted=await request('adopt-import',s,{raw:external.raw,expected:external.expected,revision});
    durableDigest=adopted.digest;
    if(!same(s)||JSON.stringify(before)!==JSON.stringify(collect()))throw Error('Workspace changed; native recovery retained. Preview again.');
   }
   requireRestoreScope();
   const begun=await request('begin-restore',s,{generation:durableDigest,mode,revision});
   if(begun.generation!==durableDigest||begun.pending!==true||begun.mode!==mode||!validRevision(begun.revision)||begun.revision===revision)throw Error('Restore intent receipt differs; preview again.');
   const attemptRevision=begun.revision;
   if(same(s)){pending=durableDigest;pendingMode=mode;selectedRevision=attemptRevision;refreshModes();}
   requireRestoreScope();
   if(!same(s)||JSON.stringify(before)!==JSON.stringify(collect())||window.igcAutoSwitchGuard?.()!==true)throw Error('Workspace changed; recovery intent retained. Preview again.');
   // Recheck native identity after awaited responses and before touching
   // another store. This is not a cross-store transaction: an in-flight
   // IndexedDB commit may finish, but no stale callback advances the flow.
   const assertActiveIntent=async()=>{
    requireRestoreScope();
    const active=await request('capture-status',s);
    requireRestoreScope();
    if(active.restore_blocked||active.generation?.digest!==durableDigest||active.restore_pending!==durableDigest||active.restore_mode!==mode||active.restore_revision!==attemptRevision)throw Error('Restore revision changed; preview again.');
   };
   const written=[];
   let finishing=false;
   try{
    await assertActiveIntent();
    if(JSON.stringify(before)!==JSON.stringify(collect()))throw Error('Local data changed; preview again.');
    for(const [key,raw] of Object.entries(target)){
     if(key===focusKey||key===auditKey||key===snapshotKey||key===countsKey)continue;
     if(!keys.includes(key))throw Error('Unsupported recovery ledger.');
     if(before[key]===raw)continue;
     requireRestoreScope();
     written.push(key);localStorage.setItem(key,raw);
     if(localStorage.getItem(key)!==raw)throw Error('Recovery readback failed.');
     expectedOrdinary[key]=raw;
    }
    if(audit!==null){
     await assertActiveIntent();
     const result=await window.igcAuditMergeRemoteEvents(audit);
     requireRestoreScope();
     if(result?.ok!==true)throw Error('Audit recovery did not complete.');
    }
    // Each awaited store is a scope boundary. Then re-read the actual
    // target records, not the IDs echoed by a merge operation or RAM cache.
    requireRestoreScope();
    if(snapshots!==null){await assertActiveIntent();await window.igcWindowsMergeSnapshots(snapshots);}
    requireRestoreScope();
    if(counts!==null){await assertActiveIntent();await window.igcWindowsMergeCounts(counts);}
    requireRestoreScope();
    await assertActiveIntent();
    const proof=await durableEvidence(audit,snapshots,counts,true,requireRestoreScope);
    await assertActiveIntent();
    const values=collect();
    for(const key of keys)if(Object.hasOwn(target,key)&&values[key]!==target[key])throw Error('Ordinary ledger changed before completion.');
    const ids=(proof[auditKey]||[]).map(row=>row.id),snapshotIds=(proof[snapshotKey]||[]).map(row=>row.id);
    const measured=proof[countsKey],countsReceipt=measured?{latest:measured.latest.map(row=>row.username),history:measured.history.map(row=>[row.username,row.checked_at,row.followers,row.following])}:null;
    finishing=true;
    const finished=await request('finish-restore',s,{generation:durableDigest,mode,revision:attemptRevision,values:Object.fromEntries(ordinaryTarget.map(key=>[key,values[key]])),audit_ids:ids,snapshot_ids:snapshotIds,counts_receipt:countsReceipt,durable_readback:proof});
    if(!same(s))return;
    if(finished.generation!==durableDigest||finished.pending!==false||finished.mode!==mode||finished.revision!==attemptRevision)throw Error('Invalid completion receipt.');
    requireRestoreScope();
   }catch(e){
    // A lost final response may mean the native intent was already completed.
    // Keep verified local writes; never undo a possibly successful restore.
    if(finishing)throw Error('Restore readback was written, but completion is uncertain. Preview again; no automatic rollback.');
    // Never roll back into a changed account. A partial restore remains
    // retryable against the native generation; never resume automation.
    let rollback=same(s);
    // A newer attempt may have reused these exact values. Never undo its
    // data based on a stale or unavailable native revision.
    if(rollback&&written.length){try{await assertActiveIntent();}catch(_){rollback=false;}}
    if(rollback)for(const key of written.reverse()){
     try{
      if(localStorage.getItem(key)!==doc.values[key]&&localStorage.getItem(key)!==(Object.hasOwn(before,key)?before[key]:null)){rollback=false;continue;}
      if(Object.hasOwn(before,key))localStorage.setItem(key,before[key]);else localStorage.removeItem(key);
      if(localStorage.getItem(key)!==(Object.hasOwn(before,key)?before[key]:null))rollback=false;
     }catch(_){rollback=false;}
    }
    if(!rollback)throw Error('Restore interrupted; native recovery retained. Do not run robots; preview again.');
    throw e;
   }
   reset();location.reload();
  }catch(e){
   if(!same(s)){reset();status.textContent='Workspace changed during restore; original account recovery retained. Preview this account again.';}
   else status.textContent=String(e.message||e);
  }
  finally{lock(false);}
 };
 function auto(){
  if(busy)return;
  if(historyScope&&!same(historyScope)){clearHistory();historyControls();}
  if(liveScope&&!same(liveScope))clearLive();
  if(comparisonScope&&!same(comparisonScope))clearComparison();
  if(selectedScope&&!same(selectedScope)){reset();status.textContent='Workspace changed; preview this account again.';}
  const s=scope();
  bindCaptureScope(s);
  if(!s||selected||pending||(lastFailedAt&&Date.now()-lastFailedAt<60000))return;
  try{
   // Audit and Focus can change without modifying an ordinary ledger.
   // Avoid posting unchanged generations; preserve archived Focus evidence.
   const now=evidence(collect(),null);
   if(Date.now()-lastFullCapture>=60000||JSON.stringify([s,now,window.igcWindowsSnapshotFingerprint?.()??null,window.igcWindowsCountsFingerprint?.()??null])!==lastSaved)return run('save');
  }catch(e){status.textContent='Recovery waiting: '+String(e.message||e);}
 }
 // A verified browser commit wakes the EXISTING native capture pipeline.
 // Coalesce synchronous ledger writes and read the final published state.
 // The scheduled hint is account/generation-bound; it never bypasses the
 // manual preview, in-flight restore, failed-capture backoff or native CAS.
 let captureHint=null;
 function dispatchCaptureHint(ticket){
  if(captureHint!==ticket)return;
  if(!same(ticket.scope)){captureHint=null;return;}
  // A local commit while a read/export/capture is in flight is not lost.
  // Wait for the existing UI lock to release, not a repeating busy timer.
  if(busy){ticket.waiting=true;return;}
  captureHint=null;
  return auto();
 }
 function resumeCaptureHint(){
  const ticket=captureHint;
  if(!ticket?.waiting)return;
  ticket.waiting=false;
  setTimeout(()=>dispatchCaptureHint(ticket),250);
 }
 window.igcScheduleWindowsRecovery=function(){
  const observed=scope();
  if(!observed)return;
  // Coalesce only the same identity/generation. A verified commit from
  // another scope must not be swallowed by an obsolete queued callback.
  if(captureHint&&same(captureHint.scope))return;
  const ticket={scope:observed,waiting:false};captureHint=ticket;
  setTimeout(()=>dispatchCaptureHint(ticket),250);
 };
 // A manual preview can be opened before the delayed initial capture.
 // Respect the same selection/pending fences as recurring auto capture.
 setTimeout(function igcRecoveryStartup(){return auto()},1500);setInterval(auto,10000);
 document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')auto();});
})();
</script>
"""


WINDOWS_DURABLE_AUDIT_HOOK = r"""
window.igcWindowsReadDurableAudit=async function(){
 const scope=captureAuditScope();
 return auditSerial(async()=>{
  requireAuditReady(scope);
  const raw=localStorage.getItem(FALLBACK), fallback=auditFallback(raw), rows=await auditReadDb(scope);
  scope.check();
  if(localStorage.getItem(FALLBACK)!==raw)throw Error('Audit fallback changed during recovery capture.');
  const known=new Map(rows.map(x=>[x.id,x]));
  for(const item of fallback){
   if(known.has(item.id))assertAuditEvidence(known.get(item.id),item);
   else known.set(item.id,item);
  }
  requireAuditReady(scope);
  return [...known.values()].map(normalizeEvent).sort((a,b)=>Number(b.ts)-Number(a.ts)||a.id.localeCompare(b.id));
 });
};
"""

WINDOWS_DURABLE_SNAPSHOT_HOOK = r"""

// Reuse the actual scoped relationship snapshot database. Never restore an
// import queue, current relationship state, or a raw Instagram archive.
window.igcWindowsSnapshotFingerprint=()=>JSON.stringify(H.snapshots);
window.igcWindowsReadDurableSnapshots=async function(){
 const ledger=await snapshotReadLedger(false);
 return ledger.rows.sort((a,b)=>a.id.localeCompare(b.id));
};
window.igcWindowsMergeSnapshots=rows=>snapshotMergeRows(rows);

"""

WINDOWS_DURABLE_COUNTS_HOOK = r"""

function windowsCountsScope(){return captureCountsScope()}
function windowsCountsCheck(s){countsScopeCheck(s)}
function windowsCountRecord(row,history=false,legacy=false){
 if(!countsRecordValid(row,history,legacy))throw Error('Invalid saved Profile Counts evidence.');
 return {username:row.username,followers:validCount(row.followers),following:validCount(row.following),
  checked_at:row.checked_at,status:row.status,source:countsSource(row),approximate:row.approximate===true||row.approximate==='true'};
}
function windowsCountId(row){return JSON.stringify([row.username,row.checked_at,row.followers,row.following]);}
function windowsCountsCanonical(row){return JSON.stringify(windowsCountRecord(row));}
function windowsCountsPayload(data){
 if(!data||typeof data!=='object'||!Array.isArray(data.latest)||!Array.isArray(data.history))throw Error('Invalid Profile Counts recovery payload.');
 const latest=new Map(),history=new Map();
 for(const r of data.latest){const row=windowsCountRecord(r);if(latest.has(row.username))throw Error('Duplicate latest count.');latest.set(row.username,row);}
 for(const r of data.history){const row=windowsCountRecord(r,true),id=windowsCountId(row);if(history.has(id))throw Error('Duplicate dated measurement.');history.set(id,row);}
 for(const row of latest.values())if(row.status==='ok'){
  const prior=history.get(windowsCountId(row));
  if(!prior||windowsCountsCanonical(prior)!==windowsCountsCanonical(row))throw Error('Latest successful count lacks matching dated evidence and provenance.');
 }
 return {latest,history};
}
async function windowsCountsLedger(s){
 const legacy=countsLegacySnapshot(s.key),historyName=historyKey(s.key),fallbackRaw=window.localStorage.getItem(historyName);
 const guard=()=>{
  countsLegacyCheck(s,legacy.raw);
  if(window.localStorage.getItem(historyName)!==fallbackRaw)throw Error('Counts fallback changed during read or restore.');
 };
 async function readPrimary(){
  const db=await countsDb();if(!db)throw Error('Counts IndexedDB unavailable.');
  try{guard();const rows=await countsRows(db,s.key);guard();return rows;}finally{db.close();}
 }
 const stored=await readPrimary();
 const dated=await historyRead(undefined,s,true);guard();
 // The history read can yield to another window's latest transaction.
 // Refuse a mixed-time capture instead of presenting stale latest as
 // verified. This is a stability check, not cross-database ACID.
 const verifiedPrimary=await readPrimary();
 if(!countsSame(stored,verifiedPrimary))throw Error('Latest Profile Counts changed during durable read; retry.');
 guard();
 const latest=new Map(),history=new Map(),projection=Object.create(null);
 function addHistory(raw,legacyRow=false){
  const row=windowsCountRecord(raw,true,legacyRow),id=windowsCountId(row);
  if(history.has(id)&&windowsCountsCanonical(history.get(id))!==windowsCountsCanonical(row))throw Error('Conflicting dated count evidence.');
  history.set(id,row);
 }
 // historyRead already validates and unions primary + fallback.
 for(const row of dated)addHistory(row,true);
 for(const source of [legacy.records,stored])for(const [u,raw] of Object.entries(source)){
  const row=windowsCountRecord(raw,false,true);
  if(u!==row.username)throw Error('Invalid latest count identity.');
  if(row.status==='ok')addHistory(row);
  const old=latest.get(u);
  if(countsEqualMomentConflict(old,row))throw Error('Conflicting latest count evidence.');
  if(countsPrefer(row,old)){latest.set(u,row);projection[u]=raw;}
  else if(old&&windowsCountsCanonical(old)===windowsCountsCanonical(row))projection[u]=raw;
 }
 guard();
 const payload={latest:[...latest.values()].sort((a,b)=>a.username.localeCompare(b.username)),history:[...history.values()].sort((a,b)=>windowsCountId(a).localeCompare(windowsCountId(b)))};
 return {payload,stored,projection,guard};
}
async function windowsCountsRead(s){return (await windowsCountsLedger(s)).payload}
window.igcWindowsCountsFingerprint=()=>JSON.stringify(read());
window.igcWindowsReadDurableCounts=()=>windowsCountsRead(windowsCountsScope());
window.igcWindowsMergeCounts=function(payload){
 const incoming=windowsCountsPayload(payload),s=windowsCountsScope();
 return countsIngest(s,async()=>{
  const ledger=await windowsCountsLedger(s),previous=windowsCountsPayload(ledger.payload);
  ledger.guard();
  const changes=[];
  for(const [u,row] of incoming.latest){
   if(previous.latest.has(u)&&windowsCountsCanonical(previous.latest.get(u))!==windowsCountsCanonical(row))
    throw Error('Different latest Profile Counts exists; reconcile manually.');
   const primary=countsExpected(ledger.stored,u);
   if(primary!==undefined&&windowsCountsCanonical(windowsCountRecord(primary,false,true))!==windowsCountsCanonical(row))
    throw Error('Different primary Profile Counts exists; reconcile manually.');
   // Recheck even an identical existing primary in the write transaction.
   // A missing primary can be restored from explicitly selected evidence.
   changes.push([u,primary===undefined?row:primary]);
  }
  for(const [id,row] of incoming.history)if(previous.history.has(id)&&windowsCountsCanonical(previous.history.get(id))!==windowsCountsCanonical(row))
   throw Error('Different historical Profile Counts exists; reconcile manually.');
  const historyRows=[...incoming.history.values()];
  try{
   // Use the canonical append-only ledger, including its fallback identity
   // checks, not a second insert implementation that duplicates fallback.
   await historyPersist(historyRows,s,{guard:ledger.guard,requireDb:true});
   ledger.guard();
   const db=await countsDb();if(!db)throw Error('Counts IndexedDB unavailable.');
   try{await countsPersist(db,s,changes,ledger.stored,ledger.guard);}finally{db.close();}
   ledger.guard();
   const verified=await windowsCountsLedger(s),after=windowsCountsPayload(verified.payload);ledger.guard();
   for(const [u,row] of incoming.latest)if(!after.latest.has(u)||windowsCountsCanonical(after.latest.get(u))!==windowsCountsCanonical(row))throw Error('Latest count readback incomplete.');
   for(const [id,row] of incoming.history)if(!after.history.has(id)||windowsCountsCanonical(after.history.get(id))!==windowsCountsCanonical(row))throw Error('Historical count readback incomplete.');
   // Render the verified raw projection. Do not migrate unrelated legacy
   // records as a side effect of an explicitly selected Vault restore.
   countsInvalidate(s);countsCache.set(s.key,verified.projection);windowsCountsCheck(s);
   window.igcCountsRender();countsCommitHint(s);
   return {latest:[...incoming.latest.keys()],history:historyRows.map(r=>[r.username,r.checked_at,r.followers,r.following])};
  }catch(e){countsInvalidate(s);throw e}
 });
};

"""

APP_NAME = "Insta Cleaner Pro"
BUNDLED_HTML = "IG-Cleaner-Pro.html"
BUNDLED_VERSION = "android-signing.json"


def app_version() -> str:
    """Read the actual packaged version, never assume the public release tag."""
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
    metadata = root / "metadata" / BUNDLED_VERSION
    if not metadata.is_file() and not getattr(sys, "frozen", False):
        metadata = root / "release" / BUNDLED_VERSION
    value = str(json.loads(metadata.read_text(encoding="utf-8"))["versionName"])
    numeric_version("v"+value)
    return value


def app_home() -> Path:
    """Stable across updates: file:// page and Chrome workspace identity persist."""
    base = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local"))
    return base / "Michels Lab" / "Insta Cleaner Pro"


def bundled_html() -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / "ui" / BUNDLED_HTML


def prepare_html(source: Path, destination: Path, *, automation_activity=False, window_lease=False) -> Path:
    """Copy on content change, adding only the single-account activity view."""
    if not source.is_file():
        raise FileNotFoundError("The installed executable is missing the Insta Cleaner interface.")
    incoming = source.read_bytes()
    if len(incoming) < 100_000:
        raise ValueError("The bundled interface is incomplete.")
    if automation_activity:
        # One statistics/history disclosure for this window's account only.
        # Each adapter is required by the installed Vault, not optional
        # decoration. Anchor on the owning ledger's stable public/function
        # boundary, never the first statements of a mutable function body.
        hooks = (
            (b"window.igcCountsStorageReady=countsHydrate;", WINDOWS_DURABLE_COUNTS_HOOK, "Counts"),
            (b"async function snapshotMergeRows(rows){", WINDOWS_DURABLE_SNAPSHOT_HOOK, "Snapshots"),
            (b"window.igcAuditDebugState=A;", WINDOWS_DURABLE_AUDIT_HOOK, "Audit"),
        )
        for anchor, hook, label in hooks:
            if incoming.count(anchor) != 1:
                raise ValueError("Required Windows recovery adapter anchor is missing or ambiguous: " + label)
            incoming = incoming.replace(anchor, hook.encode("utf-8") + anchor, 1)
        marker = b"</body>"
        position = incoming.rfind(marker)
        if position < 0 or b"igcAutomationActivityPanel" in incoming:
            raise ValueError("The Windows activity panel cannot be inserted safely.")
        incoming = incoming[:position] + (AUTOMATION_ACTIVITY_PANEL + WINDOWS_RECOVERY_PANEL).encode("utf-8") + incoming[position:]
    if window_lease:
        # All installed windows receive the lease, including the diagnostic mode.
        marker = b"</body>"
        position = incoming.rfind(marker)
        if position < 0 or b"igcNativeConnectionStatus" in incoming:
            raise ValueError("The installed window lifecycle adapter cannot be inserted safely.")
        incoming = incoming[:position] + WINDOWS_WINDOW_LEASE_HOOK.encode("utf-8") + incoming[position:]
    expected = hashlib.sha256(incoming).digest()

    def identity(path):
        try:
            return _source_fingerprint(path)
        except FileNotFoundError:
            return None

    def verify_bytes(path):
        observed = _source_fingerprint(path)
        if (observed[2] != len(incoming)
                or hashlib.sha256(path.read_bytes()).digest() != expected
                or _source_fingerprint(path) != observed):
            raise ValueError("Windows interface changed or failed content verification.")
        return observed

    # Retain the original file:// origin. Never replace a page that changed
    # during staging, even if the other writer produced valid HTML.
    previous = identity(destination)
    if previous is not None and previous[2] == len(incoming):
        current_digest = hashlib.sha256(destination.read_bytes()).digest()
        if identity(destination) != previous:
            raise ValueError("Windows interface changed during startup; retry.")
        if current_digest == expected:
            return destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with NamedTemporaryFile(mode="wb", dir=destination.parent,
                                prefix=destination.name + ".", suffix=".new",
                                delete=False) as f:
            temporary = Path(f.name)
            f.write(incoming)
            f.flush()
            os.fsync(f.fileno())
        # A successful flush alone does not prove the actual staged bytes.
        staged = verify_bytes(temporary)
        if identity(destination) != previous or identity(temporary) != staged:
            raise ValueError("Windows interface changed before publication; retry.")
        os.replace(temporary, destination)
        verify_bytes(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return destination


def prepare_installed_workspace_html(source: Path, home: Path, workspace: str, *, developer=False) -> Path:
    """One UI preparation path for real launches, installer smoke and diagnostics.

    The forwarded-window lease is part of the installed controller protocol,
    not an optional smoke-test decoration. Retain the stable file origin.
    """
    return prepare_html(source, ui_document_path(home, workspace, BUNDLED_HTML),
                        automation_activity=not developer, window_lease=True)


def window_collector(home: Path, legacy: Path, workspace: str, *, developer=False) -> Collector:
    """Share the canonical WAL, never the two Windows robot Chrome sessions.

    A new second window may sign in separately, while the primary window keeps
    its exact historical on-disk Instagram browser identity across upgrades.
    This constructor does not open Chrome, sign in or write user files.
    """
    session_root = home if developer else legacy
    data_root = home / "audit-scratch" if developer else legacy / "profile-counts"
    return Collector(data_root, instagram_robot_session_path(session_root, workspace))


def chrome_path() -> Path:
    """Find installed Chrome without downloading anything or guessing an exe path."""
    candidates = [shutil.which("chrome"), shutil.which("chrome.exe")]
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        directory = os.environ.get(env)
        if directory:
            candidates.append(str(Path(directory) / "Google" / "Chrome" / "Application" / "chrome.exe"))
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    raise FileNotFoundError("Install Google Chrome to open Insta Cleaner and use its Instagram robot.")


class ChromeForwardedRendererUnavailable(RuntimeError):
    """Chrome accepted launch but did not connect the renderer."""


class DesktopWindowLease:
    """Keep a forwarded Chrome app window's own token-protected controller alive.

    Chrome may pass --app to an already-running process for the same user-data
    directory and immediately exit zero. The renderer, not that transient
    launcher, is then the evidence of the open window. No account data or
    robot commands are carried by this lease.
    """
    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self.last_seen = None
        self.lock = threading.Lock()

    def heartbeat(self):
        with self.lock:
            self.last_seen = self.clock()

    def remaining(self, ttl=150):
        with self.lock:
            return None if self.last_seen is None else max(0, ttl - (self.clock() - self.last_seen))


def wait_for_chrome_session(process, lease, *, clock=time.monotonic, sleep=time.sleep):
    """Normal Chrome lifetime remains authoritative; handle fast forwarding."""
    started = clock()
    result = process.wait()
    if result != 0 or clock() - started >= 8:
        return result
    deadline = clock() + 30
    while lease.remaining() is None and clock() < deadline:
        sleep(min(1, max(0, deadline - clock())))
    if lease.remaining() is None:
        raise ChromeForwardedRendererUnavailable("Chrome handed off the window but the renderer did not reach its local controller.")
    while (remaining := lease.remaining()) > 0:
        sleep(min(1, remaining))
    return result


WINDOWS_WINDOW_LEASE_HOOK = r"""
<script>
(function(){
 const match=/(?:^|[&#])igc-robot=(\d{2,5})\.([A-Za-z0-9_-]{20,})(?:&|$)/.exec(location.hash);
 if(!match||window.AndroidBridge)return;
 const pane=document.getElementById('page-automations');
 const status=document.createElement('p');
 status.id='igcNativeConnectionStatus';status.className='note';
 status.setAttribute('role','status');status.setAttribute('aria-live','polite');
 status.textContent='Checking installed local controller…';
 if(pane)pane.prepend(status);
 let busy=false;
 async function heartbeat(){
  if(busy)return;
  busy=true;
  const controller=new AbortController();
  const timeout=setTimeout(()=>controller.abort(),5000);
  try{
   const response=await fetch('http://127.0.0.1:'+match[1]+'/api/desktop/heartbeat',{
    headers:{'X-IGC-Bridge-Token':match[2]},cache:'no-store',signal:controller.signal});
   if(!response.ok||(await response.json()).connected!==true)throw Error('Controller refused heartbeat');
   status.textContent='Installed local controller connected.';
  }catch{
   status.textContent='Local controller unreachable. Close this Insta Cleaner window and relaunch from Start. If Chrome asks for local network access, allow only this installed window. No robot action was retried.';
  }finally{clearTimeout(timeout);busy=false;}
 }
 void heartbeat();setInterval(heartbeat,5000);
 document.addEventListener('visibilitychange',()=>{if(!document.hidden)void heartbeat()});
})();
</script>
"""


def chrome_app_args(executable: Path, page: Path, workspace: Path, port: int, token: str, *, developer=False):
    if not (1 <= port <= 65535) or not token:
        raise ValueError("The local bridge has not been initialized.")
    url = page.resolve().as_uri() + "#igc-robot=" + str(port) + "." + token + ("&igc-developer=1" if developer else "")
    return [str(executable), "--no-first-run", "--no-default-browser-check",
            "--disable-background-mode", "--user-data-dir=" + str(workspace),
            "--app=" + url]


def acquire_single_instance(*, developer=False, workspace='primary'):
    """Block duplicate launches of ONE account slot; allow both slots simultaneously."""
    if sys.platform != "win32":
        return None
    import ctypes
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_bool, ctypes.c_wchar_p]
    kernel32.CreateMutexW.restype = ctypes.c_void_p
    kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel32.CloseHandle.restype = ctypes.c_bool
    handle = kernel32.CreateMutexW(None, False, instance_mutex_name(workspace, developer=developer))
    if not handle:
        raise OSError("The Insta Cleaner instance could not be reserved.")
    if ctypes.get_last_error() == 183:
        kernel32.CloseHandle(handle)
        raise RuntimeError("This account window is already open. Choose the other available window at startup.")
    return handle


def release_single_instance(handle):
    if handle is not None and sys.platform == "win32":
        import ctypes
        # HANDLE is pointer-sized, including on 64-bit Windows.
        close = ctypes.WinDLL("kernel32", use_last_error=True).CloseHandle
        close.argtypes = [ctypes.c_void_p]
        close.restype = ctypes.c_bool
        close(handle)


def reserve_other_windows_for_setup(workspace):
    """Use the existing slot admission names, not a second state registry.

    The requesting normal window already owns its slot. Acquire all other
    slots before backup; never close another window or move its data.
    Handles prevent new normal launches until released or host exit.
    """
    if workspace not in ("primary", "secondary"):
        raise ValueError("Invalid requesting Windows workspace.")
    handles = []
    def release():
        while handles:
            release_single_instance(handles.pop())
    try:
        for developer in (False, True):
            for slot in ("primary", "secondary"):
                if not developer and slot == workspace:
                    continue
                handle = acquire_single_instance(developer=developer, workspace=slot)
                if handle is None:
                    raise RuntimeError("Windows slot admission unavailable.")
                handles.append(handle)
    except (OSError, RuntimeError) as exc:
        release()
        raise ValueError("Save your work and close the other InstaCleaner windows before updating. No window was closed automatically.") from exc
    return release


class ChromeProcessExit(RuntimeError):
    """A nonzero Chrome exit is not a successful application lifecycle."""

    def __init__(self, exit_code: int):
        super().__init__("Chrome process returned a nonzero exit code.")
        self.exit_code = exit_code


def startup_error_message(phase: str, error: Exception) -> str:
    """Shareable, local-only failure evidence; never copy paths, tokens or raw exceptions."""
    hints = {
        "package": "Check that the official installer completed.",
        "chooser": "Restart and choose an available account window.",
        "slot_lock": "Use the existing account window or close it before reopening.",
        "workspace_paths": "The account storage paths overlap or cannot be verified. Keep both sessions intact and inspect the startup diagnostic.",
        "prepare_ui": "Check the installation and available disk space.",
        "chrome_discovery": "Check that Google Chrome is installed.",
        "workspace_prepare": "Check that Windows allows access to the app's local storage.",
        "controller": "Restart Insta Cleaner to initialize the local controller.",
        "controller_start": "Restart Insta Cleaner to initialize the local controller.",
        "chrome_launch": "Check that Chrome can open normally.",
        "chrome_session": "Check that Chrome can open normally.",
        "shutdown": "Close the app and restart before opening another account window.",
        "healthcheck": "Check the official installation.",
        "smoke": "Check the installed application.",
    }
    phase = phase if phase in hints else "package"
    allowed = (ChromeProcessExit, ChromeForwardedRendererUnavailable, FileNotFoundError, PermissionError, OSError,
               RuntimeError, ValueError, ImportError)
    kind = next((cls.__name__ for cls in allowed if type(error) is cls), "UnexpectedError")
    details = []
    winerror = getattr(error, "winerror", None)
    if type(winerror) is int and -0x80000000 <= winerror <= 0xffffffff:
        details.append(f"Windows code: 0x{winerror & 0xffffffff:08X}")
    if isinstance(error, ChromeProcessExit):
        details.append(f"Chrome exit code: {error.exit_code}")
    if isinstance(error, ChromeForwardedRendererUnavailable):
        hints[phase] = "Chrome delegated the window but it did not reach the local controller. Close this account window and relaunch from Start; check Chrome local network access if prompted."
    try:
        version = app_version()
        if not isinstance(version, str) or not 0 < len(version) <= 32 or any(
                char not in "0123456789." for char in version):
            version = "unknown"
    except Exception:
        version = "unknown"
    return "\n".join([
        "Insta Cleaner could not start or complete its session.",
        f"Version: {version}", f"Stage: {phase}", f"Error: {kind}", *details,
        "", hints[phase], "Do not clear browser or app data.",
        "If this repeats, copy this dialog (Ctrl+C) and share the diagnostic."
    ])


def alert(message: str) -> None:
    """User-visible startup errors for --windowed Windows binaries."""
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, message, APP_NAME, 0x10)
    else:
        print(message, file=sys.stderr)


def stop_safely(server) -> None:
    """Do not lose a just-clicked action when the application window closes."""
    actions = server.actions
    actions.stop_event.set()
    developer_actions = getattr(server, "dev_action_tests", None)
    developer_probe = getattr(server, "live_probe", None)
    live_relationships = getattr(server, "live_relationships", None)
    if live_relationships is not None:
        live_relationships.stop_event.set()
    if developer_actions is not None:
        developer_actions.stop_event.set()
    if developer_probe is not None:
        developer_probe.stop()
    # Stop/close both independently supervised Chrome contexts before exiting.
    # An identity-only robot cannot leave an untracked background browser.
    dual_lanes = getattr(server, "dual_robot_lanes", None)
    if dual_lanes is not None:
        dual_lanes.shutdown()
    dual_action_workspaces = getattr(server, "dual_action_workspaces", None)
    if dual_action_workspaces is not None:
        dual_action_workspaces.shutdown()
    server.collector.stop()
    jobs = [actions.worker, server.collector.worker]
    if live_relationships is not None:
        jobs.append(live_relationships.worker)
    if developer_actions is not None:
        jobs.append(developer_actions.worker)
    if developer_probe is not None:
        jobs.append(developer_probe.worker)
    for job in jobs:
        if job and job.is_alive():
            job.join(timeout=60)
    server.shutdown()
    server.server_close()


def start_controller(server):
    """Own the bound socket even if Thread construction, not just start, fails."""
    try:
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        return worker
    except Exception:
        # serve_forever never started; shutdown() can deadlock here.
        server.server_close()
        raise


def _diagnostic_get(port, token, *, origin="null", endpoint="/api/status"):
    """Use only a direct, bounded loopback request, never system HTTP proxies."""
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
    try:
        connection.request("GET", endpoint, headers={
            "Origin": origin, "X-IGC-Bridge-Token": token})
        response = connection.getresponse()
        status = response.status
        body = response.read(65537)
        if len(body) > 65536:
            raise ValueError("Unexpected diagnostic response size.")
        value = json.loads(body)
        if not isinstance(value, dict):
            raise ValueError("Unexpected diagnostic response.")
        return status, value
    finally:
        connection.close()


def _diagnostic_isolated_controllers(source):
    """Exercise BOTH native controllers and token fences with disposable data.

    This checks actual loopback transport and UI preparation, not a real
    browser login, native chooser click, Instagram action or physical upgrade.
    No production Collector, updater, account profile, or browser is opened.
    """
    with TemporaryDirectory(prefix="igc-startup-check-") as directory:
        scratch = Path(directory)
        controllers = []
        tokens = []
        try:
            for slot in ("primary", "secondary"):
                root = scratch / slot
                prepare_installed_workspace_html(source, root, slot)
                token = secrets.token_urlsafe(32)
                collector = window_collector(root, root / "legacy", slot)
                server = build_server(collector, token, 0)
                start_controller(server)
                controllers.append(server)
                tokens.append(token)
                if server.server_address[0] != "127.0.0.1":
                    raise RuntimeError("Controller is not loopback-only.")
            if controllers[0].server_port == controllers[1].server_port:
                raise RuntimeError("Independent loopback listeners were not created.")
            for i, server in enumerate(controllers):
                port = server.server_port
                status, data = _diagnostic_get(port, tokens[i])
                if status != 200 or data.get("running") is not False:
                    raise RuntimeError("Idle controller status was not verified.")
                code, actions = _diagnostic_get(port, tokens[i], endpoint="/api/actions/status")
                if code != 200 or actions.get("running") is not False:
                    raise RuntimeError("Idle action controller was not verified.")
                for token, origin in ((tokens[1-i], "null"), ("", "null"),
                                      (tokens[i], "https://invalid.example")):
                    code, _ = _diagnostic_get(port, token, origin=origin)
                    if code != 403:
                        raise RuntimeError("Controller access isolation failed.")
        finally:
            # Even a failure in one cleanup must not strand the other listener.
            cleanup_error = None
            for server in reversed(controllers):
                try:
                    server.shutdown()
                except Exception as error:
                    cleanup_error = cleanup_error or error
                finally:
                    try:
                        server.server_close()
                    except Exception as error:
                        cleanup_error = cleanup_error or error
            if cleanup_error is not None:
                raise cleanup_error


def startup_diagnostics():
    """A copyable, local-only report with allowlisted check names and outcomes."""
    checks = []
    version = "unknown"
    source = None

    def check(label, action):
        try:
            result = action()
            checks.append((label, "PASS"))
            return result
        except Exception as error:
            # No raw exception text, URL, token, path, owner, handle or process
            # command line. A named check is actionable without exposing data.
            allowed = (FileNotFoundError, PermissionError, OSError,
                       RuntimeError, ValueError, ImportError, TimeoutError)
            kind = next((cls.__name__ for cls in allowed if type(error) is cls),
                        "UnexpectedError")
            checks.append((label, "FAIL (" + kind + ")"))
            return None

    def version_check():
        value = app_version()
        if (not isinstance(value, str) or not 0 < len(value) <= 32
                or any(c not in "0123456789." for c in value)):
            raise ValueError("Invalid packaged version.")
        return value

    def source_check():
        path = bundled_html()
        if not path.is_file() or path.stat().st_size < 100_000:
            raise FileNotFoundError("Missing or incomplete packaged UI.")
        return path

    def chrome_check():
        if not chrome_path().is_file():
            raise FileNotFoundError("Chrome executable unavailable.")

    def independent_paths():
        home, legacy = app_home(), Path.home() / ".ig-cleaner-pro"
        validate_workspace_paths(home, legacy, filename=BUNDLED_HTML)

    version = check("Packaged version", version_check) or "unknown"
    source = check("Bundled interface", source_check)
    check("Chrome executable found", chrome_check)
    check("Distinct configured window paths", independent_paths)
    if source is None:
        checks.append(("Disposable two-window controller and access isolation", "SKIPPED"))
    else:
        check("Disposable two-window controller and access isolation",
              lambda: _diagnostic_isolated_controllers(source))
    slots = []
    if sys.platform == "win32":
        for slot, label in (("primary", "Primary window"), ("secondary", "Second window")):
            try:
                state = "open or unavailable" if workspace_is_open(slot) else "available"
            except Exception:
                state = "unknown"
            slots.append(f"{label}: {state}")
    else:
        slots.append("Windows slot availability: not applicable on this platform.")
    ok = all(state == "PASS" for _, state in checks)
    lines = ["Insta Cleaner Pro - startup diagnostics", f"Version: {version}",
             "Result: " + ("PASS (local checks only)" if ok else "CHECK REQUIRED"),
             "", *(label + ": " + state for label, state in checks), "", *slots,
             "", "No Instagram login or browser was opened. No saved session or user journal was read, changed or deleted.",
             "This does not verify actual Chrome window launch, live account identity or a completed upgrade.",
             "Copy this dialog with Ctrl+C if support is needed."]
    return ok, "\n".join(lines)


def show_startup_diagnostics(report, ok):
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, report, APP_NAME, 0x40 if ok else 0x30)
    else:
        print(report)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Insta Cleaner Pro Windows con robot integrado")
    parser.add_argument("--healthcheck", action="store_true")
    parser.add_argument("--diagnose-startup", action="store_true",
                        help="Show local startup diagnostics without accessing account data.")
    parser.add_argument("--diagnostic-quiet", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--developer", action="store_true",
                        help="Launch isolated Developer Edition; diagnostics are read-only by default, with separately consented live action tests.")
    parser.add_argument("--workspace", choices=("primary", "secondary"),
                        help="Choose an isolated window directly; otherwise Windows asks at startup.")
    parser.add_argument("--smoke-startup", action="store_true",
                        help="Initialize the installed UI and local controller without Instagram.")
    parser.add_argument("--smoke-chooser", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    phase = "package"
    try:
        if args.diagnose_startup:
            ok, report = startup_diagnostics()
            if args.diagnostic_quiet:
                print(report)
            else:
                show_startup_diagnostics(report, ok)
            return 0 if ok else 1
        if args.smoke_chooser:
            phase = "chooser"
            for choice, expected in (("primary", "primary"), ("secondary", "secondary"), ("cancel", None)):
                if select_workspace(developer=args.developer, _smoke_choice=choice) != expected:
                    raise RuntimeError("Native account chooser smoke test selected the wrong window.")
            return 0
        source = bundled_html()
        if args.smoke_startup:
            phase = "smoke"
            # Test the REAL installed executable's file:// and local backend
            # startup path. No sign-in, network calls, browser automation, or
            # destructive workspace resets. Used by silent Setup acceptance.
            home = app_home() / "developer-edition" if args.developer else app_home()
            legacy = Path.home() / ".ig-cleaner-pro"
            validate_workspace_paths(home, legacy, developer=args.developer, filename=BUNDLED_HTML)
            page = prepare_installed_workspace_html(source, home, args.workspace or "primary",
                                                    developer=args.developer)
            if page.stat().st_size < 100_000:
                raise RuntimeError("The installed interface is incomplete.")
            browser = chrome_path()
            if not browser.is_file():
                raise FileNotFoundError("Chrome is required for the Windows app.")
            chrome_workspace = chrome_workspace_path(home, args.workspace or "primary")
            chrome_workspace.mkdir(parents=True, exist_ok=True)
            manager = (None if args.developer else
                       WindowsUpdater(app_version(), home, legacy / "profile-counts", workspace=args.workspace or "primary"))
            collector = window_collector(
                home, legacy, args.workspace or "primary", developer=args.developer)
            server = build_server(collector, "installer-smoke-session-token", 0,
                                  updater=manager, developer_mode=args.developer,
                                  audit_root=legacy / "profile-counts")
            try:
                assert server.server_address[0] == "127.0.0.1"
            finally:
                server.server_close()
            # Also exercise the new diagnostic path from the actual installed
            # binary; its controllers use disposable scratch roots only.
            ok, report = startup_diagnostics()
            print(report)
            if not ok:
                raise RuntimeError("Installed startup diagnostics failed.")
            print("PASS: installed UI origin, Chrome, workspace and loopback server.")
            return 0
        if args.healthcheck:
            phase = "healthcheck"
            if not source.is_file() or source.stat().st_size < 100_000:
                raise RuntimeError("The executable is missing the Desktop interface.")
            from playwright.sync_api import sync_playwright
            with sync_playwright() as playwright:
                if not playwright.chromium:
                    raise RuntimeError("The Chrome controller was not packaged with this app.")
            if not app_version():
                raise RuntimeError("The governed native release metadata is missing.")
            server = build_server(Collector(app_home() / "robot-data", app_home() / "instagram-browser"),
                                  "healthcheck-token")
            server.server_close()
            print("PASS: UI embebida, controlador Playwright y servidor local disponibles.")
            return 0

        phase = "chooser"
        workspace = args.workspace or (select_workspace(developer=args.developer) if sys.platform == "win32" else "primary")
        if workspace is None:
            return 0  # Explicit Cancel; do not start backend, browser or robot.
        phase = "slot_lock"
        mutex = acquire_single_instance(developer=args.developer, workspace=workspace)
        try:
            phase = "workspace_paths"
            home = app_home() / "developer-edition" if args.developer else app_home()
            legacy = Path.home() / ".ig-cleaner-pro"
            validate_workspace_paths(home, legacy, developer=args.developer, filename=BUNDLED_HTML)
            phase = "prepare_ui"
            page = prepare_installed_workspace_html(source, home, workspace,
                                                    developer=args.developer)
            phase = "chrome_discovery"
            browser = chrome_path()
            phase = "workspace_prepare"
            chrome_workspace = chrome_workspace_path(home, workspace)
            chrome_workspace.mkdir(parents=True, exist_ok=True)
            # Keep the primary Windows robot session unchanged across upgrades;
            # each secondary-window robot has a separate Chrome login root.
            # Canonical owner/account-scoped action results remain shared.
            phase = "controller"
            collector = window_collector(
                home, legacy, workspace, developer=args.developer)
            token = secrets.token_urlsafe(32)
            updater = (None if args.developer else
                       WindowsUpdater(app_version(), home, legacy / "profile-counts", workspace=workspace,
                                      reserve_install_windows=lambda: reserve_other_windows_for_setup(workspace)))
            window_lease = DesktopWindowLease()
            server = build_server(
                collector, token, 0, updater=updater,
                developer_mode=args.developer, audit_root=legacy / "profile-counts",
                desktop_heartbeat=window_lease.heartbeat)
            phase = "controller_start"
            worker = start_controller(server)
            try:
                # Update discovery is optional and may fail (offline Windows,
                # blocked thread creation, denied updater cache). It must not
                # strand the local action controller or prevent app startup.
                if updater is not None:
                    try:
                        updater.check()
                    except Exception as error:
                        print("Insta Cleaner: update check unavailable (" +
                              type(error).__name__ + "); launching installed version.",
                              file=sys.stderr)
                phase = "chrome_launch"
                chrome = subprocess.Popen(chrome_app_args(
                    browser, page, chrome_workspace, server.server_port, token,
                    developer=args.developer))
                phase = "chrome_session"
                exit_code = wait_for_chrome_session(chrome, window_lease)
                if exit_code != 0:
                    raise ChromeProcessExit(exit_code)
                phase = "shutdown"
            finally:
                # Protect update discovery, process spawn and window lifecycle.
                # Even when Chrome cannot start, stop both robot lanes and
                # release the loopback listener before freeing the slot mutex.
                stop_safely(server)
            return 0
        finally:
            release_single_instance(mutex)
    except Exception as exc:
        alert(startup_error_message(phase, exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
