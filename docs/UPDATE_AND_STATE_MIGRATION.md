## 2026-12-30 — Focus history compatibility (source candidate; stable remains v120.97)

The guarded sparse v4 candidate keeps the owner/account-scoped key and losslessly decodes v2/v3/plain; v120.97 refuses the guarded representation rather than creating fake profile identities. Full manual backups export ordinary decoded history. Before returning to an older executable/HTML, export a full backup, stop automations, close other app windows, then use **Preparar historial para versión anterior** in the Backup section. Only a verified v3 conversion is success; if quota rejects it, leave the newer version and all history intact. Close the newer version before opening the previous one. The previous native Windows recovery decoder may refuse v4 recovery documents; after successful conversion, capture a new compatible generation. Do not delete data, clear cache, or promise that a larger v3 fits a full browser. The source candidate does not constitute a published upgrade/downgrade validation. See [capacity audit](audits/2026-12-30-focus-storage-capacity.md).

## Granada 25-nov-2026 — v120.83 FINAL publicada: reparación de arranque

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), exact tagged source `23a4759b0aae444e876f54017050f59a252720e3`, [publicador #45568444602](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45568444602) **4/4 SUCCESS**, nueve activos SHA-256. Instalador Windows y selector nativo instalado (dos botones y Cancel), actualización y conservación de datos, render visual y Android firmado en emulador aprobados. [Recibo](docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md). #416 aceptación física pendiente; #413 desarrollo independiente excluido. Ruta P0 **58% (7/12)**; v120.84 reservada sin autorización. No RC/beta.

---

## Granada v120.82 FINAL publicada — 24-nov-2026

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.82), exact tagged source `84b84e7a5dec057a869b72fe149dfde3f037cf00`, [publicador #45358286199](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45358286199) **4/4 SUCCESS**, 9 activos con SHA-256, Windows Setup instalado/iniciado/desinstalado, Android firmado instalado/iniciado en emulador y capturas Home/About verificadas. [Recibo](docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md). #409/#410/#411 incluidos. #413 y #414 son desarrollo posterior independiente; no incluidos. Avance **58% (7/12)**, aceptación física sigue pendiente #371/#377/#360/#164/#172. Autorización única consumida; v120.83 reservada no autorizada. No RC ni beta.

---

## v120.82 — FINAL release requested (24-Nov-2026)

Owner explicitly authorized official stable distribution for subsequent physical testing. Source #409, #410 and #411 integrated; #411 6/6 exact-head SUCCESS. Latest published remains v120.81 until governed publisher succeeds. All exact-source installer, signed APK, rendered UI and checksum gates remain mandatory. P0 58% (7/12), five real-account/device milestones pending. No RC, beta or Developer publication.

- [#409](https://github.com/michels-lab/IG-Cleaner-Pro/pull/409): account-bound cloud DELETE and export, preserve local history on registry refresh.
- [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410): reject hidden/offscreen/transparent identity controls.
- [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411): independent Automations batch status and 8-second local journal deadline, partial/unknown counts and retry.

---

# IG Cleaner Pro — Update, Distribution & State Migration Contract

**Published stable: [v120.96](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.96). Next reserved version: v120.97 (not published).** The built-in Windows updater checks the published GitHub stable channel without installing anything automatically; downloading and launching the verified Setup both require explicit owner action. This document reports the published channel, not the candidate asset names in the distribution manifest.

This document defines the safe update path for Desktop/local-Web and Android. It is an engineering contract, not a claim that every delivery channel is already production-ready.

## Distribution

### Desktop / local-Web
The **primary Desktop release artifact is the standalone HTML** declared in `release/distribution-manifest.json`: `IG-Cleaner-Pro-Desktop-v{version}.html` (currently v120.96 in official published releases; next v120.97 reserved but NOT published). Download and open it directly: the original application icon, author portrait and Michel's Lab logo are embedded as data URIs, so no extraction or additional assets folder is needed. The ZIP (`IG-Cleaner-Pro-Desktop-v{version}.zip`) remains an **optional full package** containing the HTML entrypoint and original independent assets. Both belong on the same GitHub release beside the signed Android APK and must be listed in `SHA256SUMS.txt`. A Desktop update must never require uploading the user's Instagram export or browser state.

Before any update that changes persistent state, the user must be able to export a full backup from Vault. Replacing the HTML file must preserve the browser origin when state continuity is expected; opening the app from a different origin, path, or browser profile can create a separate local-storage context.

### Android
GitHub Releases distribute the signed stable Android APK directly; read the current stable version from `release/distribution-manifest.json` (currently v120.96 in official published releases; next v120.97 reserved but NOT published). Google Play distribution is separate and requires target-device/update-path validation; publication on GitHub is not Google Play publication.

Publishing is explicit. CI/build success by itself does not authorize a release. Michel validates the official installed published release rather than branch or Actions preview artifacts. A branch merge alone is not a publication.

## Browser state schema

Current state schema: 1.

The current app persists state in two places:
- localStorage for review/protection/configuration/focus/history metadata;
- IndexedDB database ig_cleaner_pro_history, version 1, for relationship snapshots.

Existing localStorage keys are treated as stable public storage identifiers. Renaming or deleting a key is a schema migration and requires a migration function plus regression evidence.

## Migration rules

A future schema change must:
1. read the previous schema without deleting it first;
2. create a backup/export-compatible representation before destructive conversion;
3. migrate idempotently — rerunning migration must not duplicate or erase data;
4. preserve review/protected/snoozed/history semantics;
5. preserve active Focus batch recovery when possible;
6. preserve IndexedDB snapshots or explicitly convert them;
7. record the new schema number in release/distribution-manifest.json;
8. add or extend CI checks and fixture evidence;
9. document rollback behavior in PROJECT_LOG.md.

If migration cannot be performed safely, the update must stop and instruct the user to export/import a full backup rather than silently resetting local state.

## CI gate

Repository CI validates:
- Desktop HTML JavaScript syntax;
- required Review / Followers / Mutuals / Pending workflows;
- full-document JSON parsing contract;
- stable browser-state identifiers and backup controls;
- absence of duplicate static DOM IDs;
- sanitized ZIP fixture structure;
- Android debug compilation and embedded Workspace packaging;
- distribution manifest/release policy.

Device-only behavior (OTP persistence, Android to Desktop round trip, Downloads export, production signing and Play updates) remains a separate real-device gate.


## Privacy reference

See `docs/PRIVACY.md` for the current local-first boundary, synchronized-data scope, retention/deletion limitations and backup expectations.

## Windows recovery generations — #448 candidate

Installed Windows Vault extends the existing updater backup: normalized review/protected/pending/history ledgers only, captured from scoped browser storage to LocalAppData app home / recovery / slot / hashed scope. Three validated generations per scope, SHA-256 envelope, exclusive staging, flush/readback and retention after verification. Empty or missing populated ledgers, stale revision, malformed data and credential keys rejected. Legacy supported only while signed out because its original keys are not owner-scoped. Verified named profiles use existing owner/account scope and the Windows slot mutex; not an independent identity provider. Preview/export and explicit restore only into absent/empty or identical ledgers; conflicting newer state preserved. No browser cookies, auth/session/config keys, raw ZIP, runnable Focus batches or IndexedDB snapshots. Polling at 10 seconds plus manual save/visibility check is best-effort, not synchronous commit. Restore uses verified readback and best-effort rollback; full transactional recovery, imported file restore, IndexedDB coverage, Focus batch recovery and packaged cleanup/reinstall acceptance remain pending. The updater archives only validated generation files and blocks if evidence is corrupt. No automatic external action or cloud upload. Same-drive recovery does not protect against removal of the whole app directory.

Automatic rotation now also refuses a nonempty reduction in saved protected/review/history identities, including legitimate removals until explicit reconciliation. Restore rechecks the verified generation revision and scope after the asynchronous preview and before local writes. Added bridge token/origin/slot and UI capture/export/restore/conflict/quota/A-B-A fixture coverage. No claim of transactional browser restore or installed acceptance.

Continuation: Windows-only verified JSON inspection/adoption (strict duplicate-key/schema/digest/account checks; conflicting native generation blocks); preserve Focus raw cohort as export-only evidence after existing codec validation, never restore the runnable key; capture loaded verified audit history via existing scoped audit API and merge using its transaction/conflict checks. Audit is append-only for recovery rotation. LocalStorage rollback remains best-effort and audit + localStorage are not a single transaction. Named profile scope also checks current owner fingerprint. Full durable read/installed recovery and additional IndexedDB snapshot/count history remain pending.

Native restore intent is atomically staged, scoped to exact generation and preserved across process restart. Capture and updater archive block while a restore is pending; explicit resume or abandon intent (not data deletion). UI submits readback of ordinary ledgers and audit IDs before native completion. A crash can leave partial browser state, so this is recoverable retry rather than a cross-store ACID transaction. Durable audit read uses the existing audit closure/serialized IndexedDB read plus validated fallback, injected only into the native Windows runtime; no Android source changes. A same-account login fingerprint drift blocks scope. Added intent failure/restart/abandon/update/receipt regressions.

Real Chromium acceptance added to Windows CI: exact prepared native artifact plus actual token-protected loopback, seed protected/review/audit/Focus evidence in synthetic context, reopen with fresh browser storage, preview/restore, verify audit and local ledgers, no runnable Focus restore. Blocks non-local requests. Bounded recovery requests, duplicate outer JSON keys rejected, compatible export/import size budget; lost final response preserves verified local writes instead of undoing a possibly completed restore. Actual packaged Windows/cache-cleanup acceptance remains pending.

Windows relationship snapshot IndexedDB support: native-only hook performs complete transactional read, verifies fallback provenance, rejects duplicate/contradictory identities, and restores only missing snapshots through the existing store. Capture refuses loss/change of historical relationship evidence; completion receipt includes restored snapshot IDs. No active list import or raw ZIP, no Android changes. Existing 8 MiB normalized-payload limit may block very large histories; no partial silent capture. Actual real-browser test extended to snapshot round trip and navigation wait; Profile Counts measurement IndexedDB is still not covered.

Profile Counts native-only recovery now includes normalized latest and dated measurement evidence from existing IndexedDB stores and legacy fallback, with scope and duplicate checks, no stale or failed latest downgrade, append-only history protection and restore readback receipt. Restore adds missing records only, rejects conflicts, and keeps the durable intent across databases. The 8 MiB aggregate cap still applies; large-account capacity requires separate bounded generation/chunk design and validation. Real Chromium fixture includes Profile Counts round-trip; no Instagram calls.

### Bounded large-account Windows recovery follow-up

The schema-1 generation format and digests remain unchanged. The normalized canonical value budget increases from 8 to 32 MiB; compact document allowance is 64 KiB above that, and the local JSON transport allows two escaped documents' worth plus bounded framing. No unlimited account size, browser quota increase, compression, raw export upload or cross-store ACID claim. Auto capture uses a verified compact status (digest, archived Focus, counts presence) rather than repeatedly sending the entire previous generation. Explicit preview remains the full verified document. Compact JSON export avoids artificial pretty-print expansion; previous schema-1 files are still readable. The bridge bounds reads, rejects ambiguous framing and allows one recovery request at a time per native slot. Scope/automation fences run between each awaited store restore; the durable intent remains pending on interruption. Actual prior-version installer migration and owner physical acceptance remain pending.

The Windows installer CI now pins the published v120.83 Setup by SHA-256 (12647b29a8d9f44e6233e661d919916f04df57b5016e15704f463b132353f5a2), starts both actual installed entrypoints, seeds separate synthetic Chrome localStorage review/protection and audit IndexedDB evidence, reopens each to prove persistence, upgrades in place to the candidate binary, then checks both origins after candidate startup, reinstall and uninstall. Browser routes block non-local requests; no real accounts or browser resets. Because the candidate still carries v120.83 metadata, this proves a published-artifact-to-candidate migration, not a higher-version stable publication. Exact CI pending.

### Durable restore receipt hardening

Before the first restore write, read every targeted durable ledger and reject same-identity content conflicts. Revalidate account generation and automation guard after each await. After merges, read actual target rows again and send full matching audit/snapshot/Counts records, excluding unrelated existing identities. Native completion verifies exact content in addition to identifiers; a merge success flag or IDs alone cannot clear the persisted intent. No cross-store ACID or independent native IndexedDB attestation: this remains scoped browser-reported evidence. Original snapshot date and monotonic reimport date/count are protected against stale rotation; valid reimports remain allowed. Imported noncanonical audit evidence may fail exact readback and retains the intent rather than claiming success.

### Historical generation inventory and export

The existing three-generation Windows recovery directory now exposes an explicit, read-only per-account/slot inventory. Every named generation is revalidated for checksum, identity and bounded schema before it is listed as verified or exported. Unreadable entries remain visible and untouched; a selected corrupt/rotated generation never falls back silently. Historical export cannot adopt, replace, or restore browser state and does not change the latest restore selection. Existing interrupted intent is preserved. UI checks workspace generation before and after awaiting inventory/export; no automatic download, external upload or history rotation is triggered by listing/export. Exact CI pending.

### Rolling action history and measurement provenance

Rotation now checks changed rolling action logs against the actual 500-event newest-first codec: retained identities and complete row evidence must match, truncation is allowed only for a full canonical newer window, and stale or reordered histories cannot displace the previous native generation. Legacy unchanged logs remain readable. Latest successful Profile Counts recovery rows must agree with their dated history on source and approximation as well as identity/counts. No external actions or replay are enabled. Real Chromium fixture exports an older native generation while preserving latest browser data; exact CI required.


### Blocked interrupted restore reentry

A valid persisted restore intent whose exact generation is absent, unreadable, or displaced by a newer valid generation returns an explicit blocked status with no restorable document. Capture, import, begin and finish remain fenced; no automatic substitution. Vault can list/export other verified generations and, with stopped automation and explicit confirmation, abandon the exact intent without touching recovery files or browser state. Malformed intent bytes remain fail-closed and are not given an abandon identity. The actual intent read is capped at 4097 bytes, and the 32-file inventory bound now applies consistently to preview/capture/export. Automatic Vault polling clears stale preview/history selections and backoff when the account epoch changes; never apply a late result or keep a previous account's preview blocking another account's capture. Negative native/UI tests and a real Chromium missing-generation scenario are required on the exact candidate. No active Focus replay or Instagram account operations.


### Detached current-evidence export for conflict reconciliation

Windows Vault can now explicitly export current, scoped, normalized browser ledgers and actual durable audit/snapshot/Profile Counts records into the existing checksummed schema without consulting, adopting or rotating native generations. This preserves a separate portable file when local data conflicts with the saved copy, a generation is corrupt, or an intent is pending. The selected saved preview remains unchanged; the UI reports byte-level matching/current-only/saved-only/different ledger counts, not a merge recommendation. Export never borrows archived Focus from another document; actual active Focus is archived only and never replayed. The same guarded durable collection is used for capture and detached export, checking ordinary bytes, account epoch, active cohort and available cache fingerprints across reads; late/different native receipts cannot trigger download. No new store or cloud upload, no cross-store ACID claim. Detached export uses the same token/origin, schema, size and credential exclusions; exponent-overflow nonfinite numbers are rejected. Existing invalid files are not rewritten. Native, JavaScript and real Chromium conflict fixtures require exact CI.


### Read-only record-level recovery comparison

Vault can compare current durable browser evidence against the explicitly selected native saved generation (latest preview or selected verified historical generation). The authenticated existing recovery bridge revalidates the exact digest and scope; it does not substitute another generation. Profile sets, review/snooze metadata, pending rows, decoded profile history, action/audit records, snapshots and Profile Counts latest/history are compared by their actual identities and complete normalized row bytes rather than serialized ledger ordering. Invalid/duplicate identity shapes are visibly unrecognized, archived Focus remains opaque. Missing ledger and missing record are distinguished; neither establishes an intentional deletion or an Instagram relationship. Up to eight validated example usernames per difference, no arbitrary record bodies or audit IDs displayed. Scope/epoch/read fences and bounded, validated report receipts prevent stale account results. No write, capture, adoption, merge, restoration or automatic action. Native, bridge, UI and real Chromium negative fixtures require exact CI.


### Independently recover durable history without replacing current decisions

The existing Windows Vault now offers explicit scope selection for audit history, relationship snapshots, or Profile Counts independently of full missing-ledger restore. It never writes ordinary review/protection/pending/Focus ledgers in independent modes, and other durable stores are not read or merged as restore targets. An incompatible record in the chosen store still blocks preflight. A persisted schema-2 intent fixes the exact native generation and restore mode; a restart can resume only that mode, or explicitly abandon it without deleting evidence. Existing schema-1 full intents remain readable. Native completion verifies only the chosen store's complete actual browser-reported readback and rejects ordinary values or alternate mode on independent completion. The browser guards ordinary bytes and active Focus, account epoch and stopped automation, verifies begin/finish receipts, and does not roll back a possibly completed operation. No automatic restore, review completion, relationship operation, or Focus replay. Close preview explicitly releases the automatic capture pause; pending intents cannot be closed this way. Native, UI and actual Chromium fixtures cover independent audit recovery despite unrelated conflict. No new store or cross-store ACID claim.

The real Chromium acceptance fixture explicitly exercises all three independent restore choices, including audit/snapshots with conflicting unrelated Profile Counts and ordinary protection, and Counts with absent audit/snapshots. The chosen store alone may be restored; no other ledger can be silently activated or replaced.

### Restore lifecycle revision (Windows, candidate #460)

The existing scoped `restore-intent.json` now retains a schema-3 idle marker after completion/abandonment. Each new lifecycle and terminal transition rotates a 256-bit revision. Preview/capture-status/inspect-import expose the current revision; begin, finish, abandon and import adoption require the exact observed revision. A same-generation/mode restart is not the same attempt. A lost begin or terminal receipt requires a new preview; a stale client is never silently granted a replacement revision. Schema-1/2 active intents remain readable; an explicit fresh revision-bound resume migrates them without touching generations. Verified idle markers are included in update restore points; active or malformed state still blocks updates. Do not delete this state file or downgrade the runtime: older code treats the marker as an invalid/pending intent. This is a single-slot protocol under the existing launcher mutex, not a cross-process database transaction, proof against external filesystem rollback, or physical Instagram acceptance. No saved generation is deleted by terminal actions, and Focus is never restarted.

The renderer rechecks compact native intent status after begin and before each subsequent durable store or final readback. A stale/uncertain attempt cannot advance to another store or roll back browser rows that may belong to its successor. An already in-flight IndexedDB transaction is not forcibly canceled; this is not cross-store atomicity. The previous verified generation remains available.

### Selective ordinary ledger recovery (Windows)

Four fixed projections reuse existing verified generations and schema-3 revision: Protected only; Review decisions and protection (protected, done, review metadata all present); Pending review evidence (opened and review metadata both present); Profile history (plain/v2/v3 codecs). Protection alone cannot enable review decisions. Opened is not inferred as reviewed. Missing companions, empty evidence or conflicting nonempty target bytes fail closed before intent; no merge/union or inferred confirmations. Finish requires exactly selected serialized readback. Historical-only modes still write no ordinary keys. Selective ordinary modes exclude old pending requests, Seen cycles, snoozes, all unrelated stores and Focus. Full restore unchanged; external files full-only. Guard unrelated ordinary bytes and Focus around awaits and after target writes, no rollback on uncertain successor. No cross-store atomicity or actual Instagram acceptance.

### Full recovery concurrency parity (candidate)

Full mode now uses the same type-aware empty-ledger preflight as selective modes, including valid empty compact profile history. The existing exact-scope guard also compares ordinary serialized values and active Focus across every awaited durable store in full mode. Concurrent drift stops subsequent writes and retains the native intent; no automatic rollback over a competing writer. This is not a cross-store transaction; already committed data may remain. Negative fixture covers wrong-type empty values and full-mode drift during audit restore. Exact CI required.

An explicit resume of an already active schema-3 intent now rotates the revision as well. A renderer that observed the preceding revision cannot subsequently begin, finish, abandon, or roll back that attempt. Both a new begin and an explicit resume require a changed revision receipt; a lost response requires fresh preview. Previously an active same-mode begin could grant the same revision to two renderers. Tests cover all eight restore modes plus Chromium stale client and full-mode real audit commit/drift. This is still not cancellation of an already in-flight IndexedDB transaction.

## December 18 — verified pre-update backup admission

The shared Windows installer test now downloads the pinned v120.84 artifact from the distribution manifest, checks its SHA-256, and runs the real installed migration in both preview CI and the final publisher. The native update receipt binds source inventory, independent digests, metadata and final archive identity; invalid or changed evidence blocks Setup without deleting originals. This is not physical owner acceptance.
