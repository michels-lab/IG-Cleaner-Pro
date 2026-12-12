## 2026-12-12 — Granada final checkpoint: Windows startup convergence and Chrome admission

**58% → 58% (7/12 P0).** No new source merge or release; stable FINAL v120.83; v120.84 explicit hold retained. Owner review post-release. No real Instagram action or data reset.
- [#487](https://github.com/michels-lab/IG-Cleaner-Pro/pull/487) successor [9905483](https://github.com/michels-lab/IG-Cleaner-Pro/commit/9905483b19d6b6f011998f3697e992453c4a5e9c) repairs the Windows regression at its source: initial cancelled run [49013463768](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463768), job 150757984151, actually contained two failing startup subtests followed by a modal-blocked launcher test until timeout. Old fake HTML lacks mandatory Vault anchors; use the real canonical Desktop source for launcher, startup fault and disposable-controller diagnostic tests. Stub only the optional updater and alert boundary in the launcher test, isolate user home, assert real hooks present, add 12 negative combinations (three missing/duplicate anchors × both slots) proving no launch, controller, updater, data overwrite or slot leak. Production fail-closed gate unchanged. Exact successor: 1/6 workflows SUCCESS at checkpoint; [Insta Cleaner integrated Windows app preview 49023686358](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686358): in_progress; [Profile Counts feature tests 49023686319](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686319): in_progress; [Desktop rendered UI 49023686316](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686316): success; [Android Developer Edition runtime 49023686313](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686313): queued; [IG Cleaner Pro CI 49023686339](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686339): queued; [Android About rendered UI 49023686314](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023686314): in_progress.
- [#489](https://github.com/michels-lab/IG-Cleaner-Pro/pull/489) initial dd748cd: 8/8 isolated helper checks; four new tests passed hosted Profile Counts. Windows [49022784638](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784638) exposed old lexical short-path assertion (RUNNER~1 vs runneradmin); compare canonical physical paths, preserve junction rejection and all existing safety behavior in [6b01cb8](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6b01cb83c75fc03b1d92a5e84067e36feac11452). Exact successor 4/5 workflows SUCCESS at checkpoint; [Profile Counts feature tests 49023229550](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023229550): success; [Insta Cleaner integrated Windows app preview 49023229600](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023229600): in_progress; [Android About rendered UI 49023229542](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023229542): success; [IG Cleaner Pro CI 49023229540](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023229540): success; [Desktop rendered UI 49023229534](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49023229534): success. No claim of full Windows acceptance or protection against concurrent malicious local filesystem mutation.
- Previous master receipt [#257](https://github.com/michels-lab/Michel-Software-Standards/pull/257) reconciled current base and passed both canonical jobs [49023149849](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/49023149849); verified merged master [ada451f](https://github.com/michels-lab/Michel-Software-Standards/commit/ada451f23c5ea5766ca48ab0d8295764dec9d9ba). Successor evidence requires updated receipt. Do not count old head CI as current. Converge #487/#489 in order with exact combined validation; no duplicate source PR.

---

## 2026-12-12 — Granada: Chrome profile directory admission and import convergence

**58% → 58% (7/12 P0).** Windows first. Official FINAL v120.83 (9 assets); explicit v120.84 hold retained. Owner review POST-RELEASE. No real Instagram actions or acceptance.
- [#487](https://github.com/michels-lab/IG-Cleaner-Pro/pull/487) exact [070e174](https://github.com/michels-lab/IG-Cleaner-Pro/commit/070e1748bca3d9ba970dba6c8cbafa662d47b878) now has 5/6 workflows SUCCESS: CI 49013463863, Desktop 49013463828, Profile Counts 49013463712, Android About 49013463805, existing Android compatibility 49013463725. [Windows 49013463768](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463768) original job 150757984151 cancelled after 19 successful steps before packaging; single-job retry accepted, attempt 2 job 150787218834 in progress at checkpoint. Do not merge until installed artifact QA passes. Main delta from PR base only reports and governance.
- Independent [#489](https://github.com/michels-lab/IG-Cleaner-Pro/pull/489), head [dd748cd](https://github.com/michels-lab/IG-Cleaner-Pro/commit/dd748cdbe4827206b6e3348f4cc5fc93c864ba0c): shared source boundary for existing ActionChromeProfiles and DualChromeSessions rejects redirected roots/account directories (including NTFS reparse points), regular files and resolution changes. Supervised pair is admitted atomically before owner/lane publication; manual launch and read-only worker recheck directories, configured action workspaces revalidate before launch/manual Review; non-object saved bindings fail closed. Five files +169/-13; no new storage, no login migration or actions, no active local adversary/TOCTOU guarantee. Local DNS prevented clone; isolated Python source-function check (copied exact helper) passed 8/8 scenarios, including actual POSIX symlink, dangling link, cycle, root/file conflicts and valid/absent paths; not full Windows/Chromium QA. Hosted [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784638), [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784612), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784572), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784590), [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49022784661) pending at checkpoint. Existing #377/#164 remain open, no source merge or new release in this block.
- MASTER_SYNC_BLOCKED until canonical master receipt checks and merge. Previous [master #257](https://github.com/michels-lab/Michel-Software-Standards/pull/257) head 274d6a2 passed run 49013708335, but master base advanced (reports only); reconcile one row over current master and regenerate canonical table; do not reuse old green. No administrative hold on product development.

---

## 2026-12-12 — Granada continuation: exact regression integration

**58% → 58% (7/12 P0).** #488 postmerge [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012042504) now SUCCESS. Android About exact merged-source run 49012042470 failed twice for focus-missing; intermediate combined #487 [3bb1e82 Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088965) SUCCESS, not substituted for successor validation. The latter candidate's [main CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088938/job/150756793276) FAILED because old extracted test fixtures referenced removed snapshotFollowersComplete and omitted snapshotHasObservation; no merge on red. [070e174](https://github.com/michels-lab/IG-Cleaner-Pro/commit/070e1748bca3d9ba970dba6c8cbafa662d47b878) updates the existing cloud-list-snapshot-freshness test harness to extract the actual new coverage functions and verifies all prior ledger/ABA/collision/drilldown tests plus verified-empty persistence, per-list coverage identity, rejected unknown drilldown and valid positive drilldown. Direct execution of extracted production functions with the real existing test harness in V8: **82 ledger + 16 comparison = 98 directed assertions PASS**, in addition to 15 earlier focused assertions. This is not the complete Node/browser/Windows suite. Final exact hosted status at checkpoint: Android Developer Edition runtime: in_progress; Insta Cleaner integrated Windows app preview: in_progress; Profile Counts feature tests: in_progress; Android About rendered UI: in_progress; Desktop rendered UI: in_progress; IG Cleaner Pro CI: in_progress. [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463725) · [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463768) · [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463712) · [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463805) · [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463828) · [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013463863). #487 remains open; no new release, owner review post-release and explicit hold preserved. Previous main repo receipt #257 failed stale canonical dashboard; new receipt must regenerate current table from current JSON before publishing. MASTER_SYNC_BLOCKED until canonical checks and merge verified.

---

## 2026-12-12 — Granada: native Vault integration and original ZIP-to-snapshot evidence authority

**58% → 58% (7/12 P0).** Windows first; official FINAL v120.83, 9 assets; v120.84 explicitly held. Owner physical/visual review remains POST-RELEASE per master 2026-12-12; no physical acceptance or real Instagram actions.
- [#488](https://github.com/michels-lab/IG-Cleaner-Pro/pull/488) merged [225998c](https://github.com/michels-lab/IG-Cleaner-Pro/commit/225998cb251a5207b4a628ce787cf1ee29cc2e46) after exact [d86ee4b](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d86ee4bf19998bebcd7ff5c8482290d60e7514cf) **4/4 workflows SUCCESS**. [Installed Windows job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458092/job/150744811826) confirms **84/84 updater tests PASS**, including snapshot ingress and legacy byte preservation. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458145), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458180) and [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458120) also passed. Base delta before merge was reports only. Postmerge exact CI/Desktop/File Steward green; [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012042504) in progress. [Android About postmerge](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012042470) failed twice: actual Home focus absent in all 12 attempts, zero compositor captures; initial job 150753391340 and retry 150755182557. Build/installation succeeded, but no rendered UI acceptance. No third blind retry and no gate weakening.
- [#487](https://github.com/michels-lab/IG-Cleaner-Pro/pull/487) original head 15a69df had five successful workflows and installed Windows still running; no merge on incomplete CI. Reproduced real original Desktop JS: partial HTML absent follower wrongly produced confirmed loss/new non-followback and delta survived account switch. [5199314](https://github.com/michels-lab/IG-Cleaner-Pro/commit/5199314181ce2f3cca12228c80230e3761632554) combines integrated Vault and original import branch with checked Git ancestry; same scope/generation/list references/current evidence required, durable CAS baseline, per-list comparability, unknown not zero, stale card click blocked, counters derived from arrays. 8 isolated direct-source V8 assertions PASS. Exact intermediate [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012544625), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012544593), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49012544607) SUCCESS; superseded by final source, not reused as final QA.
- [3bb1e82](https://github.com/michels-lab/IG-Cleaner-Pro/commit/3bb1e827e7f6f7e759611ec84c5934a4311a2c6c) carries the exact successful ZIP receipt through persistent snapshots, rejects same-account list/evidence replacement and ABA, records complete empty observations, flags retained lists, rejects explicitly foreign legacy baselines, gates historical profile-list cards by per-list coverage. Native Vault validates new listCoverage shape and immutability while retaining legacy bytes. 7 additional direct-source V8 assertions PASS (15 total), not full Node or packaged validation; existing suites extended with negative and positive cases. Final exact hosted status at receipt: Insta Cleaner integrated Windows app preview: in_progress; Android About rendered UI: in_progress; Android Developer Edition runtime: in_progress; Profile Counts feature tests: success; IG Cleaner Pro CI: failure; Desktop rendered UI: success. [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088936) · [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088965) · [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088932) · [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088937) · [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088938) · [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49013088929). No merge of #487 until all applicable exact gates green.
- Local clone DNS cannot resolve github.com; authenticated connector and canonical hosted Actions used. Pending #448/#371/#360/#416 and five physical owner milestones. MASTER_SYNC_BLOCKED at checkpoint: prior master [#257](https://github.com/michels-lab/Michel-Software-Standards/pull/257) exact 145dbf5 failed dashboard validation [49009919973](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/49009919973) because another product's rendered row differed from JSON on the stale receipt; reconcile only InstaCleaner row over current main and regenerate canonical table from exact current JSON. No release or Android functional development.

---

## 2026-12-12 — Granada: native snapshot admission and legacy recovery continuity

**58% → 58% (7/12 P0).** Windows first. Latest official FINAL v120.83, 9 assets; v120.84 held. No real Instagram operations or physical acceptance.
- [#487](https://github.com/michels-lab/IG-Cleaner-Pro/pull/487) exact `15a69df7abade548e2fa62d0eeb2b7d4378ad0bb`: 5/6 workflows SUCCESS ([CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051970), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051971), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051943), [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051930), [existing Android compatibility](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051933)); [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051975) in progress, its actual offline Chromium native Vault regression step SUCCESS, installer still pending. Base delta only reports/governance. No merge yet.
- Independent [#488](https://github.com/michels-lab/IG-Cleaner-Pro/pull/488), [25019a1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/25019a17d507372441c304e738bf140673c33dc9) and [d86ee4b](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d86ee4bf19998bebcd7ff5c8482290d60e7514cf): native Windows Vault uses its existing shared admission boundary for new/changed snapshot dates, reimport count, relation timestamp ranges and optional counters proven against arrays. Python accepted dates rejected by Chromium; legacy invalid lastImportedAt also prevented unrelated rotation. Unchanged legacy rows remain readable/exportable and byte-identical; no data migration, deletion, or separate storage. Two new suite tests exercise capture, portable export/inspect, rejected rotations, valid reimport and legacy preservation. Isolated local reproduction of extracted validator functions: 16 invalid shapes accepted before/rejected after, unchanged legacy and valid reimport PASS; not full module or hosted CI. Local clone blocked by DNS; hosted exact [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458145), [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458092), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458180), [Android About compatibility](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49009458120) pending/in progress. No merge until required green and combined current source verification.
- Remaining: #448/#371/#360, physical #416 and five acceptance gates. Browser snapshot rendering still must derive displayed counts from stored arrays, not optional metadata, and legacy ZIP delta needs a current account/coverage receipt; defer changes to shared HTML until #487 integration to avoid overlap. No release. MASTER_SYNC_BLOCKED at this checkpoint: canonical receipt [#257](https://github.com/michels-lab/Michel-Software-Standards/pull/257) exact prior head `73f0e88aacd5e5dfd661b7d93d65a47cc7c8cac7` passed governance but base moved to `90a968a3c65cbf3a5d9c0b7617af73c3011e7ff5` (other product). Reconcile only this row on current base, rerun canonical checks; do not overwrite other apps.

---

## 2026-12-12 — Granada: transactional relationship imports, history coverage and required Vault adapters

**58% → 58% (7/12 P0).** Windows first. v120.83 latest official stable, 9 assets. v120.84 held; owner review post-release pending; no real Instagram action.
- [#486](https://github.com/michels-lab/IG-Cleaner-Pro/pull/486) exact `f0a4bd9e22da7ad0b99a036e0debd9b268627c61` **4/4 workflows, 6/6 jobs SUCCESS** including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147035). Merged [1e4530c](https://github.com/michels-lab/IG-Cleaner-Pro/commit/1e4530c78785e92df613b5a11b61ff2762aa28b8); base delta reports only. Postmerge [File Steward - tracked-tree audit: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49005709703); [Desktop rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49005709748); [IG Cleaner Pro CI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49005709722); [Android About rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49005709710); [Insta Cleaner integrated Windows app preview: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49005709692).
- [#487](https://github.com/michels-lab/IG-Cleaner-Pro/pull/487) [f5aeb60](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f5aeb608cf891a1be5c51386eacf8f8750535fb3): manual Following/Followers parser used to publish each list separately across awaited reads and overwrite globals after A→B→A. Reproduced actual source in V8 on both entrypoints, old failed to preserve refs, new preserved both. Frozen source files, generation and original list refs; staged diagnostic records and shared strict canonical per-shard admission; manual/ZIP exclusion; coverage evaluated from frozen inputs before rendering. ZIP returns explicit outcome, preserves coverage for Pending-only, treats Following-only as incomplete, prevents historical save from failed/unrelated/foreign receipts. Historical migration and manual internal snapshot save fenced to original scope.
- First exact [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171234/job/150734173612) SUCCESS, logs confirm Node regressions for both HTML, second-file failure, ABA, input replacement, interlock, strict shards and historical receipt. [Windows actual Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171208/job/150734173179) FAILED: `window.igcWindowsMergeSnapshots is not a function`. Root cause: launcher optional string injection anchored to first statements of refactored migrate(). [ba07596](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ba07596462f3ca1d9c3bd156bb4e0b5697c06d17) anchors on owning snapshot ledger API and requires all three adapter anchors exactly once before touching existing HTML; missing/duplicate anchors preserve prior bytes; adds real-source refactor and negative tests. No earlier PASS substituted. Initial workflows: [Desktop rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171199); [Insta Cleaner integrated Windows app preview: failure](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171208); [IG Cleaner Pro CI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171234); [Profile Counts feature tests: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171209); [Android About rendered UI: cancelled](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171227); [Android Developer Edition runtime: cancelled](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49006171201).
- [15a69df](https://github.com/michels-lab/IG-Cleaner-Pro/commit/15a69df7abade548e2fa62d0eeb2b7d4378ad0bb): canonical relationship identities share strict existing profile identity resolver; rejects conflicting parent/child/URL, malformed children, display-only metadata. Only canonical JSON or proven HTML coverage receives scoped receipt. Historical comparison uses exact list refs, scope/generation, previous snapshot and coverage; unknown loss displayed separately (not zero), removed from historical selection/priority; old Followers file read fenced; snapshot export records current coverage and preserves legacy provenance. Directed V8 assertions **36 PASS** (including predecessor partial comparison false loss) across both entrypoints, not Node/browser/packaged QA. Exact final CI: [IG Cleaner Pro CI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051970); [Profile Counts feature tests: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051971); [Insta Cleaner integrated Windows app preview: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051975); [Android About rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051930); [Desktop rendered UI: pending](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051943); [Android Developer Edition runtime: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/49007051933). No merge of #487 on pending/red.
- Remaining #448/#371/#360/#416 and other real acceptance milestones; no new verified milestone. Main Repo receipt pending canonical validation; next step exact #487 source/installed runtime QA, recheck current base and merge only if green.

- Final checkpoint: **MASTER_SYNC_BLOCKED** — [canonical receipt #257](https://github.com/michels-lab/Michel-Software-Standards/pull/257), exact head `73f0e88aacd5e5dfd661b7d93d65a47cc7c8cac7`, [governance CI](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/49007369621) queued. Candidate #487 final six workflows remain queued/pending; do not merge on intermediate test evidence. Re-entry: verify both exact heads and current bases; legacy Desktop ZIP delta consumers still need full account/coverage provenance review.

---

## 2026-12-12 — Granada: HTML review authority integrated; native recovery evidence validation

**58% → 58% (7/12 P0).** Windows first. Stable v120.83 remains latest (9 assets); v120.84 held. Owner review is post-release; no physical acceptance asserted. No real Instagram operations.
- [#485](https://github.com/michels-lab/IG-Cleaner-Pro/pull/485) integrated at [9b0b038](https://github.com/michels-lab/IG-Cleaner-Pro/commit/9b0b038f220b53b5bfcb5872e61a8baa55e70870). Exact candidate `0e618df78533b71d73618d9de4291f48e557fb40`: 6/6 workflows, 9/9 jobs SUCCESS including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48996740308/job/150703640073); base delta contained reports only. Frozen review authority and conservative HTML absence evidence now on main. Postmerge: [IG Cleaner Pro CI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997982519); [Desktop rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997982419); [File Steward - tracked-tree audit: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997982376); [Insta Cleaner integrated Windows app preview: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997982410); [Android About rendered UI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997982428).
- [#486](https://github.com/michels-lab/IG-Cleaner-Pro/pull/486), source [3b22590](https://github.com/michels-lab/IG-Cleaner-Pro/commit/3b225909b53d9b71c04a57635c77a76d68cf8494): one shared native ingress for decoded plain/v2/v3 profile history validates records, embedded identity, counters, timestamps and event shape for capture, portable export and import; old unchanged records remain readable. Exact canonical JSON bytes prevent Python boolean/numeric equality from bypassing immutable manual review, Pending archives, action and profile history, and snapshot coverage. Three regression tests cover 19 invalid entry shapes across three codecs, valid migrations, legacy bytes and five ledger mutations. No new store, deletion or schema change.
- First exact source [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48997932399/job/150707490045) SUCCESS: 82/82 Windows updater tests, including all three new tests (not the final combined SHA). Reconciled with integrated #485 as [f0a4bd9](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f0a4bd9e22da7ad0b99a036e0debd9b268627c61); all 577 expected blob entries checked against main + two changed source/test blobs. Exact combined checks: [Desktop rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147111); [Android About rendered UI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147058); [Insta Cleaner integrated Windows app preview: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147035); [IG Cleaner Pro CI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147016). Do not merge until applicable checks green; compare current main delta again.
- Local clone unavailable: DNS could not resolve github.com; used existing hosted Actions via authenticated connector. #448/#371/#360 remain open; no new physical milestone or release. Master receipt not yet confirmed; reconcile current central row through canonical two-report receipt PR.

- Final checkpoint: exact combined [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147016/job/150708163248) confirms 82/82 updater tests PASS, all three new regressions included. Combined hosted status: [Android About rendered UI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147058); [Desktop rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147111); [IG Cleaner Pro CI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147016); [Insta Cleaner integrated Windows app preview: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48998147035). Central receipt [#252](https://github.com/michels-lab/Michel-Software-Standards/pull/252) passed both canonical checks [48998439239](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48998439239), merged and verified in master main [97ae306](https://github.com/michels-lab/Michel-Software-Standards/commit/97ae306a1022b0a5e48ebd48d876caa9ef3cfa96). Progress unchanged at 58%; no release or owner acceptance. Reentry: exact #486 CI, compare base delta and integrate only when all applicable checks pass.

---

## 2026-12-12 — Granada: unified manual review and link-request durability

**58% → 58% (7/12 P0).** Windows first; v120.83 confirmed latest official stable (9 assets); v120.84 explicitly held. Owner physical acceptance remains post-release and unverified. Existing [#484](https://github.com/michels-lab/IG-Cleaner-Pro/pull/484) continued, no parallel PR. Starting source `65c420f` failed [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443224/job/150569004758) because the old atomic regression omitted the new real receipt/confirmation dependency. No merge on red.
- [953f024](https://github.com/michels-lab/IG-Cleaner-Pro/commit/953f0249d2507869fa278843f0b3bd870978289e) and [549270d](https://github.com/michels-lab/IG-Cleaner-Pro/commit/549270dff68f8b24f2a03b43ddf334f18225eccb): restore the old 30-profile regression with real scoped receipt/history functions, second- and third-key quota rollback, denied reads, and UI/sync/counter assertions. Intermediate exact hosted [IG Cleaner Pro CI SUCCESS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48992472013); superseded by later source.
- [7dc0b78](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7dc0b786caf06488c5dbbc0d6b6c65474711da85): individual review checkbox and explicit unmark use the same existing review/history verified transaction. Failed writes restore checkbox; absent rows refused; bulk unmark preserves stale/opposite-direction review evidence.
- [560648f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/560648f81a5113fb3def7f3c5433ecaf38d8b582): shared Desktop and standalone manual selection admission replaces divergent HTML path. Normal requests exclude handled, protected, snoozed, active Focus, known self and strict-view unknown/mutual rows; explicit recheck requires confirmation; revalidate generation/selection/evidence after prompt. One atomic chronological request journal before navigation, no false assertion of physical tab open.
- [d29eb31](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d29eb31c2a3bfa9a720cdc6a9c261ecad9f7007b) and [6668062](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6668062c1064611ed068edeafe14e1126602b611): same durable journal for explicit receipt reopen, refuse stale/invalid/own targets, distinguish link requests from physical tab opening and review in dialogue. No actual Instagram actions or local account data.
- Candidate `d29eb31` adapted V8 fixtures: 140 assertion calls for receipt/checkbox/unmark/reopen across both HTML, 41 for directed 30-profile storage transaction, 78 for directed manual request eligibility/atomicity, **259 total** (includes harness assertions; not Node/Chromium or full suite). Final `6668062` only changes Desktop dialog wording; final exact hosted checks at checkpoint: [Android Developer Edition runtime: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065540); [Android About rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065502); [Profile Counts feature tests: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065499); [Desktop rendered UI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065521); [IG Cleaner Pro CI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065485); [Insta Cleaner integrated Windows app preview: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48993065497). Do not count earlier CI as final or claim merge; verify #484 head/base and all required checks before integration.
- MASTER_SYNC_BLOCKED: current master `f70bfd83693d23b5b1fb154014acb206b7685b3d` retains foreign master report URL in FoamLens primary evidence (not this product's authority to edit); canonical receipt workflow dispatch unavailable in connector, local Git DNS unavailable. Reconcile only this product row after canonical master validator accepts base and permitted receipt workflow is executed. Pending #448/#416/#371/#377/#360/#164/#172; physical owner acceptance remains unverified. Source and reports stay independent of administrative sync.

---

## 2026-12-12 — Granada: manual review receipts, Pending identity admission, chronological Undo

**58% → 58% (7/12 P0).** Windows first. Stable v120.83 remains published; v120.84 held. No physical owner acceptance or live Instagram actions.
- [#483](https://github.com/michels-lab/IG-Cleaner-Pro/pull/483) exact e0e2876: 6/6 workflows SUCCESS; merged [46f83333](https://github.com/michels-lab/IG-Cleaner-Pro/commit/46f83333aeed63f068c08f2966676469f349e1de) after confirming base delta only reports. Postmerge at checkpoint: [Insta Cleaner integrated Windows app preview: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48953645749); [File Steward - tracked-tree audit: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48953645792); [Desktop rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48953645753); [Android About rendered UI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48953645795); [IG Cleaner Pro CI: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48953645772). Main advanced to 31f5f014c716d59bbcfa071947dd7be9ac870cb5 via File Steward reports only.
- [#484](https://github.com/michels-lab/IG-Cleaner-Pro/pull/484) source [cdd8900](https://github.com/michels-lab/IG-Cleaner-Pro/commit/cdd8900d25db34ac016388128b298c572cd86298): manual popup freezes owner/profile generation, mode and current relation evidence. Undo restores exact earlier decisions instead of deleting prior reviews, rejects newer decisions and foreign workspace, retryable on failed ledger write. Predecessor reproduced ABA reopen; 44 adapted V8 fixture assertions passed.
- [b41aded](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b41adedd7cf7db1a9908563e5dfd9ae56e003eeb): shared Pending native identity resolution and completeness validation reject conflicting username/URL, duplicate translated label identity, non-profile path/host, unproven JSON wrapper; manual legacy string_list_data parity with ZIP. Predecessor accepted conflicting identity; 24 directed V8 parser assertions passed. Full manual/ZIP regressions added to existing tests.
- [65c420f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/65c420f4625055649f292395bfaa5231a510179c): manual review and Undo use existing verified ledger transaction including per-profile chronological events; history failure compensates review/done writes, Undo retains historic review event and appends undo evidence. Predecessor fixture had no history; 70 adapted V8 assertions passed. Synthetic DOM/storage and codec fixtures, not full Node/Chromium or live accounts. Undo receipt is intentionally in memory; no durable Undo after restart, no cross-tab ACID promise. Three commits, six files, 404 additions/189 deletions.
- Exact #484 CI at checkpoint: [IG Cleaner Pro CI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443224); [Desktop rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443284); [Insta Cleaner integrated Windows app preview: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443232); [Profile Counts feature tests: success](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443222); [Android Developer Edition runtime: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443208); [Android About rendered UI: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48954443215). Do not merge on superseded runs; verify exact SHA and base. #448/#416 plus #371/#377/#360/#164/#172 remain open. MASTER_SYNC_BLOCKED: master main 719139ccd7d4f2e6c3037b75e33d7d353de95bbf still contains foreign evidence in FoamLens row (master report link in primary evidence); [governance failure](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48946137594). Reconcile this product row only after authorized master correction/validation, no bypass.

---

## 2026-12-12 — Granada: Windows Setup and Vault transaction admission

**58% → 58% (7/12 P0).** Windows first. Stable v120.83 (nine published assets); v120.84 held.
- [#482](https://github.com/michels-lab/IG-Cleaner-Pro/pull/482) exact e0550529: 6/6 workflows, 9/9 jobs; merged a2b87bca; postmerge 5/5 SUCCESS including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48950539015).
- [#483](https://github.com/michels-lab/IG-Cleaner-Pro/pull/483), three source commits: 4399c7d shares recovery/Setup gate, flushes verified backup, adds loopback and disk denial regressions; 9b15fde verifies current Vault before install and preserves failure messages, 12 directed V8 candidate checks and two reproduced old failures using synthetic DOM/controller; [e0e2876](https://github.com/michels-lab/IG-Cleaner-Pro/commit/e0e2876ed7d156974eb8df2f2348811272454358) reserves existing other native slot mutexes across Setup host lifetime, releases on failure/exit, adds lifecycle and native mutex tests. No new store or automatic closure.
- Exact candidate CI at checkpoint: [IG Cleaner Pro CI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580602); [Android About rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580666); [Android Developer Edition runtime: pending](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580570); [Desktop rendered UI: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580571); [Insta Cleaner integrated Windows app preview: queued](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580577); [Profile Counts feature tests: in_progress](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48951580601). Not merged; do not treat older candidate CI as exact. No physical user acceptance, no live account actions. Native local checkout unavailable (DNS); hosted CI required. Slot reservation does not survive host termination or guarantee external/manual installer behavior; selected scope preflight does not prove all unsaved browser state or cross-store atomicity.
- Next: exact candidate tests, address failures, integrate only on required green gates. #448/#416 and five physical P0 gates remain. MASTER_SYNC_BLOCKED: [master #245 governance](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48946137594) rejects owning-repo evidence for unrelated FoamLens. Reconcile only this project row when master validation allows, no bypass.

---

## 2026-12-12 — Granada: Counts merge, renderer command authority and history page admission

**58% → 58% (7/12 P0).** Windows first. [v120.83 stable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) (9 assets), v120.84 held. No new release, no live Instagram actions or physical acceptance.
- [#481](https://github.com/michels-lab/IG-Cleaner-Pro/pull/481) integrated [299a9bfa](https://github.com/michels-lab/IG-Cleaner-Pro/commit/299a9bfa277ba57fcff3285617b37d2f6911c17c) after exact 5a6bbceddd5f5b83dafcfb2fe5499984b791e3b2 **6/6 workflows, 9/9 jobs SUCCESS**, including [installed Windows and Chromium Vault](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547896), [real Desktop render](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547857), [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547868). Base delta only reports. Prior #479 [postmerge Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041485) now SUCCESS, 4/5 postmerge; prior Android compositor failure not retrospectively erased. #481 exact postmerge [Insta Cleaner integrated Windows app preview 48945440613](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945440613) in_progress/pending; [File Steward - tracked-tree audit 48945440621](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945440621) completed/success; [Desktop rendered UI 48945440659](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945440659) completed/success; [IG Cleaner Pro CI 48945440556](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945440556) completed/success; [Android About rendered UI 48945440563](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945440563) completed/success.
- [#482](https://github.com/michels-lab/IG-Cleaner-Pro/pull/482), [31b901d](https://github.com/michels-lab/IG-Cleaner-Pro/commit/31b901d1f2e18210bd7d3411610c2fe5466c5d87): actual predecessor JS with V8 local controller mocks reproduced a stale /auto submission after A-B-A while status was outstanding (negative assertion 114). Shared scoped bridge checks before native requests and after responses; fixes status/init/append/auto, Start, Load, Continue, config, history. Three delayed queue boundaries and explicit fresh request fixture; 304 adapted assertions PASS. Does not cancel requests already dispatched or change native authentication/pacing.
- [162ff4b8](https://github.com/michels-lab/IG-Cleaner-Pro/commit/162ff4b8f867e1abc956a1451a0ec4fe90167132): predecessor failed late CSV error status assertion 37; fixes scoped import/export/history/refresh/startup error reporting, prevents stale invalidation of renewed same-key cache. 307 adapted assertions PASS. Added real file Chromium/localhost staged acknowledgment regression with synthetic generation renewal and verified fresh restaging, not actual account switching. Prior exact 162ff4b8 Counts workflow [48945792306](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945792306) SUCCESS; superseded head other gates canceled/pending, no transfer of evidence.
- [7078e6b8](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7078e6b8f7c77bd2e73085889355fe0bfe0b009c): history page cursor used to be checked after persistence, allowed jumps and missing explicit terminal marker. Predecessor failed assertion 312, now reject invalid cursor before page writes, advance by physical rows including legacy unknown; contiguous short page fixture. **334/334 adapted V8 assertions PASS** (mock DOM/localStorage/controller, not Node/Chromium). Prior valid pages remain durable if subsequent page rejected; no cross-page atomicity claim. Current exact [Android Developer Edition runtime 48945949211](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949211) in_progress/pending; [Desktop rendered UI 48945949228](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949228) in_progress/pending; [Android About rendered UI 48945949243](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949243) in_progress/pending; [Insta Cleaner integrated Windows app preview 48945949249](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949249) in_progress/pending; [IG Cleaner Pro CI 48945949270](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949270) in_progress/pending; [Profile Counts feature tests 48945949215](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48945949215) completed/success. No merge yet.
- Central [#245](https://github.com/michels-lab/Michel-Software-Standards/pull/245) exact 86dd60f8 [48943778894](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48943778894) failed the unrelated FoamLens owning-repo evidence validator again. MASTER_SYNC_BLOCKED until valid central receipt; no foreign row edit or weakened validator. Analyst docs listing returned no matching direct log; no separate analyst execution claimed.
- Reentry: Finish exact #481 postmerge installed Windows and #482 exact current CI including real Chromium staged acknowledgment fixture before integration. #448/#416 and five physical P0 gates remain. No real account actions.

## 2026-12-12 — Granada: lossless Counts integration and latest evidence arbitration

**58% → 58% (7/12 P0).** Windows first. [v120.83 stable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) (9 assets), v120.84 held. No live account actions or physical acceptance.
- [#479](https://github.com/michels-lab/IG-Cleaner-Pro/pull/479) integrated in [beca0c79](https://github.com/michels-lab/IG-Cleaner-Pro/commit/beca0c79ee4ca4dbb235a20b52ea3115f70ccac9) after exact a5b7ae675f94bc32594212c306d4f264acfbc134 **6/6 workflows, 9/9 jobs SUCCESS**. Windows installer [48941233848](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233848), desktop render [48941233744](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233744), Android About [48941233765](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233765), core/RLS, Counts and compatibility passed. Base advanced only in reports; no implementation overlap. Includes legacy archive preservation, equal-copy recovery, scoped metrics, no duplicate archive writes, canonical Vault restore and timestamp parity.
- Exact postmerge [Insta Cleaner integrated Windows app preview 48943041485](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041485) in_progress/pending; [File Steward - tracked-tree audit 48943041518](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041518) completed/success; [Desktop rendered UI 48943041445](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041445) completed/success; [IG Cleaner Pro CI 48943041523](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041523) completed/success; [Android About rendered UI 48943041470](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041470) completed/failure. Android job [150532322172](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943041470/job/150532322172) failed `AboutRenderTest.screenshot`: no distinct focused Home pixels after 12 loop iterations; 17 instrumentation tests, 1 failure. No failure artifact uploaded. Root cause not established (focus/frame callback/pixel criteria remain distinct); no weakened gate or repeated blind retry.
- [#481](https://github.com/michels-lab/IG-Cleaner-Pro/pull/481) root cause: both CSV and bridge ingress selected latest by arrival order when equally ranked timestamps contradicted, silently appending another dated row. V8 production source on predecessor reproduced mutation; shared arbiter now rejects ambiguous winning evidence before archive or latest writes, while a strictly preferred observation can resolve a lower-ranked tie without erasing dated evidence. Both orders and current-latest conflict fixtures, bridge fixtures, plus actual Chromium/IndexedDB regression (not yet certified). Initial candidate had bridge arbiter declaration in the wrong scope; corrected in 756172e91001a30c77e11f40d6b51dfa4137b54a. Adapted full UI suite **269 assertions PASS** using V8 and DOM/storage/localhost mocks on corrected source; not native Node/Chromium. Candidate 5a6bbceddd5f5b83dafcfb2fe5499984b791e3b2 adds browser fixture only. Exact [Insta Cleaner integrated Windows app preview 48943547896](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547896) queued/pending; [Profile Counts feature tests 48943547866](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547866) queued/pending; [IG Cleaner Pro CI 48943547877](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547877) queued/pending; [Desktop rendered UI 48943547857](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547857) queued/pending; [Android About rendered UI 48943547868](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547868) in_progress/pending; [Android Developer Edition runtime 48943547873](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48943547873) queued/pending. Not merged, no release.
- Central synchronization: existing master [#245](https://github.com/michels-lab/Michel-Software-Standards/pull/245) previously failed unrelated FoamLens evidence validation; update only IG Cleaner row and preserve other projects. MASTER_SYNC_BLOCKED until central main receipt verified.
- Reentry: Finish #479 postmerge Windows and diagnose intermittent Android focused Home compositor failure without weakening QA. Verify exact #481 CI, including installed Windows and real IndexedDB, before merge. #448/#416 and five physical gates remain.

**Closing checkpoint:** exact #479 a5b7ae6 3/6 workflows SUCCESS; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233757) successful; remaining exact Windows/UI/Android/core checks retain their live states. Additional extracted production historyPersist mock transaction exercised two committed distinct inserts, duplicate and fallback-only zero inserts, conflicting evidence rejected, aborted transaction rejected with two durable rows unchanged. Not native IndexedDB execution. **MASTER_SYNC_BLOCKED**: [master #245](https://github.com/michels-lab/Michel-Software-Standards/pull/245) exact 9870244 [governance run](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48941422343) failed with `Evidence must contain real owning-repo links: michels-lab/FoamLens` after 39 structural regressions passed. Child evidence preserved in b45b6f0e53f8e5fb14d74cb01c5a5a1be9422fe5; no unrelated row changes or validator bypass. Reenter against a valid current master, reconcile only IG Cleaner row; no product release or development hold from central bookkeeping. #479 exact candidate is not merged; GitHub currently reports mergeable=false, recheck and reconcile current main without losing source once gates pass.

## 2026-12-11 — Granada: archive idempotency, scoped metrics and legacy equality recovery

**58% → 58% (7/12 P0).** Windows first. v120.83 stable (9 assets), v120.84 held; no live Instagram actions, release or physical acceptance.
- #480 integrated source [57421aa](https://github.com/michels-lab/IG-Cleaner-Pro/commit/57421aa18c3f64d5364483423afa613242c5441e) now independently verified 5/5 postmerge SUCCESS including [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939296759) and [Android visual](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939296790). #479 prior b2d587a six action_required/zero jobs; new substantive candidate CI admitted without weakening workflows.
- [6060916](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6060916568f1bbc5efc6cd9ad634ddc6734871dd): reproduced foreign workspace retaining Verified: 1 and 100% progress; now clears all eight fields, progress, controls and stale authentication advice, rejects delayed A-B-A error UI. Repeated history sync previously wrote fallback and triggered one native backup hint; now zero writes/hints and reports 0 newly archived. Actual new archive insert count comes from successful IDB transaction or verified fallback, distinct ingress archives successful prior and incoming independently of latest advancement. Existing tests extended; predecessor core and Profile Counts CI SUCCESS, not final candidate evidence.
- [a6b931e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/a6b931e98fc6f5de6434d4128192222cd611f274): identical primary and legacy successful observation did not prove dated history; reproduced missing archive (0), fixed one archived, no latest rewrite, repeat exactly one archive and one recovery hint. Real Chromium negative regression added. Earlier [Desktop job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941013605/job/150525733847) failed installing browser runtime (Microsoft apt HTTP 403, before app launch); no QA gate altered.
- [a5b7ae6](https://github.com/michels-lab/IG-Cleaner-Pro/commit/a5b7ae675f94bc32594212c306d4f264acfbc134): negative regression reproduced two fallback archive reads on unchanged periodic results; fixed zero, preserves explicit history sync and legacy recovery without scanning history every poll. Final exact source adapted V8 UI fixture 248 assertions SUCCESS; mock DOM/storage/localhost, not native Node/Chromium. JS source parsed. Actual real Chromium fixture added but execution not yet certified. No cross-database atomicity or account acceptance claim.
- [#479](https://github.com/michels-lab/IG-Cleaner-Pro/pull/479) exact candidate a5b7ae675f94bc32594212c306d4f264acfbc134, 0/6 SUCCESS at checkpoint: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233762) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233745) queued/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233848) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233744) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233765) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48941233757) in_progress/pending. Local Git DNS unavailable; hosted checks used. No merge until exact CI and current-base reconciliation. Finish #479 exact-head CI including real Chromium archive regressions and installed Windows, reconcile main and merge only with all gates green; #448/#416 and five physical P0 gates remain.
- Central synchronization follows on current master, preserving other project rows.

**Central receipt verified:** [master #241](https://github.com/michels-lab/Michel-Software-Standards/pull/241) merged at [1f97317](https://github.com/michels-lab/Michel-Software-Standards/commit/1f97317821680d3fc668af9fc84db56e727d204c); exact [governance validation](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48939901886) successful. Seven other project rows preserved. The earlier MASTER_SYNC_BLOCKED checkpoint is resolved; #479 product CI and release hold remain.

## 2026-12-11 — Granada: Focus merged, lossless reverse migration and exact combined candidate

**58% → 58% (7/12 P0).** Windows first, v120.83 stable (9 assets verified), v120.84 held. No live Instagram action, release or physical acceptance.
- [#480](https://github.com/michels-lab/IG-Cleaner-Pro/pull/480) merged [57421aa](https://github.com/michels-lab/IG-Cleaner-Pro/commit/57421aa18c3f64d5364483423afa613242c5441e); exact a77aace3 6/6 workflows, 9/9 jobs successful, including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931100487). Developer signing lint dependency download failed HTTP 429; targeted same-source retry [48931099887](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931099887) succeeded. Main push CI observed separately, not asserted fully green.
- [#479](https://github.com/michels-lab/IG-Cleaner-Pro/pull/479): [68c928e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/68c928e8721902d57496952fd917d5660ee9f045) repairs hydration that omitted older successful legacy evidence when primary was newer; extracted actual function with V8 storage mocks reproduced 0 archived vs 2 after fix, latest 92 retained vs older 81, no latest write; forward and duplicate cases checked. Native Python timestamp validation aligned with browser grammar, including fractional precision and offset minute range. Added Chromium reverse migration/reload and native timestamp regression tests; parsed JS, demonstrated Python permissiveness locally; hosted execution still required. Existing stores and account boundaries retained; no cross-DB atomicity claim.
- Reconciled #479 with merged Focus: only shared path was desktop HTML; verified counts script isolated, used main surrounding source, verified all 576 tree entries against expected overlay. [b2d587a](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b2d587ace86902a87ecb68363c9e89cc5a5baed9) normal two-parent commit, no force. PR mergeable but exact six workflows `action_required`, zero jobs each: [48939415796](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415796), [48939415888](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415888), [48939415846](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415846), [48939415808](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415808), [48939415853](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415853), [48939415829](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48939415829). No combined green claim or merge. Earlier exact #479 95e2db7d had 5/6 green including Windows; Android About twice failed focused Home compositor pixel evidence ([job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271132/job/150487728518)), cause not established. Local clone DNS unavailable, used GitHub connector and hosted CI. Approval/dispatch capability unavailable in connector; no bypass.
- Next: Restore authorized execution for #479 exact candidate CI; verify real Chromium/Vault/installed Windows and Android About without weakening gates. #448/#416 and five physical P0 gates remain; v120.84 held. Central receipt reconciliation in existing master #241; not yet synchronized to main (MASTER_SYNC_BLOCKED until verified).

## 2026-12-11 — Granada: durable Focus session and prepared-preview authority

**58% → 58% (7/12 P0).** Windows first; v120.83 remains stable, v120.84 held. No live Instagram action, release or physical acceptance.
- [#479](https://github.com/michels-lab/IG-Cleaner-Pro/pull/479), exact head 95e2db7d: 5/6 workflows successful including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271240). [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271132) failed, including same-source retry [150487728518](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271132/job/150487728518): no distinct focused Home pixels after 12 compositor captures. Root cause not established; no weakened gate or merge.
- [#480](https://github.com/michels-lab/IG-Cleaner-Pro/pull/480): [08137c11](https://github.com/michels-lab/IG-Cleaner-Pro/commit/08137c1112386e16c7b65c8a732a27ebeeaf4ff2) enforces exact persisted cohort identity and decision-bearing fields before review/unconfirmed/snooze, replaces via verified cancellation, makes delete-only explicit and scoped, preserves past attempt/review evidence. Both HTML sources. Old source reproduced mismatch; four adapted V8 fixture bodies 3923 assertions passed. [51d2bbc6](https://github.com/michels-lab/IG-Cleaner-Pro/commit/51d2bbc63304e2ce54015bf1dc2740559c03af0b) establishes durable scoped prepared Focus reads and verified commits, binds edit/discard/open to displayed receipt, removes cloud write-back and duplicate editor authority, preserves corrupt bytes. Three adapted fixtures 150 assertions passed, including Pending Double Check decoder fixture repair. Exact second head 5/6 workflows successful; [Windows failed](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48930507711/job/150491347864) at pending-focus-reimport.test.cjs:78 because fixture regenerated timestamp on return to A. [a77aace3](https://github.com/michels-lab/IG-Cleaner-Pro/commit/a77aace3ba07cc81189726269f75a943131111da) binds editor to the actually rendered receipt and separates same-import A-B-A from changed-timestamp import; 37 adapted assertions passed, exact hosted CI pending. V8 adapters are not actual Node/Windows tests.
- Latest exact head runs at checkpoint: [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931100487) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931100228) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931100206) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931099935) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931099886) in_progress; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48931099887) in_progress.
- Remaining: Finish exact #480 Windows/CI; diagnose #479 Android compositor failure without weakening tests; merge only green candidates with reconciled source; retain five physical acceptance gates and release hold. MASTER_SYNC_BLOCKED until central #241 governance passes. No percentage credit for candidate or synthetic acceptance.

## 2026-12-11 — Granada: lossless Profile Counts migration and native recovery convergence

**58% → 58% (7/12 P0).** Windows first. v120.83 stable verified via Releases (9 assets); v120.84 held. No live account actions, Android feature development or release.
- [#478](https://github.com/michels-lab/IG-Cleaner-Pro/pull/478) integrated [75507df2](https://github.com/michels-lab/IG-Cleaner-Pro/commit/75507df2614813adb2ed92eb6024c8808b762773), exact candidate 46f2721e 6/6 workflows and 9/9 checks SUCCESS including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167127/job/150473772484). Base delta only five progress/log files. Postmerge 5/5 SUCCESS: [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48926282028) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48926282055) success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48926281998) success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48926282050) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48926282085) success. #477 postmerge 5/5 SUCCESS.
- [#479](https://github.com/michels-lab/IG-Cleaner-Pro/pull/479) [e1167e9e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/e1167e9e1f8f81f3b9b3e46f8acfc5e3017d82c4): exact predecessor hydration reproduced primary-only successful measurement overwritten (81→92, zero archived); new migration preserved both dated observations before scoped CAS. Strict legacy identity/bytes, no destructive migration; unknown provenance explicitly legacy_unspecified rather than browser-confirmed. Native restore shares serial ingress, append-only history and primary CAS, checks original fallback and exact existing primary, avoids fallback-only duplicate history. 203 adapted V8 assertions, real Chromium migration and Vault regressions added.
- [7641de7d](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7641de7d5c4b9f04a129b6585d775a7813d30229): one measurement validator for ingress/history/native Vault, calendar/timezone validation, explicit source when absent, last successful measurement preferred over later failed attempt in UI and Python rotation guard, no contradictory same-ID provenance hidden by timeline/export. Native restoration renders raw verified projection rather than migrating unrelated legacy as side effect. Malformed unexpected dated bridge page rejected before writes. 213 adapted V8 assertions, Python regression added (hosted exact run required).
- [95e2db7d](https://github.com/michels-lab/IG-Cleaner-Pro/commit/95e2db7d6bdb81b08128356806ecdd91086ff002): exact prior native reader accepted stale primary across a history read (one read); repaired version rereads and rejects changed primary (two reads), verified via deterministic V8 adapter; real Chromium concurrent transaction regression added. Preserve microsecond time order; explicitly flagged invalid_evidence rows remain in native archive while verified subset syncs with PARTIAL status. Unexpected malformed page still rejected. Final adapted V8 suite 221 assertions SUCCESS. Separate databases not crash-atomic; primary stability check cannot prove atomic history snapshot; fallback localStorage is not cross-process CAS. Historical rows already stored with ambiguous/contradictory provenance or unsupported date can block strict recovery; no silent rewrite or deletion. Local git clone blocked by DNS; hosted exact gates required. First source 3/6 workflows success and Android cancelled on newer revision; not evidence for final SHA.
- #479 exact workflows: [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271240) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271228) success; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271140) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271132) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271179) success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48927271143) success. Reentry: #479 exact CI, real Chromium migration/Vault and installed Windows, reconcile current main before merge; #448/#416 and five physical P0 gates remain; v120.84 held. No physical acceptance. MASTER_SYNC_BLOCKED: existing [master #241](https://github.com/michels-lab/Michel-Software-Standards/pull/241) head bd6db19ded39f53c2ef12d695403259ac8df2755 has non-owning Michel's Life Releases evidence and derived dashboard drift; reconcile only InstaCleaner receipt against current master, no change to other project rows, do not bypass governance.

## 2026-12-11 — Granada: historical recovery integration and durable Profile Counts authority

**58% → 58% (7/12 P0).** Windows first. v120.83 stable verified via Releases (9 assets); v120.84 held. No live IG actions or new Android functionality.
- [#477](https://github.com/michels-lab/IG-Cleaner-Pro/pull/477) integrated [46118dfe](https://github.com/michels-lab/IG-Cleaner-Pro/commit/46118dfeebeb61b26db37b76017dd1009c0be83d), exact candidate 24982d79 6/6 workflows and 9/9 checks SUCCESS; [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566904/job/150465088928) passed real Chromium Vault, installed launch/uninstall. Main delta before merge only five progress/log files; no functional conflict. Postmerge: [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48924494233) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48924494303) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48924494364) success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48924494317) success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48924494255) success. #476 [Android compositor retry](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48921340117) SUCCESS, underlying intermittent cause not established.
- New [#478](https://github.com/michels-lab/IG-Cleaner-Pro/pull/478), [864a6239](https://github.com/michels-lab/IG-Cleaner-Pro/commit/864a623909fc7d7846b2321969b3d83deefb9732): reproduced blind latest-count overwrite after another writer advanced the record. Same IndexedDB write transaction reads and compares scoped durable expected record before put, aborts conflicting chunk; rejects malformed scoped envelope. Legacy fallback re-reads current bytes, merges disjoint records, refuses changed baseline and verifies write; not cross-window atomic CAS in localStorage. On conflict invalidate cache/hydration for retry. Per-profile bridge response coalesces newest valid latest, archives distinct successful observations. First isolated V8 transaction mock reproduced predecessor overwrite, rejected stale baseline and accepted matching baseline; source/tests parsed; 190 adapted unit assertions passed.
- [46f2721e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/46f2721e2264d168c2b7ae94abb6f439864fc2e9): explicit refresh reloads actual durable data serialized with local ingestion; history views reject superseded requests; CSV exports pin owner/account/generation through file picker and chunk writes, refuse stale stream. Final adapted V8 suite 200 assertions SUCCESS including refresh, A-B-A picker and unordered observations. Real Chromium stale latest regression added; native CI required. No cross-database crash atomicity, no localStorage cross-process CAS, no full physical account validation claimed. Earlier chunks may commit before a later conflict; history remains append-only. Local GitHub DNS unavailable; connector writes and hosted QA used.
- #478 exact workflows: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167050) queued; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167062) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167052) queued; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167045) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167035) in_progress; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48925167127) in_progress. No merge until full exact checks. Master #241 previous exact validation failed due non-owning Michel's Life evidence; no modification of unrelated project data. Reentry: #478 real Chromium/Windows installed and complete exact CI; finish #477 postmerge Windows; #448/#416 and five physical P0 gates remain. v120.84 held.

## 2026-12-11 — Granada: canonical restore, historical evidence and scoped Profile Counts

**58% → 58% (7/12 P0).** Windows first; v120.83 stable, v120.84 held. No actual Instagram actions or Android feature work.
- [#476](https://github.com/michels-lab/IG-Cleaner-Pro/pull/476) integrated [42aa2b5](https://github.com/michels-lab/IG-Cleaner-Pro/commit/42aa2b52cc68891b743d0569549f92cfbc7be05b), 6/6 exact workflows SUCCESS including [installed Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372236/job/150337633960). Postmerge 4/5 original SUCCESS; Android compositor retry in_progress; Android About compact compositor failed to render distinct focused home pixels after 12 captures (16/17 passed), targeted same-source retry [48921340117](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48921340117). No assertion weakened or proven underlying compositor cause.
- [#477](https://github.com/michels-lab/IG-Cleaner-Pro/pull/477): [8ceee539](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8ceee539f55edb45207f7de4db6f072220cadaff) canonical serialized snapshot restore, verified identical fallback-only evidence stays in original store, no redundant primary copy; reject competing deletion and changed identity; real Chromium regression added. [e5d10976](https://github.com/michels-lab/IG-Cleaner-Pro/commit/e5d10976b546a0b2519a0d6ebbb7fc06d992b33f) actual late comparison previously published/logged after selection changed; epoch, workspace and exact-row fencing, shared worker/fallback difference implementation, dossier request generation, preserve partial/unknown follower coverage and separate observation identity. Native rotation protects original coverage; not evidence of actual Instagram changes.
- [24982d79](https://github.com/michels-lab/IG-Cleaner-Pro/commit/24982d79d111f238d0e596c64faa49587b2eaceb) reproduced delayed CSV initiated in A writing history/latest into B. Canonical owner/account/generation admission before file/network awaits, pinned hydration/transactions and serial local ingress; read-only native bridge responses carry identity under collector lock; immutable dated count IDs, union of primary/fallback history, exact fallback readback and no pre-commit latest RAM mutation. Existing native capture wakeup for successful snapshot/audit/count commits. No new robot action or security bypass. Mocked V8: 89 directed snapshot/compare assertions on final source, 179 Profile Counts UI/bridge assertions on same modified source; initial adapter failed because context variables were copied instead of live bound, corrected adapter passed. Real IndexedDB A-B-A and native restore fixture added; full exact CI required. Separate DB writes are not crash-atomic/cross-tab ACID; latest-count cross-window CAS not claimed. Legacy standalone lacks v125 snapshot module; no redesign or destructive migration.
- Exact #477 workflows: [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566862) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566880) in_progress; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566907) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566866) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566904) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48922566929) success. Reentry: finish #477 CI, Windows installed and current-base reconciliation before merge; #448/#416 and five physical P0 gates remain. No release/physical acceptance.

## 2026-12-11 — Granada: Focus convergence and unified snapshot history recovery

**58% → 58% (7/12 P0).** Windows first; v120.83 stable, v120.84 held. No live IG actions or Android feature work.
- [#475](https://github.com/michels-lab/IG-Cleaner-Pro/pull/475) integrated in [84921b0](https://github.com/michels-lab/IG-Cleaner-Pro/commit/84921b0539fdb927dafca5d28f5f738c3967c1e6); exact candidate dd03ba7e 6/6 SUCCESS, including [Windows targeted retry](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117499/job/150324857412). Prior snapshot-only Vault navigation timeout was intermittent, cause not established; identical-head retry succeeded. Postmerge 5/5 SUCCESS including [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48883321156).
- [#476](https://github.com/michels-lab/IG-Cleaner-Pro/pull/476) contains [03c2d508](https://github.com/michels-lab/IG-Cleaner-Pro/commit/03c2d5082d3b3aa68810273a0d5c9061ca431447) and [1bc7e494](https://github.com/michels-lab/IG-Cleaner-Pro/commit/1bc7e494e8c86c1a23bb8f53ee4b3181af06c7fb). Reproduced healthy IndexedDB hiding valid local fallback rows and silent six-row fallback truncation. Canonical Desktop and native Vault share strict scoped snapshot ledger reading; conditional durable write/readback, no silent trimming, conflict/unknown reporting, no partial duplicate deletion. Reproduced overwrite with equal legacy ID and different relationship arrays; preserve originals, separate colliding identity and offline observation, reuse exact matching identity, refuse date/count regression. Existing legacy standalone has no v125 snapshot module; not changed. No destructive migration or cross-store/crash ACID claim. Exact duplicate copies retained; no automatic conflict resolution.
- 42 directed V8 assertions at first source commit; 58 at final source commit. Mocked persistence, not complete native/Chromium validation. Real Chromium two-store regression added to existing Windows test. Current exact-head workflows: [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372252) in_progress; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372197) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372258) in_progress; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372397) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372268) in_progress; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48885372236) in_progress. Merge only after complete exact checks and current base reconciliation.
- Reentry: [#476](https://github.com/michels-lab/IG-Cleaner-Pro/pull/476) exact-head CI, Chromium/installed Windows and merge; #448/#416 and five physical P0 gates remain. No release or physical acceptance.

## 2026-12-11 — Granada: merged P0 convergence and verified review/recovery authority

**58% → 58% (7/12 P0).** Windows first; stable v120.83, v120.84 held. No real Instagram action or Android feature development.
- Integrated [#474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474) in [01f1b0b9](https://github.com/michels-lab/IG-Cleaner-Pro/commit/01f1b0b9fc15bedb37289128746f6353f9e62a22), exact head [ee687af1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ee687af1beed39b7a5cb26ee5522f39c4b29f722) 6/6 SUCCESS including [Windows installer](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339732/job/150305954224), real Chromium Vault and installed launch/uninstall. Candidate-to-merge delta only five progress/log files. Postmerge workflows: [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48879666989) success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48879667025) success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48879666699) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48879666705) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48879666717) success.
- New [#475](https://github.com/michels-lab/IG-Cleaner-Pro/pull/475), three source commits in both desktop and standalone HTML. [44d9bc3](https://github.com/michels-lab/IG-Cleaner-Pro/commit/44d9bc32ff40c1a74a8cb64b985106ca6edc2799): do not bind modal until actual list, controls and workspace verification succeed; hide old views, reject missing/throwing render, preserve saved cohort, no implicit destructive clear. Legacy Pending resets to Reviewed and truthful saved-batch wording. 120 directed assertions, predecessor failed at 22.
- [243936f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/243936fd464226d4344e8723d341fe60f47eca7a): global unconfirmed restoration uses actual saved session, not stale visible modal; reuse codec, compare kind/label/openedAt/reviewMode/cycle/audit/ordered identities; reject missing/replaced bytes, preserve confirmed Pending, no phantom history. 173 assertions, predecessor failed at 61.
- [dd03ba7](https://github.com/michels-lab/IG-Cleaner-Pro/commit/dd03ba7e449e64fda5066dc10bb981c4c2edee12): Pending reset reuses persisted session verification and fences account/cohort and exact opened/review bytes across owner confirmation; no reset on competing write or A/B switch. 120 assertions, predecessor failed at 31. No new storage system or parallel controller.
- 413 directed assertions across three source revisions; simulated DOM/storage V8 adapter, not full native suite. Previous candidate 44d9bc3 and 243936f core CI SUCCESS; final exact dd03ba7e: [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117522) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117719) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117556) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117499) in_progress; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117512) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117510) success. Do not merge until all required exact checks pass. Local GitHub DNS blocked; connector writes and Actions used.
- #448, #416 and physical #371/#377/#360/#164/#172 remain. No new milestone or release; reentry #475 exact CI, merge and installed/runtime evidence, then next safe functional block.

**Closing checkpoint:** [Core Node job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117522/job/150322628615) explicitly passed all three changed regression groups on both HTML surfaces. 5/6 exact workflows SUCCESS. [Windows first attempt](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117499/job/150322627222) failed in independent snapshot-only Vault restore waiting for navigation (line 227), after independent audit recovery passed; cause not established. Previous 243936f Windows job passed Vault. [Exact-head targeted retry](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48881117499/job/150324857412) started without weakening any gate. [Master #239](https://github.com/michels-lab/Michel-Software-Standards/pull/239) validated and merged at `7015b0f7b3fb0f7b55d818aea0072082550c9e57`, preserving other project rows. Same 58% (7/12); no new release or physical acceptance.


## 2026-12-11 — Granada: exact candidate convergence, storage and stale-modal regression

**58% → 58% (7/12 P0).** [#474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474) open, exact candidate [ee687af1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ee687af1beed39b7a5cb26ee5522f39c4b29f722). No new Android features, production account actions or release.
- [2eeb8da](https://github.com/michels-lab/IG-Cleaner-Pro/commit/2eeb8da03aecc4637e9bdf4d41848a9471162b38): previous core job [150169769401](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960966/job/150169769401) failed because an old fixture expected a partial prune to retarget an already rendered modal. Replaced its mock save with the production codec, verified byte readback, simulated quota/silent write and delete refusal, and tested stale individual confirmation rejection in both entrypoints. 146 V8-adapter assertions; subsequent real Node CI on d9e118f printed PASS for both HTML quota suites.
- [d9e118f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d9e118f099f3632d4372b251a47153821a007984): two-parent non-forced reconciliation with main 4b0b25bff6b1cca18ae611c9e36efeece51753d0. Compared full base/main/candidate Git trees; 29 candidate paths, zero conflicting paths, 576 resulting non-tree entries checked against expected overlay. PR became mergeable. No product source changes in this reconciliation; existing P0 implementation remains intact.
- [ee687af1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ee687af1beed39b7a5cb26ee5522f39c4b29f722): subsequent real Node core job [150303725605](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48875658108/job/150303725605) advanced to a similar stale-modal assertion in automatic maintenance. Real storage writer now used in maintenance fixture; deny and silent refusal preserve old bytes/history and return zero cleanups, successful prune retains old modal identity while confirming new durable rows. 70 V8-adapter assertions.
- Additional exact-source V8 adapter suites: dictionary quota 68, corrupt cohort 279, history compaction 30, history v3 parity 78, storage diagnostic 37, standalone recovery 176, counters 30, eligibility 30. Total 944 directed assertions across ten suites including the two corrected fixtures; adapter is not native Node/Chromium. Pending ZIP completeness not run to completion (adapter lacks URL); no result claimed. No new production logic from this turn; convergence and strengthened QA of existing 23-commit candidate.
- Exact candidate workflows at checkpoint: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339720) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339735) in_progress; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339732) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339776) success; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339695) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48876339762) success. No source merge until every applicable exact check passes.
- Official latest verified via GitHub Releases: v120.83 stable, nine assets, v120.84 held. #448, #416 and five physical P0 gates remain. Reentry: inspect exact head CI and failing job if any; merge only with compatible current main and required checks; no user live actions or release.

## 2026-12-11 — Granada: Focus history and Windows recovery root convergence

- Candidate [#474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474), exact head [46a49d7](https://github.com/michels-lab/IG-Cleaner-Pro/commit/46a49d72d9bb8cd13f39a58efe22d23d32e102f9); three product root fixes and one test convergence commit. Existing scoped confirmed history excludes prior reviews even if metadata is absent; native recovery wakeups replace stale account tickets and defer busy tickets until unlock, then recheck scope. No new store or scheduler. Corrected fixtures use the real retry transaction and encoded cohort plus exact session identity, including same-timestamp replacement.
- V8 adapter: 86 failed-attempt/requeue, 58 preservation, 3380 bulk confirmation, 339 Windows recovery UI (including new 7+9 checks), 335 manual atomic review assertions; first four suites at 9c5e06c, final test-only change at 46a49d7. Three new negative source regressions failed before fixes. Not full Node, installed Windows, or physical acceptance.
- Prior core job 149580875869 used a removed helper; prior render job 150164881902 hit external apt HTTP 403 before app runtime. No gate weakened. Exact-head workflows: [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960911) queued; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960947) queued; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960829) pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960966) queued; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960865) queued; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48837960840) queued.
- 58% (7/12), unchanged. No source merge, publication, account actions or new Android features. v120.83 stable; v120.84 held. Continue exact CI and reconcile main before merging; #448 and five physical acceptance gates remain.

## Granada 2026-12-10 — Windows-first: durable modal, exact handoff and single-review transaction

**58% → 58% (7/12 P0).** [PR #474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474), candidate [be4bf6c5](https://github.com/michels-lab/IG-Cleaner-Pro/commit/be4bf6c592fd86723928cc9ea0792f429a4a4365), not merged; stable v120.83, v120.84 held.
- [d581e42d](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d581e42dc0d9ecc2600e52db01c417d41600ad27): corrected saved-cohort wording (not proof of opened tabs), Pending Double Check title/default Reviewed, recovery controls and deferred standalone handoff. Callback requires successful modal, original workspace and exact cohort identity at dispatch and execution; storage-readiness check before session start. 24 directed assertions; prior source fails Pending default.
- [be4bf6c5](https://github.com/michels-lab/IG-Cleaner-Pro/commit/be4bf6c592fd86723928cc9ea0792f429a4a4365): single decisions now use the same verified ledger plan as bulk decisions, stage history and remove only the chosen row in the same compensating transaction; keep compact original codec/dictionary; reject stale cohort references; fix followers iFollow provenance independent of current global mode. 52 directed assertions in both entrypoints; simulated refusal of cohort update/delete leaves prior bytes/decisions and allows retry. Prior shared writer ignored a single-user argument; original standalone path had a separate writer and later prune. Protection/pause still have their own verified state writers; no claim of crash ACID or distributed CAS.
- 367 additional directed V8 assertions on predecessor 33fca744 passed across Pending shards (48), partial ZIP (48), cloud A-B-A (55), snapshot freshness (146), Focus modes (70). Pending completeness adapter stopped on missing extracted helper after 40 assertions; not counted as PASS or product failure. New 76 assertions execute extracted actual JS with a V8 adapter, mocked DOM/storage/history boundaries; not native Node/Chromium/installed Windows.
- Prior core failure [job 149571486948](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810613/job/149571486948): language test expected obsolete “Opened” wording and missing shared phrase. New contract requires saved batch wording and retains owner confirmation. Exact new head at checkpoint 0/6 completed, six queued: [core](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666482035), [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666481932), [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666481879), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666481862), [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666481951), [Android compatibility](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48666481888).
- Convergence next: exact CI, independent read-only review if repeated fixture failures, installed Windows regression and outstanding #448, #416 and physical gates #360/#371/#377/#164/#172. No live Instagram actions, Android feature development, release or owner acceptance. No milestone increment.

## Granada 2026-12-10 — Windows-first: one verified Focus lifecycle and Double Check ingress

**58% → 58% (7/12 P0).** [PR #474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474), source head [33fca744](https://github.com/michels-lab/IG-Cleaner-Pro/commit/33fca744a537f3dd912ddd3abef8a2516b25c88f), not merged. No new Android feature work, live Instagram action or stable publication.
- [fd30ed37](https://github.com/michels-lab/IG-Cleaner-Pro/commit/fd30ed377b35e4c954a4e356679d210b612576ed): bulk review decisions, history and cohort close use the shared verified plan, including protected/Pending keys; partial recovered modal must match durable unresolved cohort. 160 directed V8 assertions.
- [095c8779](https://github.com/michels-lab/IG-Cleaner-Pro/commit/095c877905704a2513ecc9ca9a35f8b752f17e1f): cancelled and unconfirmed attempts atomically stage history, primary Pending release and cohort removal with compensation; retain second-pass decisions/cycle. 448 directed assertions.
- [ced3efcc](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ced3efcc78bd742c08500f09f234c43079832f04): final public Recheck/Double handlers no longer clear active work; persist review mode and double epoch, exclude known own profile/duplicate/unknown, verify cycle/reset before tab requests, shared Reviewed modal and old-review resolution fence. 62 directed assertions.
- [33fca744](https://github.com/michels-lab/IG-Cleaner-Pro/commit/33fca744a537f3dd912ddd3abef8a2516b25c88f): Desktop cloud Double Check validates remote/local cycle and commits epoch/membership together through verified readback; reject old epoch, union same, replace newer; invalid payloads and scope ABA fail closed. 54 directed assertions. This is local compensation, NOT distributed cross-device CAS or crash ACID.
- Historical Windows failures: [3a6fef33 job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660352014/job/149559278554) expected replacing a saved cohort; fixture now requires explicit close before next. [fd30ed37 job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48662194539/job/149565754245) and [095c8779 job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48662577948/job/149567107765) passed corrupt-cohort/audit tests then stopped at pending-zip-completeness.test.cjs:204 ReferenceError activeFocusBatch absent in extracted VM fixture. Final commit initializes active/extra state and faithful successful set mock; exact successor outcome unverified.
- Exact candidate workflows: [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810691) queued; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810613) queued; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810878) queued; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810643) queued; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810693) queued; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48663810798) queued. 724 checks are directed extracted-source V8 assertions, not full Node/browser/installed Windows QA. Stop source churn and converge exact candidate; no merge before all applicable checks green. Independent read-only review recommended for repeated Windows fixture failures and source/fixture convergence.
- Remaining: #448 and five physical gates #360/#371/#377/#164/#172; #416 owner chooser evidence. Stable v120.83 (9 assets); v120.84 held. Preserve all owner data; no claims of Instagram acceptance or simultaneous-device distributed cycle guarantees.

## Granada 2026-12-10 — Windows-first: verified Pending cycle and durable Focus review intent

**58% → 58% (7/12 P0).** [PR #474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474), source head [3a6fef33](https://github.com/michels-lab/IG-Cleaner-Pro/commit/3a6fef334202f0d53da50d0ff23b4d1003dda37d), unmerged. No new Android implementation, no real Instagram actions, no stable publication. 
- [e59375e4](https://github.com/michels-lab/IG-Cleaner-Pro/commit/e59375e40eee1438c2345ba19c476cbab7ec21e3): shared readback/compensating Pending Double Check cycle, scoped corruption/refusal/reset/reopen safeguards; standalone/desktop resolution parity. Directed V8 source checks 18.
- [f083f5be](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f083f5be7af20f2e7e937783c783f740c698a6c3): bind modal selection to durable batch, native confirmation generation fence, stale decision/pause/unconfirmed guards, explicit cancellation failures, accepted-Pending legacy cohort. Directed V8 source checks 24.
- [3a6fef33](https://github.com/michels-lab/IG-Cleaner-Pro/commit/3a6fef334202f0d53da50d0ff23b4d1003dda37d): reject replacement of unresolved active work, do not retarget a visible stale overlay during automatic pruning, delegate legacy reopen; update backup regression fixture to load shared production writer and extend active-cohort regression. Directed V8 source checks 16.
- Prior exact head 82e6db98 Windows/core red (missing Pending writer fixture and shared source parity); e59375e4 core [job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48658670188/job/149553321969) progressed through Pending Double Check PASS, then failed backup fixture missing igcPendingDoubleSnapshot; 4/6 workflows successful and Windows still running at observation. These are historical heads, not final acceptance.
- Exact candidate CI: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660351928) queued; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660351953) pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660352106) pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660351858) queued; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660352014) queued; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48660351799) pending. 58 directed assertions across three successive extracted-source V8 fixtures; not a complete Node/browser/Windows run. No merge before exact required green. 
- Next: complete exact #474 CI and fix actual failures; partial resolved cohorts require explicit recovery before reopen. #448 remains open; five physical gates #360/#371/#377/#164/#172 remain unverified; #416 owner chooser physical evidence pending. v120.83 stable; v120.84 held. Compensating readback, not cross-tab/crash ACID.

## Granada 2026-12-10 — Windows-first: Pending opening and Vault recovery root mechanisms

**58% → 58% (7/12 P0).** [PR #474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474), previous 7d568536 failed exact Windows and core CI at cloud-stale-list-cycle-aba.test.cjs:70: positive mock used an invalid hyphenated Instagram username. Fixed fixture without weakening production identity admission. New code commits [57bf047b](https://github.com/michels-lab/IG-Cleaner-Pro/commit/57bf047b18c690fd85438aeadf8e3362edc48887), [82e6db98](https://github.com/michels-lab/IG-Cleaner-Pro/commit/82e6db9854d6e72c9e28c24ac57efa56ea62bc3b).
- Existing Vault gets coalesced 250 ms account/generation-bound hints after verified ordinary ledgers, history, Focus and bulk commits; same capture CAS, restore preview and backoff guards. No second store; timing is a best-effort trigger, not a guaranteed native checkpoint.
- Full and selective restore now require exact target ordinary receipts, excluding unrelated keys. Shared native ingress rejects new nonobject review metadata, malformed supplied timestamps and invalid pause deadlines; byte comparisons prevent Python bool/int equality bypass. Old unchanged records remain readable. Strict remote snapshot timestamp types aligned.
- Desktop/HTML use the shared verified ledger plan before Pending initial/reopen requests, preserving prior RAM/bytes on silent rejection or stale persisted state. Standalone shares Desktop recovery path (resolved profiles excluded, stale overlay rejected, popup failures isolated); empty Focus cannot discard another active batch. Popup false return blocks requests.
- Directed V8 adapter: Windows recovery UI 323, cloud A-B-A 35, cloud freshness 146, Focus popup/storage 87, reopen 66 = 657 assertions PASS. Includes expected storage failures; not full Node or installed native. Native Python tests for exact full receipts, malformed record ingress and bool/int equality added, not yet executed locally (GitHub DNS unavailable in container). No live account actions, data deletion, new Android functions or release.
- Exact 82e6db98 CI at checkpoint: [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695053) SUCCESS; [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695096) in progress; [core](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695005), [Android runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695100), [About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695015), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48634695046) pending. No source merge. Stable v120.83, v120.84 held; #448 and five physical gates remain. Next: converge exact #474 CI before any new overlapping candidate; standalone Pending Double Check resolution parity still needs examination.

## Granada 2026-12-10 — Windows-first maintenance and eligibility root correction

- P0 remains 7/12 (58%); stable v120.83, v120.84 release hold, no physical account acceptance.
- Existing [PR #474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474) advanced in three source commits (3915c6d, 857418d, [7d568536](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7d568536b98a8c427b373fd2311f9b64f52702ff)). Removed evidence erasure during cleanup; stage verified cohort persistence before RAM update; reject incomplete/duplicate/count-inconsistent remote snapshots; align standalone Focus eligibility with Desktop, deduplicate case-insensitively, remove false alternative-opening successes and audit false positives.
- Directed V8 adapter: cloud list freshness 130, maintenance preservation 46, eligibility parity 30 assertions (206 total); not full Node or packaged Windows execution. Two additional existing suites could not be fully executed in the adapter because vm.Script/assert.doesNotThrow were unavailable. Prior exact head 5ca0d0a7: 4/6 successful; CI fixture ReferenceError addressed, Android About compositor failure still requires exact rerun. Exact new candidate CI: [core](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48632218952), [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48632218985), [About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48632219077); all six pending at checkpoint.
- No source merge or release, no live Instagram actions, no storage deletion. Next: complete exact CI and merge only if green; #448 durable recovery after cache loss and five physical gates remain.

## Granada Windows-first — 10-dic-2026: Vault capture and Pending import root fixes

**58% → 58% (7/12 P0).** [#472](https://github.com/michels-lab/IG-Cleaner-Pro/pull/472) merged `76cdbfd9b6d64b58e32b74bf869dec01f3bcab8d`, 6/6 exact workflows SUCCESS. [#473](https://github.com/michels-lab/IG-Cleaner-Pro/pull/473) merged `fd3100f21a1bb899ae0bb535fb0246c2a4df6fb2`, exact d78181db 5/5 SUCCESS ([Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48599654180)). Native capture requires current restore lifecycle revision; bridge validates receipt and UI rechecks fingerprints after await. V8 adapter: 314 assertions. [#474](https://github.com/michels-lab/IG-Cleaner-Pro/pull/474) `5ca0d0a778e1842f17eaf71b22132fe6637b16d4`, 9 files +591/-91: reproduced manual Desktop ReferenceError (ZIP IIFE helper invisible globally); unified verified Pending writer, strict Desktop/HTML ZIP parser, workspace generation fence, failed cloud write cannot publish metadata, native normalized Pending ingress. V8: 51 import/write, 48 numbered shards, 48 partial ZIP including ABA; 139 completeness assertions printed PASS with mock open-history warning. Full exact candidate native/CI pending. Connector initially rejected ref updates and PR creation, successor preserved and PR admitted after #473 merged. Earlier receipt retained on branch. Next: Check exact #474 CI and integrate only if green; eliminate autoCleanGarbageStates evidence erasure and pre-save RAM mutation; #448 and five physical P0 gates remain. No live Instagram actions, no owner data deletion; v120.83 latest verified (9 assets), v120.84 held.

## Granada Windows-first — 10-dic-2026: protección, recuperación Pending y Focus individual

**58% → 58% (7/12 P0).** [#471](https://github.com/michels-lab/IG-Cleaner-Pro/pull/471) integrado f61d732759f8d6db9a10e74e39f057b51c6b0850; 6/6 workflows exactos SUCCESS d3376ec1, [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48594871869). #470 incluido por ascendencia (behind=0), cerrado redundante. [#472](https://github.com/michels-lab/IG-Cleaner-Pro/pull/472), 2733c8df1659265d8b0b4c777832e0aa6aee8ecf: protección readback antes de contadores/selección, reset Pending conserva confirmados y registra no confirmados, Destrabar sin repetir Desktop/HTML, Focus individual confirma revisión/protección/historial y overlay ligado a workspace/generación/cohorte. 277+32=309 aserciones V8 adaptadas; prueba antigua de borrado directo actualizada a escritor verificado. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48597103393) y [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48597103426) candidato pendientes; sin merge aún. Persistencia compensatoria, no ACID entre pestañas ni ante caída abrupta. No Instagram real ni release. v120.83 estable, v120.84 retenida.

**Reentrada:** Finish exact-head #472 CI and merge if green; #448 cache-cleanup preservation and five physical Windows gates #371/#377/#360/#164/#172 remain; v120.84 held.

---

## Granada Windows-first — 10-dic-2026: núcleo de Reviewed, pausas y recuperación

**58% → 58% (7/12 P0).** [#468](https://github.com/michels-lab/IG-Cleaner-Pro/pull/468) integrado [6e72a733](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6e72a73334831f9694b931e2f7bc45922576cf09), 6/6 exact workflows SUCCESS; [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128522/job/149289349450) Chromium e instalador PASS. [#469](https://github.com/michels-lab/IG-Cleaner-Pro/pull/469) integrado [d4766654](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d47666544b6225c21a757252038308d33dc1f2c4), 6/6 exact workflows SUCCESS; [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755417/job/149295271522) Chromium e instalador PASS. [#470](https://github.com/michels-lab/IG-Cleaner-Pro/pull/470) 4/4 exact workflows SUCCESS ([Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586321503/job/149293659283)); su commit 744576a3 es ancestro del candidato combinado #471, no duplicar integración.

- [#471](https://github.com/michels-lab/IG-Cleaner-Pro/pull/471) [6a8e3707](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6a8e3707efc0e97054bcd9d3ef13d6496435fb83): 5 archivos, +689/-187 (incluye #470). Tres frentes: Reviewed manual con preparación privada, comparación RAM/bytes, readback y compensación condicionada; pausa Main/Followers/Mutual/Pending con historial y eliminación de cohorte verificados conjuntamente, consultas sin escritura implícita; recuperación de no confirmados con deduplicación Pending, preservación de decisiones previas y rechazo de cohortes incompatibles/no cargadas. Mismo escritor local para estas rutas y preparación de historial compartida en ambos HTML. Reproducción anterior: Desktop devolvía éxito con rechazo silencioso del key done; nueva versión devuelve fallo sin cambiar bytes. **167 aserciones** de regresión mediante adaptador V8, no Node ni Chromium completos. CI exacta: 0/6 SUCCESS: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039669) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039689) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039686) queued/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039651) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039725) queued/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48591039652) queued/pending.

Límites: compensación localStorage, no ACID cross-tab; no se ejecutaron acciones Instagram reales ni se publicaron releases. #448 abierto; cinco gates físicos P0 pendientes, estable v120.83 (9 assets), v120.84 retenida. Reentrada: Finish exact-head #471 CI and verify combined runtime before merge, then confirm #470 ancestry integration. Five physical P0 gates and #448 remain; v120.84 held.

## Granada Windows-first — 10-dic-2026: raíz de restauración e identidades

**58% → 58% (7/12 P0).** [#467](https://github.com/michels-lab/IG-Cleaner-Pro/pull/467) integrado [471ecbf6](https://github.com/michels-lab/IG-Cleaner-Pro/commit/471ecbf6f2dff4cc12edb0bc003c2b53215fb53e), head 93bd997c, **4/4 exact workflows SUCCESS**, [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48576261584/job/149257470269) Chromium recovery e instalador SUCCESS. [#468](https://github.com/michels-lab/IG-Cleaner-Pro/pull/468) head previo abcd89e1 **6/6 SUCCESS**, reconciliado con #467: [584635e9](https://github.com/michels-lab/IG-Cleaner-Pro/commit/584635e9583094e92ed62526681282e90aad65d3), 5/6 SUCCESS: [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585131732) completed/success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128522) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128939) completed/success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128646) completed/success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128530) completed/success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48585128614) completed/success. #469 incluye esa ascendencia; no duplicar integración.

- [#469](https://github.com/michels-lab/IG-Cleaner-Pro/pull/469): reemplaza importador destructivo standalone por el mismo staged importer de Desktop, verifica scope/bytes antes y después, rollback condicional, publicación RAM tras durabilidad, protege historial previo y Pending, rechaza archivos de cuenta ajena, ciclos no soportados e identidades ambiguas. Prueba de igualdad de código entre ambos HTML. Reproducción dirigida de funciones reales V8: original sobrescribía decisiones; ambos corregidos rechazan, preservan RAM/bytes y permiten retry. Segundo fixture: duplicado por mayúsculas antes aceptado con 2 escrituras, ambos corregidos rechazan con 0 escrituras. Head anterior 2f4a0ec7 no prueba nuevo SHA. [93e22820](https://github.com/michels-lab/IG-Cleaner-Pro/commit/93e228204f2ddae182cb24e0117455843ac5cd72), 0/6 SUCCESS: [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755828) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755992) queued/pending; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755486) queued/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755417) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755270) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586755240) in_progress/pending.
- [#470](https://github.com/michels-lab/IG-Cleaner-Pro/pull/470): una única admisión nativa para captura, exportación e importación portátil reutiliza reglas de identidad del comparador, validación Pending archive y action log. Históricos legibles sin reescribirlos; identidad duplicada/ inválida nueva o modificada rechazada; fixtures de scope/reinicio y checksum consistente inválido. [744576a3](https://github.com/michels-lab/IG-Cleaner-Pro/commit/744576a37286b67715e2ce4c291d7b855668bee0), 0/4 SUCCESS: [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586321503) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586321580) in_progress/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586321651) in_progress/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48586321903) in_progress/pending.

**Límites:** V8 dirigido no equivale a Node/Chromium completo; no ACID cross-tab; git ls-remote local sin DNS; conector y Actions disponibles, respuesta de actualización #468 incierta reconciliada por lectura de rama. No se publica, no se ejecutan acciones Instagram reales, no se borran datos del propietario ni se desarrolla Android nuevo. #448 abierto, cinco gates físicos pendientes, v120.83 estable (9 assets), v120.84 retenida. Reentrada: Finish #468 combined Windows CI; #469 includes exact #468 ancestry, reconcile before merging; #470 independent native ingress, verify exact combined runtime after integration. #448 and five physical P0 gates remain; v120.84 held.

## Granada Windows-first — 10-dic-2026: Focus integrado, Pending y History

**58% → 58% (7/12 P0).** [#466](https://github.com/michels-lab/IG-Cleaner-Pro/pull/466) integrado [03d16b3f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/03d16b3f035793186ae464e5b15f11593068b79f); head 991dee0c, 6/6 workflows y 9/9 jobs SUCCESS. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378594/job/149243611225) Chromium Vault/cuota e instalador PASS; RLS y Android compatibilidad PASS; delta main previo solo reportes/README.

- [#467](https://github.com/michels-lab/IG-Cleaner-Pro/pull/467), head [93bd997c](https://github.com/michels-lab/IG-Cleaner-Pro/commit/93bd997cd74e3dcbc9829723ed413bc77c6c820d), 2 archivos +110: validación previousReviews en captura, exportación e importación portátil, nuevos usuarios y conservación de generaciones históricas. Dos pruebas nativas. CI al corte 3/4 SUCCESS: general [48576261660](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48576261660), Desktop 48576261649, Android About 48576261663; Windows 48576261584 pendiente.
- [#468](https://github.com/michels-lab/IG-Cleaner-Pro/pull/468), head [abcd89e1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/abcd89e1ea1d8de89138dd8164e238eaf7c13c3b), 3 archivos +90/-37: reproducción de pérdida de bytes rivales en V8 con fuente original; ambos HTML corregidos rechazan escritura stale, preservan bytes/RAM; baseline scope/raw, compaction, import y rollback. Tests de paridad amplían 789×25 y A→B→A. CI al corte 3/6 SUCCESS (general 48576997237, Desktop 48576997438, Profile Counts 48576997422); Windows 48576997252, Android About 48576997327, Developer runtime 48576997227 pendientes. V8 fixture dirigido no equivale a CI completo.

Límites: DNS local GitHub bloqueado, conector/Actions. No ACID cross-tab ni aceptación física. #448 abierto y cinco gates físicos pendientes; v120.83 estable (9 assets), v120.84 retenida; sin acción real Instagram, borrado de datos, nueva función Android ni publicación. Reentrada: terminar CI exacta #467/#468 y validar combinación antes de merge.

## Checkpoint final de Granada — 10-dic-2026

**58% (7/12 P0).** #465 integrated 5125075b, 4/4 workflows and 6/6 jobs SUCCESS, 65 updater tests and installed migration PASS. #466 Focus durable readback/retry/history head 991dee0c: 3,833 assertions in seven V8 adapter suites PASS; real Chromium quota step PASS on prior 60139da2 and ca0283ca; corrected exact CI 0/6 workflows SUCCESS at checkpoint.

[#466 head 991dee0c](https://github.com/michels-lab/IG-Cleaner-Pro/commit/991dee0c2058545fb9b41f10640ba50259e8e5be): segunda CI general [149240769316](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583659/job/149240769316) expuso fixture aislado prune/clear sin el verificador real; el fixture ahora carga el helper de producción y añade rechazo silencioso de eliminación. 59 aserciones adicionales V8 adaptadas PASS (3,833 total, no equivalen a Node real). El paso Chromium real Vault recovery PASS también en [149240767630](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583609/job/149240767630), con cuota Focus 30/789 perfiles sintéticos; no es evidencia exacta del último SHA. CI última: [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378624) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378729) in_progress/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378665) in_progress/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378594) in_progress/pending; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378540) in_progress/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48572378539) in_progress/pending. #466 no fusionado; cinco gates físicos abiertos; v120.84 retenida; sin acciones en Instagram real.

## Granada Windows-first — 10-dic-2026: #465 integrado; #466 Focus durable

**58% → 58% (7/12 P0).** [#465](https://github.com/michels-lab/IG-Cleaner-Pro/pull/465) integrado [5125075b](https://github.com/michels-lab/IG-Cleaner-Pro/commit/5125075ba962a96110f37837bbec24ddb169f466), head 76c28c7e, **4/4 workflows y 6/6 jobs SUCCESS**, 65 updater tests, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751002/job/149223491698) migración desde v120.83 PASS 55.1 s, Android compositor retry SUCCESS. Delta de integración solo reportes/File Steward.

[#466](https://github.com/michels-lab/IG-Cleaner-Pro/pull/466) [ca0283ca](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ca0283cad3c07a75a3ee7ba26cb6a2fe1ef2e57b), 7 archivos de producto/pruebas/auditoría, Desktop y HTML: exact readback de cohorte/save/delete/prune, confirmación masiva con guardas de scope y RAM stale, compensación condicional sin overwrite de cambios ajenos, reintento Pending sin confirmar protegido frente a decisiones nuevas y cambio de cuenta, guardado historial con readback. Seis suites dirigidas **3,774 aserciones V8/adaptadores simulados PASS**; no Node ni aceptación física. El [primer CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48570482548/job/149236842455) descubrió dependencia ajena de Following en fixture Pending-only; corregido por selección del mapa según kind. [Windows previo](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48570482749/job/149236841581) paso real Chromium Vault recovery SUCCESS, incluye cuota real, Focus 30 y 789 decisiones sintéticas; no se atribuye al SHA corregido. CI exacta 2/6 SUCCESS al corte: [Android About rendered UI 48571583502](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583502) in_progress/pending; [Insta Cleaner integrated Windows app preview 48571583609](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583609) in_progress/pending; [Android Developer Edition runtime 48571583615](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583615) in_progress/pending; [Profile Counts feature tests 48571583468](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583468) completed/success; [Desktop rendered UI 48571583527](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583527) completed/success; [IG Cleaner Pro CI 48571583659](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48571583659) completed/failure.

**Límites:** no garantía ACID entre pestañas, ni acciones reales Instagram, nuevos stores, nueva función Android o release. Cinco gates físicos siguen abiertos; #448 abierto, v120.83 estable, v120.84 retenida. Reentrada: Finish #466 corrected exact CI, inspect any failures, reconcile main and merge only green. #448 and five physical P0 gates remain; v120.84 held. [Auditoría específica](https://github.com/michels-lab/IG-Cleaner-Pro/blob/ca0283cad3c07a75a3ee7ba26cb6a2fe1ef2e57b/docs/audits/2026-12-10-focus-durable-readback.md).

## Cierre de comprobación — 10-dic-2026

#464 integrated cbbefd73 (6/6 workflows, 9/9 jobs); #465 head 76c28c7e native Pending archive and portable action validation, 2/4 exact workflows SUCCESS; 65 updater tests PASS; Android emulator compositor retry, installed Windows gate pending if not completed. Master #220 merged f5fd4075.

- #465 [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751129) 65 pruebas updater PASS, ambas regresiones nuevas PASS; [Desktop UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751128) SUCCESS. [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566750931) primer intento 1/17 falló por compositor sin pixels distintos después de 12 capturas; reintento dirigido solicitado, no gate omitido. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751002) resultado al corte: in_progress/pending. No merge de #465 mientras falte evidencia exacta.
- [Main Repo #220](https://github.com/michels-lab/Michel-Software-Standards/pull/220) checkpoint sincronizado, governance SUCCESS, merge f5fd4075dce3b2a4aefc322fd453e22c4d9d0e0c verificado en main. La nueva evidencia posterior se conserva aquí.
- Navegación Chromium local bloqueada por administrador (file y localhost); #371 no acreditado. Sin acción Instagram real, sin release, cinco gates físicos pendientes. 58% (7/12 P0).

## Granada Windows-first — 10-dic-2026: #464 integrado; #465 historial Pending y respaldo portátil

**58% → 58% (7/12 P0).** [#464](https://github.com/michels-lab/IG-Cleaner-Pro/pull/464) integrado [cbbefd73](https://github.com/michels-lab/IG-Cleaner-Pro/commit/cbbefd73cdb2d355dc40245f9ed06c7e120eb710), head exacto [6de26545](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6de265454936ff69de509443858110f8c64a84b0), **6/6 workflows, 9/9 jobs SUCCESS**. [Windows instalado 148839003887](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537318/job/148839003887): Chromium real FileReader/Storage late quota rollback, retry, single sync, durable Pending reload PASS; 63 updater tests, 250k-profile fixture, account-scoped IndexedDB migration, Setup publicado v120.83 → candidato, runtime/reinstall/uninstall PASS 42.7 s. [RLS fallo inicial 148839005969](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537791/job/148839005969): 54322 ocupado antes de tests, no fallo de política observado; [reintento específico 149219862769](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537791/job/149219862769) SUCCESS. Delta merge desde head exacto solo documentación y File Steward.

[#465](https://github.com/michels-lab/IG-Cleaner-Pro/pull/465), [head 76c28c7e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/76c28c7ea25a7ec963bf7fecb439f39408e9016f), rama granada/windows-vault-pending-history-20261210, 3 archivos +146/-4. Native Vault conserva previousReviews de Pending Double Check con orden y append/rollover de 25, rechaza pérdida y reescritura pese a fecha actual mayor; prueba negativa incluye restart y otra cuenta. Exportación e inspección portátil reutilizan validador del action log de primera captura, incluso con checksum consistente de registros inválidos; lectura de generaciones históricas no cambia. [Auditoría](docs/audits/2026-12-09-manual-backup-preflight.md) (ampliación en PR). Exact CI 1/4 SUCCESS al corte: [IG Cleaner Pro CI 48566751129](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751129) queued/pending; [Desktop rendered UI 48566751128](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751128) completed/success; [Insta Cleaner integrated Windows app preview 48566751002](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566751002) in_progress/pending; [Android About rendered UI 48566750931](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48566750931) in_progress/pending. No integración de #465 sin gates.

Límites: DNS GitHub local no disponible; connector/Actions. No garantía ACID entre tabs/almacenes ni crash-atomic de #464. Ninguna acción real, nueva función Android o publicación. #448 abierto, cinco gates físicos pendientes, v120.83 estable (9 assets), v120.84 retenida. Reentrada: Verify #465 exact CI, including installed Windows and native Vault negative tests; reconcile current main before merge. #448 and five physical P0 gates remain, v120.84 held.

## Granada continuation — actual Pending startup regression, 9-dic-2026

**58% → 58% (7/12 P0).** #463 remains integrated at [83bd1010](https://github.com/michels-lab/IG-Cleaner-Pro/commit/83bd10102ac97747217e66400809d61c6f37da0d), exact 6/6 workflows and 9/9 jobs, installed migration PASS. #464 previous 057d4cee: 224 V8 adapter assertions PASS, Desktop contract SUCCESS, actual [Windows Chromium run 48453477378](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477378/job/148835324813) failed at reload Pending RAM assertion (prior rollback/retry and pre-reload assertions passed; installer not reached). Root cause: Pending loader was deferred to Dashboard render, not initial Vault startup. Corrected in [6de26545](https://github.com/michels-lab/IG-Cleaner-Pro/commit/6de265454936ff69de509443858110f8c64a84b0): hydrate Pending before Focus recovery without boot expiry writes; keep failing assertion and check exact opened/meta bytes and decision after reload. Current [#464](https://github.com/michels-lab/IG-Cleaner-Pro/pull/464) 4 files +359/-41; exact 0/6 SUCCESS at checkpoint: [Profile Counts feature tests 48454537322](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537322) queued/pending; [Android About rendered UI 48454537277](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537277) queued/pending; [IG Cleaner Pro CI 48454537791](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537791) queued/pending; [Insta Cleaner integrated Windows app preview 48454537318](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537318) in_progress/pending; [Desktop rendered UI 48454537268](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537268) queued/pending; [Android Developer Edition runtime 48454537755](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48454537755) in_progress/pending. No merge or release before exact gates. v120.83 published, v120.84 held; #448 open, five physical gates pending. Compensating rollback is not crash-atomic or cross-tab ACID. No real account actions.

## Granada Windows-first — 9-dic-2026: respaldo manual con commit verificado

**58% → 58% (7/12 P0).** #448 sigue abierto. [#463](https://github.com/michels-lab/IG-Cleaner-Pro/pull/463) original 8c50b7b1 6/6 workflows SUCCESS; reconciliado con main mediante [2eaa0200](https://github.com/michels-lab/IG-Cleaner-Pro/commit/2eaa0200a263e07ae06ce5efdd6e2c9afa174184), **6/6 workflows, 9/9 jobs SUCCESS**, merge [83bd1010](https://github.com/michels-lab/IG-Cleaner-Pro/commit/83bd10102ac97747217e66400809d61c6f37da0d) con mismo árbol exacto. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48452363127/job/148831539625): 63 updater tests y migración/reinstall/uninstall desde v120.83 publicados PASS 98.9 s.

**[#464](https://github.com/michels-lab/IG-Cleaner-Pro/pull/464)** retarget a main, exact [057d4cee](https://github.com/michels-lab/IG-Cleaner-Pro/commit/057d4ceeeee2afc6dee0d03fe2725e4b7812adf4), 4 archivos +345/-40. Plan serializado para claves existentes; readback por clave y final completo antes de publicar RAM/UI y un sync. Compensación limitada a bytes del intento y scope intacto, no overwrite de otros datos. Preserva historial de acciones, rechaza conflicto de mismo ID, incluye recibo en commit; selecciona codec Focus existente más compacto con equivalencia de decodificación. Fixtures de diez fronteras de fallo, readback silencioso, deriva de scope, render/sync, Focus rollback/retry; **224 aserciones V8 con adaptadores simulados PASS**, no Node/Chromium real. Añadida prueba FileReader/Storage Chromium real de fallo tardío, retry y reload. CI exacta 4/6 SUCCESS al corte: [Android Developer Edition runtime 48453477390](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477390) in_progress/pending; [Profile Counts feature tests 48453477387](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477387) completed/success; [Desktop rendered UI 48453477396](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477396) completed/success; [IG Cleaner Pro CI 48453477413](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477413) completed/success; [Android About rendered UI 48453477391](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477391) completed/success; [Insta Cleaner integrated Windows app preview 48453477378](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48453477378) completed/failure.

Límites: no transacción ACID entre pestañas ni garantía ante caída del proceso; rollback incompleto exige detener automatizaciones, preservar evidencia y recargar/reconciliar. No cuentas reales, no publicación. v120.83 estable; v120.84 retenida. Cinco gates físicos pendientes. DNS GitHub local no disponible, conector y Actions utilizados. Reentrada: completar #464 exacto y verificar gates combinados antes de merge; no atribuir aceptación física a fixtures.

## Granada Windows-first — 9-dic-2026: #461 y #462 integrados; #463 respaldo manual

**58% → 58% (7/12 P0).** #448 sigue abierto. [#461](https://github.com/michels-lab/IG-Cleaner-Pro/pull/461) integrado 887829a9 (5/5 workflows, 7/7 jobs), 63 updater tests y migración instalada 52.4 s PASS. [#462](https://github.com/michels-lab/IG-Cleaner-Pro/pull/462) exact 97cc0657722294c9d6fb23907825cf303d887ce2 integrado [a4a43bc2](https://github.com/michels-lab/IG-Cleaner-Pro/commit/a4a43bc2d29fb08d9e58e91ab8cbf73617977f08), **5/5 workflows, 7/7 jobs SUCCESS**. Guardas full typed preflight, bytes ordinarios/Focus entre awaits, revisión nueva por begin/resume y stale-token rejection; Chromium real aprobado. [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577472/job/148773375213): 63 updater tests PASS, migración Setup publicado v120.83, runtime instalado, reinstall/uninstall PASS 48.2 s. Base delta exclusivamente informes/File Steward.

**[#463](https://github.com/michels-lab/IG-Cleaner-Pro/pull/463)** exact 8c50b7b156b84177ab322920c37fa3cc7992a05e, 3 archivos +129/-14. Respaldo manual v13: conflicto Pending vacío persistido vs ausente; fence memoria/bytes durables de decisiones e historia; preservar intentos abiertos, impedir reescritura de decisión misma fecha y reducción de historial/contadores; segundo ciclo corrupto no se convierte en vacío; ampliar baseline de FileReader y no escribir campos de decisión/config ausentes. [Desktop contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437148201/job/148778850136) SUCCESS con regresiones nuevas y anteriores (45 marcas, ABA). Restantes workflows exactos pendientes al corte: [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437147951), [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437148201), [Desktop visual](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437148298), [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437148846), [Android Developer runtime existente](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437151856), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48437147944). No integrar #463 sin gates completos; no reclamar aceptación física.

Límites: preflight manual conservador rechaza rollover histórico sin prefijo retenido; escritores secuenciales todavía no son transaccionales. Native Vault no ACID entre stores ni cancelación de transacción IndexedDB en vuelo. DNS GitHub local bloqueado, connector/Actions utilizados. No acciones Instagram reales. v120.83 publicada (9 assets), v120.84 retenida. Cinco gates físicos pendientes. Main Repo: [#205](https://github.com/michels-lab/Michel-Software-Standards/pull/205) checkpoint anterior integrado fee040409e0bba0ee330e5abdd62f3174145aa71, validación [48436489709](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48436489709) SUCCESS; recibo final requiere sincronización central.

## Granada Windows-first — 9-dic-2026: #461 integrado; #462 guardas de restauración completa y resume

**58% → 58% (7/12 P0).** [#461](https://github.com/michels-lab/IG-Cleaner-Pro/pull/461) integrado en [887829a9](https://github.com/michels-lab/IG-Cleaner-Pro/commit/887829a9af4c9a6b53c4f5bda528109528872016), head exacto 5d3ebe558d2c7bb652e1fc762c3e3d521ae605b2, **5/5 workflows, 7/7 jobs SUCCESS**. [Windows 148708261200](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147170/job/148708261200) confirma 63 updater tests PASS, cuatro modos selectivos en Chromium real, migración account-scoped IndexedDB y Setup publicado v120.83 → candidato, runtime instalado, reinstall/uninstall PASS (52.4 s). Desktop visual, Android build/emulator y RLS local SUCCESS. Delta base solo informes/File Steward. Ninguna aceptación física.

**[#462](https://github.com/michels-lab/IG-Cleaner-Pro/pull/462)** head [97cc0657](https://github.com/michels-lab/IG-Cleaner-Pro/commit/97cc0657722294c9d6fb23907825cf303d887ce2), dos commits nuevos, 7 archivos +133/−15. Preflight full ahora distingue vacíos del tipo esperado y permite historia compacta vacía válida; todos los modos comparan bytes ordinarios y Focus activo en fronteras asíncronas. Cada begin/resume explícito rota revisión schema-3, impide compartir token entre renderers y rechaza stale begin/finish/abandon. Fixtures negativos nativos, UI y Chromium (audit real y drift antes de siguiente store), ocho modos. Exact CI 0/5 SUCCESS al corte: [Insta Cleaner integrated Windows app preview 48435577472](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577472) in_progress/pending; [Android About rendered UI 48435577507](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577507) queued/pending; [IG Cleaner release documentation contract 48435577444](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577444) queued/pending; [IG Cleaner Pro CI 48435577748](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577748) queued/pending; [Desktop rendered UI 48435577482](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48435577482) in_progress/pending.

Límites: #462 no integrado al corte; no aceptar CI pendiente. DNS local GitHub bloqueado (git ls-remote), connector y Actions operativos. No ACID entre almacenes ni cancelación de transacción IndexedDB en vuelo, no cuentas reales, no release. #448 abierto, cinco gates físicos pendientes; v120.83 estable (9 assets), v120.84 retenida. Reentrada: exact 97cc0657722294c9d6fb23907825cf303d887ce2, rama granada/windows-full-vault-fences-20261209; revisar gates y delta de main; corregir mismo PR si falla, integrar cuando todos pasen. Nueva regla master no requiere reserva persistente; preservado File Steward. No escritor background de esta sesión.

---

## Granada Windows-first — 9-dic-2026: #460 integrado; #461 recuperación selectiva de decisiones

**58% → 58% (7/12 P0).** [#460](https://github.com/michels-lab/IG-Cleaner-Pro/pull/460) integrado en [5557e12a](https://github.com/michels-lab/IG-Cleaner-Pro/commit/5557e12afff2f387be571295d6625b9896447514), head exacto 4aecc15f24e413781a940638ad660786a69101b7, **6/6 workflows, 8/8 jobs SUCCESS**. Delta desde base anterior solo README/documentación/progreso/File Steward. [Windows 148682536319](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966484/job/148682536319) **61 updater tests PASS**, Chromium real incluye renderer stale, recuperación interrumpida/reanudada, backup, aislamiento, instalador publicado v120.83→candidato, runtime instalado, reinstalación y desinstalación PASS (52.8 s). Android compatibilidad PASS. Ninguna aceptación física.

**[#461](https://github.com/michels-lab/IG-Cleaner-Pro/pull/461)** head [5d3ebe55](https://github.com/michels-lab/IG-Cleaner-Pro/commit/5d3ebe558d2c7bb652e1fc762c3e3d521ae605b2), dos commits nuevos, 7 archivos +247/−22. Cuatro proyecciones fijas del Vault existente: protegidos; decisiones de revisión + protected/done/meta; evidencia Pending opened/meta; historial por perfil plain/v2/v3. Requiere todos los compañeros de grupos, protección sola no acredita revisión, opened no acredita confirmación; no listas antiguas Pending, ciclos Seen/snooze o Focus selectivos, ni merges implícitos. Conflicto no vacío/malformado antes de intento; historia compacta vacía válida aceptada; recibo ordinario exactamente del scope; revisión persistente y guardas de bytes no objetivo antes/después de escrituras; rollback bajo misma revisión únicamente. Tests negativos native/UI y cuatro contextos Chromium reales en fixture pendiente. **264/264** aserciones del JS exacto vía V8/adaptadores simulados (no navegador). [Desktop contract 148708382523](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147167/job/148708382523): **63 updater tests PASS**, dos nuevos métodos con subcasos por modo, Node Vault PASS. Exact workflows 2/5 SUCCESS al corte: [Insta Cleaner integrated Windows app preview 48417147170](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147170) in_progress/pending; [Android About rendered UI 48417147166](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147166) in_progress/pending; [IG Cleaner release documentation contract 48417147162](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147162) completed/success; [IG Cleaner Pro CI 48417147167](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147167) in_progress/pending; [Desktop rendered UI 48417147182](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48417147182) completed/success.

Límites y handoff: #461 no integrado al corte, no aceptar CI pendiente, sin cross-store ACID/power-loss ni prueba física; import externo solo full, sin cambios a full existente. #448 abierto, cinco gates físicos pendientes. v120.83 estable (9 assets), v120.84 retenida, 20 issues abiertos. Sin cambios Android funcionales, acciones Instagram ni publicación. Rama granada/windows-vault-selective-decisions-20261209, exact 5d3ebe558d2c7bb652e1fc762c3e3d521ae605b2; revisar gates y delta de main, corregir mismo PR si falla, integrar si todos los aplicables pasan. Nuevo mandato master 2026-12-09 elimina reservas persistentes; no claim nuevo, se verificaron HEAD/PR y se conservó actualización concurrente de File Steward. No escritor en background de esta sesión.

---

## Granada Windows-first — 9-dic-2026: #460 cierre de replay de restauración

**58% → 58% (7/12 P0).** Reserva anterior liberada por reconciliación autorizada; nueva claim registrada en master [49ccfe18](https://github.com/michels-lab/Michel-Software-Standards/commit/49ccfe18155adb701be815f17f4ee2855a19f0e9). Reentrada en el PR existente [#460](https://github.com/michels-lab/IG-Cleaner-Pro/pull/460), sin rama funcional paralela. Head [4aecc15f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/4aecc15f24e413781a940638ad660786a69101b7), 3 commits nuevos, PR total 8 archivos +796/−164. **4/6 workflows SUCCESS** al corte. #459 permanece última integración funcional 8b6e628e. v120.83 publicada (9 assets), v120.84 retenida, 20 issues abiertos, 1 PR funcional.

Raíz de fallo: generación y modo no identificaban ciclo individual; 12 combinaciones de replay reproducidas en revisión anterior. Implementado estado schema-3 atómico con revisión 256-bit, marcador idle persistente y lectura schema-1/2; begin/finish/abandon/import requieren revisión observada, el renderer no acepta una selección stale ni avanza después de cambio de intento, no rollback sobre sucesor. Preserva generaciones y comprobación de filas durables; incluye marcador idle verificado en restore point, bloqueo de estado corrupto o activo. Focus no runnable. Pruebas negativas de 4 modos, 12 combinaciones, migración legacy, slot/account, fallo de disco terminal, import stale, UI/Chromium multi-cliente. **221 aserciones** del fixture JS con V8/adaptadores simulados sobre 9aa02b29; tercer commit solo ajustó pruebas Python. [Desktop contract exact 148682785253](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966516/job/148682785253) SUCCESS; cinco nuevas pruebas nativas identificadas individualmente PASS y Node Vault PASS. Primer head 282e8dc8 [job 148680789153](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409476092/job/148680789153) ERROR en tres fixtures por adaptador sin kwargs durable_readback; corregido, sin suprimir prueba. Exact workflows: [IG Cleaner release documentation contract 48409966615](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966615) completed/success; [Android About rendered UI 48409966517](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966517) in_progress/pending; [Insta Cleaner integrated Windows app preview 48409966484](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966484) in_progress/pending; [Profile Counts feature tests 48409966492](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966492) completed/success; [Desktop rendered UI 48409966498](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966498) completed/success; [IG Cleaner Pro CI 48409966516](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48409966516) completed/success.

Límites: #460 no integrado al corte; no certificar CI pendiente ni aceptación física. Sin ACID entre IndexedDB/localStorage/nativo ni garantía de rollback externo o power-loss; una transacción IndexedDB en vuelo no se cancela por la revisión. No downgrade runtime después de crear marcador schema-3, no borrado de estado, no cuentas reales ni publicación. DNS git clone local bloqueado; connector/Actions sí operativos. #448 y cinco gates físicos siguen pendientes. Reentrada: verificar exact 4aecc15f24e413781a940638ad660786a69101b7, resolver fallos, integrar si pasa todo; después recuperación selectiva de ledgers ordinarios sobre Vault existente. Liberar claim con handoff al cerrar sesión si quedan solo checks de lectura.

---

## Granada Windows-first — 9-dic-2026: #459 integrado y #460 recuperación independiente

**58% → 58% (7/12 P0).** [#459](https://github.com/michels-lab/IG-Cleaner-Pro/pull/459) integrado en [8b6e628e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8b6e628ea425659d56c41cdc4996104e95cd660e), head exacto 23fd2c7f35f535b13f68b8b58b9e52b5890d944a, **6/6 workflows, 8/8 jobs SUCCESS**; delta de merge solo reportes. [Windows 148498847652](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358673625/job/148498847652) **54/54 updater tests PASS**, Chromium real record comparison con procedencia de Counts divergente, sin writes ni replay, migración desde Setup publicado v120.83, runtime instalado, reinstalación y desinstalación PASS (40.6 s). Android compatibilidad SUCCESS. No aceptación física.

**[#460](https://github.com/michels-lab/IG-Cleaner-Pro/pull/460)** head [368e60dd](https://github.com/michels-lab/IG-Cleaner-Pro/commit/368e60dd90943ee4d8cfa4ea5e8d7b6c41aea78f), dos commits, ocho archivos +340/−55. Recuperación independiente explícita de audit, snapshots y Profile Counts cuando otros datos locales difieren: cuatro modos incluyendo full existente. Intención nativa schema-2 fija generación y modo; schema-1 full sigue compatible; no cambio silencioso de modo ni sustitución de generación, y captura/update siguen bloqueados hasta completar o abandonar. Preflight y merge solo del store seleccionado, readback completo del objetivo, rechazo de recibo ajeno/ordinario, guardas de scope/epoch/automation y bytes ordinarios/Focus durante independencia, no rollback ante completion incierta. No reactivar tandas ni escribir Reviewed/Protected/Pending en modos independientes. Cierre de preview explícito permite reanudar autocaptura sin abandonar intent. Tests Python, bridge, Node y Chromium real para los tres modos, conflictos, interrupción y recibos. **199/199 aserciones** JS fixture exacto vía V8/adaptadores simulados (no Node/Chromium). CI exacta al corte 0/5 SUCCESS: [Insta Cleaner integrated Windows app preview 48361453015](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453015) in_progress/pending; [IG Cleaner release documentation contract 48361453050](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453050) queued/pending; [IG Cleaner Pro CI 48361453054](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453054) queued/pending; [Desktop rendered UI 48361453029](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453029) queued/pending; [Profile Counts feature tests 48361453038](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453038) queued/pending.

Límites: #460 requiere CI exacta antes de integración. Solo historial durable, no fusión de decisiones ni recuperación selectiva de ledger ordinario, no cross-store ACID, Focus archivado no runnable, #448 abierto, cinco gates físicos pendientes. v120.83 estable, v120.84 retenida. No acciones reales, borrado de datos, nuevo Android funcional o publicación. Reentrada: verificar #460 exacto, resolver fallos, integrar con gates aplicables.


**Seguimiento exacto:** head inicial 368e60dd90943ee4d8cfa4ea5e8d7b6c41aea78f, Windows [job 148508801079](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48361453015/job/148508801079) falló después de **PASS real Chromium audit-only** con protección y Counts conflictivos conservados. El paso snapshot posterior intentó pulsar el Vault oculto tras reload de Home. No se omitió el modo ni se forzó click. [Corrección eeca7729](https://github.com/michels-lab/IG-Cleaner-Pro/commit/eeca7729b357f9aaa0ee81ff361985ddfdf35530): navegación real a Backup después de reload, espera de visibilidad, conserva los tres modos; además corrige carrera de startup: temporizador inicial llama auto() con guardas de preview/intent en lugar de run('save') incondicional. Fixture negativo preserva selección manual. **202/202 aserciones JS V8/adaptadores simulados PASS** (no Node/Chromium). Candidato actualizado 8 archivos +355/−56, exact CI 0/5 al corte; no afirmar gates de este SHA antes de ejecución. #460 sin merge ni release.



**Segundo seguimiento:** eeca7729b357f9aaa0ee81ff361985ddfdf35530 paso [Vault real Chromium 148511265854](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48362132615/job/148511265854) SUCCESS, los tres modos ejecutados, incluyendo snapshot y Counts; gate Windows integral in_progress/pending al observar. No atribuirlo al nuevo SHA. Revisión de seguridad detectó que el abandono antiguo solo verificaba digest; con modos nuevos también debe verificar modo exacto. [Candidato dcb6e08a](https://github.com/michels-lab/IG-Cleaner-Pro/commit/dcb6e08af2b685fd4009967bcb2aa1912d170b2b) valida mode al abandonar e identidad del recibo, preserva schema-1 full, rechaza abandono stale de otro modo; agrega Chromium real interrupción posterior a commit audit-only, reentrada modo bloqueado e idempotencia sin duplicado. **209/209 V8/adaptadores simulados PASS**. Exact CI 0/6 al corte. Master #180 corregido 0ddc4aab, [48362481588](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48362481588) volvió a fallar evidencia primaria ShiftMe por nuevo enlace maestro #179, tras corrección anterior #177; conservarlo como supplemental, sin alterar claims ni hitos ajenos. Recomendada revisión independiente del flujo de generación/reconciliación del dashboard (reincidencia central). No nueva release ni aceptación física.


---

## Granada Windows-first — 9-dic-2026: #458 integrado y #459 comparación por identidad

**58% → 58% (7/12 P0).** [#458](https://github.com/michels-lab/IG-Cleaner-Pro/pull/458) integrado en [e9923424](https://github.com/michels-lab/IG-Cleaner-Pro/commit/e99234246e04f9e01dd7bb344f2c08319e3c3e8f), head exacto 8f8f6254877bf7f0f8164e3923004df838581bcb, **6/6 workflows, 8/8 jobs SUCCESS**; delta de merge solo reportes. [Windows 148482666209](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176712/job/148482666209) **51/51 updater tests PASS**, Chromium real detached current evidence export ante conflicto y respaldo nativo intacto, recuperación interrumpida y bloqueada, migración desde Setup publicado v120.83, runtime instalado, reinstalación y desinstalación PASS (48.3 s). Android compatibilidad SUCCESS. No aceptación física.

**[#459](https://github.com/michels-lab/IG-Cleaner-Pro/pull/459)** head [dae63e74](https://github.com/michels-lab/IG-Cleaner-Pro/commit/dae63e74be95ca00fb51822dd07a8e6e7a607b19), ocho archivos +325/−11. Comparación explícita de evidencia actual durable con generación nativa exacta seleccionada (preview o histórica), revalidación scope/digest/token/origin, sin fallback. Conjuntos de perfiles, metadatos de revisión/snooze, pendientes importados, historial plain/v2/v3, action/audit, snapshots, Counts latest/history se indexan por identidad y bytes normalizados de registro; diferencias de orden no equivalen a pérdida de perfil, no se resuelve por timestamp ni se elige decisión más reciente automáticamente. Se distinguen ledger ausente, matching/current-only/saved-only/different, formas ambiguas/duplicadas unrecognized y Focus archive-only. Hasta 8 ejemplos de nombres validados por diferencia, sin exponer bodies ni IDs opacos. Guardas de selección, epoch, scope, recibos y lecturas durables; sin mutaciones, rotación, adopción, restore, merge o acciones de cuenta. Nuevos tests Python, bridge, Node y Chromium real de diferencia de procedencia Counts. **157/157 aserciones** JS fixture exacto ejecutadas por V8/adaptadores simulados (no Node/Chromium). CI exacta al corte 1/6 SUCCESS: [IG Cleaner Pro CI 48358098619](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098619) in_progress/pending; [Insta Cleaner integrated Windows app preview 48358098947](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098947) in_progress/pending; [Android About rendered UI 48358098647](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098647) in_progress/pending; [IG Cleaner release documentation contract 48358098567](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098567) completed/success; [Profile Counts feature tests 48358098853](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098853) in_progress/pending; [Desktop rendered UI 48358098734](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358098734) in_progress/pending.

Límites: #459 requiere CI exacta completa antes de integración. Comparación por identidad no es una reconciliación automática ni prueba de relación física. No ACID entre stores, 32 MiB, Focus archivado no runnable, #448 abierto y cinco gates físicos pendientes. v120.83 estable, v120.84 retenida. No acciones reales, borrado de datos, nuevo Android funcional ni publicación. Reentrada: verificar #459, resolver fallos y fusionar solo si gates aplicables pasan; no abrir almacenes redundantes.


**Seguimiento exacto:** candidato anterior dae63e74be95ca00fb51822dd07a8e6e7a607b19 CI general 48358098619 falló: 53/54 updater tests, fixture compacto tenía 10 slots en vez de los 11 reales; validador rechazó máscara inválida correctamente. No se debilitó validador. Corrección dentro de #459 [23fd2c7f](https://github.com/michels-lab/IG-Cleaner-Pro/commit/23fd2c7f35f535b13f68b8b58b9e52b5890d944a), fixture construido con HISTORY_FIELDS, caso negativo de slot ausente conservado; recibos UI rechazan clasificación Focus incorrecta y ejemplos en auditoría. **161/161 aserciones V8/adaptadores simulados PASS**, no Node/Chromium. Nuevo candidato ocho archivos +339/−11, exact CI 1/6 al corte. Master #178 primer intento [48358504030](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48358504030) falló por enlace maestro en evidencia primaria de ShiftMe, no por InstaCleaner; reconciliar únicamente clasificación governance_evidence conforme PROJECT_PROGRESS_STANDARD, preservando evidencia, fase, porcentaje y claim ajenos. No release ni aceptación física.



**Segundo seguimiento:** 3/6 workflows SUCCESS sobre 23fd2c7f35f535b13f68b8b58b9e52b5890d944a. [Desktop contract 148498848736](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358673556/job/148498848736) SUCCESS; **54/54 updater tests PASS**, incluidos los tres tests de comparación, fixture compacto corregido, y Node Vault PASS. [Windows 148498847652](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48358673625/job/148498847652) paso Vault en Chromium real SUCCESS; gate instalado completo in_progress/pending. Android About in_progress/pending. Master [#178](https://github.com/michels-lab/Michel-Software-Standards/pull/178) merge 1228ae3463c257b1a0397f10dffe18fdec8168b7, [48359152735](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48359152735) SUCCESS; se reclasificó solo el enlace del master #177 en governance_evidence de ShiftMe, sin modificar sus hitos, fase ni claim; confirmado en main. No nueva release ni aceptación física. Reintento de git ls-remote local sigue bloqueado DNS github.com, connector/Actions funcionan. Sin nueva regresión persistente sin resolver al corte: fixture fallido corregido y gate master reparado. Hold release intencional.


---

## Granada Windows-first — 9-dic-2026: #457 integrado y #458 exportación de evidencia actual

**58% → 58% (7/12 P0).** [#457](https://github.com/michels-lab/IG-Cleaner-Pro/pull/457) integrado en [94b05330](https://github.com/michels-lab/IG-Cleaner-Pro/commit/94b05330898f691f93cc8c4d8dbd3d3e95139237), head exacto 615e9ac53d03ad0a24678eea57688b815b496a93, **5/5 workflows, 7/7 jobs SUCCESS**; delta de merge solo reportes. [Windows 148471383394](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318/job/148471383394) **49/49 updater tests PASS**, Chromium real intent bloqueado y exportación histórica/abandono explícito sin tocar originales, recuperación interrumpida sin duplicados, migración desde Setup publicado v120.83, runtime, reinstalación y desinstalación PASS (53.8 s). Android compatibilidad SUCCESS, ninguna aceptación física.

**[#458](https://github.com/michels-lab/IG-Cleaner-Pro/pull/458)** head [8f8f6254](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8f8f6254877bf7f0f8164e3923004df838581bcb), ocho archivos +247/−24. Resuelve la carencia de exportación portátil normalizada de evidencia actual divergente sin rotación/adopción del respaldo nativo. Reusa formato existente schema 1, scope, checksum, cap, exclusión de secretos y loopback token/origin; no nuevo store. Botón explícito Export current evidence y comparación de bytes serializados por ledger (matching/current-only/saved-only/different), mantiene selección/intent. Export válido aun ante conflicto, corrupto o intent pendiente, no hereda Focus archivado de otra generación, activo permanece export-only. Lectura durable compartida con captura y guardas scope/epoch/bytes/cohorte/fingerprints/audit cache; rechaza recibos de export distintos y respuestas tardías. Exponente overflow no finito rechazado; originales inválidos intactos. Nuevos fixtures nativos/token/origin, Node y Chromium real de conflicto Counts con descarga separada e inspección en slot vacío; **135/135 aserciones** JS ejecutadas vía V8/adaptadores simulados (no Node/Chromium). CI exacta al corte 2/6 SUCCESS: [Android About rendered UI 48354176721](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176721) in_progress/pending; [Desktop rendered UI 48354176529](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176529) in_progress/pending; [Insta Cleaner integrated Windows app preview 48354176712](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176712) in_progress/pending; [Profile Counts feature tests 48354176334](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176334) completed/success; [IG Cleaner release documentation contract 48354176244](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176244) completed/success; [IG Cleaner Pro CI 48354176629](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176629) in_progress/pending.

Límites: #458 requiere CI exacta antes de integración. Comparación de serialización no prueba semántica ni hace merge, no ACID entre stores, 32 MiB, Focus archivado no runnable. #448 abierto y cinco gates físicos pendientes. v120.83 estable (9 assets), v120.84 retenida. Nuevo intento git ls-remote local bloqueado por DNS github.com; connector/Actions sí funcionan. No acciones reales Instagram, borrado de datos, nuevo Android funcional o publicación. Reentrada: verificar #458 exacto, resolver fallos, integrar si todos los gates aplicables pasan; conservar evidencia y no duplicar almacenes.


**Seguimiento exacto:** 5/6 workflows SUCCESS. [Desktop contract 148482667142](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176629/job/148482667142) SUCCESS, 51/51 updater tests incluidos los dos nuevos tests de detached export y la prueba de puente ampliada; Node Vault PASS. [Windows job 148482666209](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176712/job/148482666209) paso Vault recuperación real Chromium SUCCESS; instalador completo in_progress/pending (log completo aún no disponible, BlobNotFound). Android About [48354176721](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176721) completed/success. [Master PR #175](https://github.com/michels-lab/Michel-Software-Standards/pull/175) merge a7eb33e3769c8021be3d2d45b5bc6cbc9ea6100e, [governance 48354644098](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48354644098) SUCCESS; cambios concurrentes en claims conservados. #458 requiere CI exacta completa; no publicar ni atribuir aceptación física. Release hold intencional confirmado en .michelslab/release-request.json, no se detectó fallo repetido nuevo en este candidato que requiera revisor independiente al corte.


---

## Granada Windows-first — 9-dic-2026: integración #456 y reentrada segura #457

**58% → 58% (7/12 P0).** [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456) integrado en [7c3c5ac1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7c3c5ac1c76ff89dd77a3a5e45093f41b509a537); head probado b489c982f33e5615abcd422fc28f3697ca516e46, **6/6 workflows, 8/8 jobs SUCCESS**, delta de integración solo reportes. [Windows job 148430127530](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650/job/148430127530) **46/46 updater tests PASS**, exportación histórica exacta en Chromium, recuperación después de interrupción sin duplicados, IndexedDB por cuenta, migración desde Setup publicado, runtime instalado, reinstalación y desinstalación PASS (58.4 s). [Android 48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) segundo intento SUCCESS; primer fallo compositor no ocultado. Ninguna aceptación física ni nueva release.

**[#457](https://github.com/michels-lab/IG-Cleaner-Pro/pull/457)** head [615e9ac5](https://github.com/michels-lab/IG-Cleaner-Pro/commit/615e9ac53d03ad0a24678eea57688b815b496a93), dos commits, siete archivos +234/−20. Intent válido con generación exacta ausente/corrupta/desplazada ahora devuelve estado bloqueado sin documento restaurable; no sustituye generación, mantiene bloqueados capture/import/begin/finish/update. Permite exportar otra generación verificada y abandonar explícitamente solo el intent exacto con automatizaciones detenidas; originales y browser intactos. Intent ilegible continúa fail-closed, lectura real acotada a 4097 bytes, máximo 32 nombres de generación en todas las operaciones. Selección/preview/cooldown del Vault se invalidan por epoch A→B→A, incluyendo fallo manual previo al primer poll; nuevo scope puede capturar independientemente. Nuevos tests Python de missing/corrupt/newer, límite y lectura; fixture Chromium real de intent bloqueado con export y abandono explícito, recuperación de archivo sintético desplazado. **109/109 aserciones** en fixture JS exacto mediante V8/adaptadores simulados, no Node o Chromium. CI exacta al corte 1/5 SUCCESS: [Insta Cleaner integrated Windows app preview 48351047318](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318) queued/pending; [IG Cleaner Pro CI 48351047308](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047308) queued/pending; [Android About rendered UI 48351047334](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047334) in_progress/pending; [IG Cleaner release documentation contract 48351047629](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047629) completed/success; [Desktop rendered UI 48351047373](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047373) in_progress/pending.

Límites: #457 no integrado hasta gates exactos; no certificar tests Python/Chromium añadidos antes de su ejecución. Contenedor sin DNS github.com. #448 sigue abierto, Focus archivado no runnable, sin ACID entre stores, 32 MiB y cinco hitos físicos pendientes. v120.83 estable, v120.84 retenida. No acciones reales Instagram, borrado de datos del propietario, nuevas funciones Android o publicación. Reentrada: verificar #457 exacto, reparar fallos si existen e integrar únicamente con gates aplicables.


**Seguimiento exacto:** 4/5 workflows SUCCESS. [Desktop contract 148471391674](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047308/job/148471391674) SUCCESS, 49/49 updater tests incluidos los tres nuevos tests de intent bloqueado, inventario acotado y lectura acotada; Node Vault PASS. [Windows job 148471383394](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318/job/148471383394) paso Vault recuperación real Chromium SUCCESS; instalador completo in_progress/pending. [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047334) SUCCESS. [Master PR #172](https://github.com/michels-lab/Michel-Software-Standards/pull/172) merge b7f10d435bb92d0bc27a4cac3499ab987a936d84, [governance 48351470753](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48351470753) SUCCESS, main cambió durante primer intento y se reconcilió sin tocar reportes ajenos. #457 todavía requiere completar CI exacta antes de integración, no publicar ni atribuir aceptación física.


---

## Granada Windows-first — 9-dic-2026: #456 convergencia de validación

**58% → 58% (7/12 P0).** [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456) head [b489c982](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b489c982f33e5615abcd422fc28f3697ca516e46), no integrado al corte. Head previo a4b5b624: 4/6 workflows SUCCESS; CI y Windows fallaron el mismo test Counts (44/45 updater tests), expectativa de error obsoleta frente al rechazo de procedencia, sin atribuir PASS a Chromium/instalación. Corrección: comprobar por separado procedencia inconsistente y contenido alterado internamente consistente; preservar intención pendiente en ambos. Validación de primera generación de action log incluso si anterior ausente/vacío, IDs no blancos/únicos, timestamps válidos, orden y máximo 500, historial legado idéntico preservado. Export histórico exige schema y cantidad/tipos serializados concordantes; nuevos fixtures negativos. 88/88 aserciones de fixture JavaScript ejecutado en V8 con adaptadores simulados y 31/31 casos Python aislados de helpers cotejados con fuente exacta; no equivalen a suite instalada. CI exacta: Insta Cleaner integrated Windows app preview: [48339623650](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650) in_progress/pending; Desktop rendered UI: [48339623782](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623782) completed/success; IG Cleaner Pro CI: [48339623154](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154) queued/pending; Profile Counts feature tests: [48339623126](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623126) in_progress/pending; Android About rendered UI: [48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) in_progress/pending; IG Cleaner release documentation contract: [48339623000](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623000) completed/success (2/6 SUCCESS al corte).

**Límites:** #448 abierto; Focus evidencia export-only, límite 32 MiB, no ACID entre stores, no aceptación física; datos previos inválidos o reloj regresivo pueden detener captura sin borrar evidencia. Checkout local bloqueado por DNS github.com. v120.83 estable, v120.84 retenida. Reanudar por CI exacta #456, confirmar Windows instalado y Chromium real, integrar solo con gates verdes; completar Windows antes de Android. Sin acciones reales Instagram ni release.


**Seguimiento exacto posterior:** 4/6 workflows SUCCESS. CI general [48339623154](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154) PASS; [Desktop job 148430125841](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154/job/148430125841) 46/46 updater tests PASS incluido el test Counts que fallaba, y Node recovery PASS. [Windows 148430127530](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650/job/148430127530) paso de recuperación Vault en Chromium real SUCCESS; instalador completo al corte in_progress/pending. Android About primer intento 17 pruebas, 1 fallo: emulador no rindió píxeles Home distintos tras 12 capturas, job 148430125621; se solicitó reintento de jobs fallidos del mismo SHA, sin alterar prueba ni gates; [48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) in_progress/pending. Master checkpoint sincronizado por [PR #169](https://github.com/michels-lab/Michel-Software-Standards/pull/169), merge 97069a50870f354898635f54802774697ab1b806, governance run 48340750949 SUCCESS. No nueva integración de fuente, no release. No duplicar trabajo ni resetear CI con otro cambio mientras gates pendientes.


---

## Granada Windows-first — 9-dic-2026: #455 integrado, #456 respaldos históricos

**58% → 58% (7/12 P0).** Reconciliación del cierre anterior: [#455](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) head exacto `ad8d967c674d22209c259a2d205e1374479fe095` **7/7 workflows, 9/9 jobs SUCCESS**, merge [8ef14171](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8ef14171f5b4f198915ab3e8ff040cb6b8d4e733). [Windows job 148394970889](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848620/job/148394970889) **43 updater tests PASS**, Chromium real conflicto y restauración interrumpida/reintento sin duplicados, migración real desde Setup publicado v120.83, runtime instalado, reinstalación y desinstalación PASS (71.7 s); [Android compat](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848689) SUCCESS. Delta de main solo reportes. No aceptación física.

**Nuevo [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456)**: reutiliza rama y commit histórico 87987720; abre PR, agrega dos commits esta Granada (`491a98ff`, `a4b5b624`), total 3 commits/8 archivos +333/−11. Inventario de generaciones verificadas por cuenta/slot, export exacto digest, metadatos de archivos ilegibles retenidos; no restauración histórica directa ni cambio de selección latest. Protección del historial de acciones newest-first de 500 registros contra truncado parcial, reordenación, cambio de evidencia e IDs duplicados; permite rollover canónico y append probado. Profile Counts latest exitoso debe coincidir con fuente y aproximación del history. Importador soporta exactamente un BOM UTF-8 que el exportador Desktop real añade, conserva checksum/scope, rechaza doble BOM. Nuevas pruebas nativas, loopback, Node y Chromium real de download de generación anterior, rechazo de reemplazo del latest, inspección en slot sintético vacío y restore interrumpido del latest de dos perfiles. No se acredita ejecución de nuevas pruebas hasta CI exacta. Head `a4b5b62463fdb52a22cb26f0af50359d60710f1b`. CI al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422744) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422791) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422697) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422838) queued/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422836) in_progress/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422707) in_progress/pending.

Límites: #456 pendiente de gates, generaciones históricas export-only, contradicción preexistente de procedencia Counts o cambio de log legado malformado puede bloquear rotación; originales conservados. Sin ACID entre stores ni atestación nativa independiente, capacidad 32 MiB acotada; #448 sigue abierto. Contenedor sin DNS GitHub confirmado. v120.83 estable (9 assets), v120.84 retenida, cinco gates físicos pendientes; no acciones reales Instagram, borrados, release ni nuevas funciones Android. Reentrada: CI exacta #456, descargar/inspeccionar/restore en Chromium y migración instalada, converger únicamente con gates aplicables.

---

## Granada Windows-first — 9-dic-2026, convergencia #455 y verificación de contenido durable

**58% → 58% (7/12 P0).** [#455](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) continúa en la misma rama; sin nuevo merge. Source integrado sigue [59812036](https://github.com/michels-lab/IG-Cleaner-Pro/commit/59812036217f1f69a213f2bf81af34660fea4c22). Head anterior `bee41447`: [Windows job 148386211008](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411148/job/148386211008) native Chromium roundtrip, Node Vault, **41 updater tests PASS** incl. >8 MiB transporte loopback real; build Setup, wizard y checksum Setup publicado PASS. Step 27 FAIL: llamada watchdog 1200 segundos supera ValidateRange(1,900), por lo que NO arrancó migración. Corregido a 900 sin relajar guardia, regresión estática compara parámetros literales con rango real; comprobación directa de 5 call sites dentro de rango y 1200 rechazado. [CI general anterior](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411293/job/148386211826) SUCCESS. [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411259) intento 1 fallo píxeles Home compositor; retry solicitado y cancelado por concurrencia del nuevo head, no demuestra defecto de producto. Sin cambios funcionales Android.

**Nuevo código y QA:** preflight durable de contenido antes de intent/escrituras, fence scope/automatización por await, relectura final de filas reales audit/snapshot/counts, recibo nativo verifica contenido exacto y no solo IDs; protege savedAt original, lastImportedAt/importCount monotónicos de snapshots. Fixture Chromium real adicional: conflicto same-ID antes de intent, interrupción controlada después de commit audit, rollback solo escrituras propias y retry sin evento duplicado. Fixture offline Node se ejecuta además en CI general existente. [Commit intermedio 95d9bcc7](https://github.com/michels-lab/IG-Cleaner-Pro/commit/95d9bcc7da1952f2e87033362b485826de116570) [CI exacto general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329230076/job/148392743126) **43 updater tests PASS**, incluyendo negativas de contenido y snapshot monotonicity. Nuevo head `ad8d967c674d22209c259a2d205e1374479fe095`: tres commits esta Granada, PR acumulado 5 commits / 13 archivos +679/−64. CI exacta al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848673) completed/success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848753) completed/success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848593) in_progress/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848620) in_progress/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848689) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848586) completed/success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848658) completed/success.

Límites: CI exacta nueva incompleta, no merge ni publicación; fixture nuevo Chromium y migración desde Setup oficial no acreditados. Recibo browser-reported, no acceso nativo independiente a IndexedDB, no ACID entre stores, Focus export-only, 32 MiB acotados full document, importaciones no canónicas pueden requerir reconciliación. DNS GitHub no disponible en contenedor. Segunda opinión read-only recomendada para fixture instalador/restore y compositor; no invocada. #448 abierto, v120.83 estable, v120.84 retenida, cinco gates físicos pendientes. Sin acciones reales Instagram, borrado de datos o nuevas funciones Android. Reentrada: exact CI #455, especialmente Windows stage 27 y nuevos readbacks, corregir fallos y converger sin saltar gates.

---

## Granada Windows-first — 9-dic-2026, integración #454 y capacidad/migración #455

**58% → 58% (7/12 P0).** [#454](https://github.com/michels-lab/IG-Cleaner-Pro/pull/454) integrado [59812036](https://github.com/michels-lab/IG-Cleaner-Pro/commit/59812036217f1f69a213f2bf81af34660fea4c22), head exacto `be226f21060acc5c12e15c47b14f2d27bdfd1856`: **4/4 workflows, 6/6 jobs SUCCESS**. [Windows job 148370012053](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899529/job/148370012053) confirma native Chromium recovery PASS, 39 updater tests PASS incluidos ambos nuevos casos same-identity/rolling history. Delta de integración solo documentación/reportes. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899515), [Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899635), [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899495) SUCCESS. No release ni trabajo funcional Android.

**Nuevo código #455:** [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) `bee414472b222cc09d62b17147a5edff79ccd582`, dos commits, 10 archivos +380/−38. Amplía 8→32 MiB canónicos normalizados conservando schema-1, límites separados de documento/transporte escapado, lectura acotada y gate por slot; status compacto verificado evita descargar respaldo completo en captura automática; export compacto, backoff de reintento, fencing cuenta/automatización entre stores. Fixtures >8 MiB con transporte loopback real, rechazo de exceso, concurrencia, Focus archivado/Counts, A-B-A entre stores. Nueva QA en instalador existente: descarga Setup publicado v120.83 pin SHA256 12647b29a8d9f44e6233e661d919916f04df57b5016e15704f463b132353f5a2, arranque de ambos orígenes reales, siembra sintética localStorage/IndexedDB audit en perfiles Chrome persistentes, reopen, cambio de binario, comprobación en candidato/reinstalación/desinstalación. **No se acredita ejecución de estas nuevas pruebas hasta CI exacta.** CI al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411247) queued/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411148) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411259) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411293) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411352) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411130) in_progress/pending; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411169) in_progress/pending.

Límites: presupuesto acotado, no streaming/chunking completo, no aumento cuota Chromium, no ACID entre stores, Focus export-only. Migración de artefacto publicado a candidato con misma etiqueta v120.83, no nueva versión estable. Contenedor sin DNS GitHub; no suite completa local. Segunda opinión read-only recomendada para memoria/transportes, interrupción entre stores y fixture de migración. #448 sigue abierto, v120.84 retenida, cinco gates físicos pendientes. Ninguna cuenta real, borrado, release o nueva función Android. Reentrada: examinar exact CI #455, reproducir fallos y converger únicamente con gates aplicables; completar recuperación/aceptación Windows antes de Android.

---

## Granada Windows-first — 9-dic-2026, integración #452 y protección monotónica #454

**58% → 58% (7/12 P0).** [#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) fusionado en [b60347af](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b60347af93419b58699266f2ad3fab98efcbb1d6), head exacto `942801c129935b6d374553418f8fdefb2c662071`: **8/8 workflows, 11/11 jobs SUCCESS**. Diferencia postmerge solo reportes/documentación. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720495/job/148347999770): 37 updater tests PASS, prueba Chromium, fixture Node y etapa Setup/reinstalación/desinstalación SUCCESS. [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720294) SUCCESS; no se abrió trabajo funcional Android. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720469), [Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720261), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720471), [File Steward](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720384), [docs](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720220), [workflow histórico](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720319) SUCCESS. No nueva edición ni release.

**Nuevo código #454:** [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pull/454) `be226f21060acc5c12e15c47b14f2d27bdfd1856`, 2 commits, 3 archivos. Guardia nativa previa protegía el conjunto de usuarios pero no el timestamp Reviewed/Pending, contadores/fechas, última decisión ni eventos del mismo usuario. Protege esos datos y permite ventana canónica de 25 eventos con solapamiento verificable o rollover completamente nuevo y ordenado. Dos métodos de regresión de integración y **16 checks Python aislados PASS** sobre helpers reconstruidos con huella coincidente (4127 caracteres, FNV1a c5996676), no suite completa Windows. CI exacta: [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899529) in_progress/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899515) completed/success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899495) in_progress/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899635) completed/success. No fusionar sin gates. #448 sigue abierto. v120.83 estable, v120.84 retenida; sin aceptación física. Límite de 8 MiB, restauración no ACID, Focus export-only, migración real desde versión anterior y reconciliación de historiales ambiguos pendientes. Contenedor sin DNS GitHub; BITACORA_CLAUDE_ES.md no encontrada (404, árbol recursivo sin ruta de analista). Segunda opinión read-only recomendada para diseño de recuperación de cuentas grandes/restore interrumpido, sin alterar claims ni gates. Ninguna acción real sobre Instagram ni datos del propietario. Reentrada: exact CI #454, logs de fallos si existen, integrar solo si corresponde y completar #448 antes de Android.

---

## Granada Windows-first — 9-dic-2026, corrección y convergencia #448/#452/#453

**58% → 58% (7/12 P0).** Reapertura tras liberación del claim maestro. [#453](https://github.com/michels-lab/IG-Cleaner-Pro/pull/453) integrado `1c2735483700cb7e0de66ef9b34246406e26f08c`: dos bloques gestionados exactos 2026-12-09.3, texto no gestionado intacto, [File Steward exacto SUCCESS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48315539116), se añadieron rutas y comprobación de paridad al workflow existente. Un PR abierto (#452), sin release.

**Corrección raíz #452:** el head previo 0f49ea67 tenía 6/7 workflows SUCCESS; [job 148335273123](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48313121499/job/148335273123) confirma que Vault sí guardaba, selector genérico [data-status] coincidía también con igcInstagramCloudStatus. [Job 148340919589](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48314714464/job/148340919589) avanzó a restore pero la recarga destruyó contexto de lectura; se espera navegación real. [Job 148342188854](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48315077448/job/148342188854), head 20595a17: **prueba Chromium real PASS** (artefacto nativo, puente loopback, captura, fresh context, restauración de revisiones/auditoría/snapshots/Profile Counts, recarga, Focus no activado, recibo nativo); **37 Python updater tests PASS**. Falló luego nuevo fixture Node por comparación estricta entre realms vm; se normaliza payload sin relajar reload/receipt. Android compacto compositor volvió a fallar en 20595a17; reintento cancelado al avanzar head. File Steward anterior cancelado por grupo global, reintento 403; se separa grupo por PR.

**Nuevos entregables:** decodificación estricta de historial plano/v2/v3 y guardas contra pérdida de identidad; recuperación Profile Counts latest + mediciones históricas usando stores originales, no overwrite de conflictos ni degradación; respaldo manual v13 owner/account/generation + baseline antes FileReader, protección ante A-B-A y reemplazo de revisiones, confirmación explícita para viejo respaldo nominal sin owner; recaptura periódica durable aunque RAM no cambie; guardas contra contenedores vacíos; selector Vault único y gate Chromium adelantado; fixture instalador real con seis generaciones sintéticas verificadas (tres por slot) al instalar/reinstalar/desinstalar. Candidato combinado `942801c129935b6d374553418f8fdefb2c662071` incluye main `cf4544847a4c5736c88edb95e2b35a0eb5d6f8d2`. Seis commits de recuperación en esta Granada, uno adicional de gobierno integrado. **42+30 aserciones PASS** en adaptadores V8 exact source, no sustituye Node/Chromium. CI exacta al corte: 4/8 workflows SUCCESS; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720495) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720261) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720294) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720220) success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720384) success; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720319) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720471) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720469) success. Vault step final: [{"job":148347999770,"status":"completed","conclusion":"success"}]. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/942801c129935b6d374553418f8fdefb2c662071/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: Exact final combined CI and installed recovery fixture pending; preceding Chromium round-trip and 37 tests not transferable. Previous Android emulator compact screenshot failed again, exact retry was cancelled by newer candidate; final compatibility mandatory, no Android feature work. Recovery 8 MiB aggregate normalized payload cap blocks very large accounts (no silent truncation), no cross-store ACID, Focus export-only, browser readback client-reported; old manual backup still existing sequential writers (scope/preflight hardened), named unbound older backup requires matching handle + explicit confirmation; existing local owner fingerprint not independent authentication. Same-version installer fixture not previous-version actual migration, no actual CCleaner or physical owner accounts, no release. #448 sigue abierto, v120.83 estable y v120.84 retenida. Reentrada: revisar SHA combinado completo, logs de fallos y seis generaciones en instalador; converger #452 solo con gates aplicables; resolver capacidad/reinstalación previa y aceptación física Windows antes de funciones Android.

---

## Granada Windows-first — 9-dic-2026, continuación #448/#452

**58% → 58% (7/12 P0).** [#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) continúa, no merge ni release. Head previo `18489e49501d5f31f522751705c5c3a85a5f2e07`: 6/7 workflows SUCCESS, [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944357/job/148289241828) 29 tests del actualizador y fixture Node PASS; [Android](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701) compact 17/1 fallo: no frame Home enfocado/distinto tras 12 capturas; [reintento exacto](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701/job/148307116842) mismo fallo, build/install OK. No relajar gate ni abrir Android funcional. Intermedio `c8a4fc1bfd93db9a777adb7fa8eb88c1bf0ebe17`: [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48305710868/job/148309460646) workflow SUCCESS, 31 tests actualizador y fixture Node PASS, incluidas nuevas regresiones de importación JSON y Focus/audit; no acreditar al head final.

Candidato final `0f49ea67077b2c7f62f7256378e178f3d710432a`: cinco commits de esta sesión, 9 archivos, +756/−46. Importación validada JSON con SHA-256/schema/scope/duplicados y adopción nativa previa a restaurar; archivo Focus export-only; auditoría y snapshots históricos mediante stores IndexedDB existentes y guardas de identidad; intención de restauración durable, reentrada explícita, bloqueo de rotación/actualizador hasta readback o abandono explícito; pérdida de respuesta final no deshace escrituras; requests acotadas; prueba real Chromium con artefacto nativo y puente local, sin red externa. **34 aserciones PASS** en adaptador V8 sobre script exacto y sintaxis de dos hooks PASS. CI exacta al corte: 2/7 workflows SUCCESS; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310920) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310793) success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310834) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310878) in_progress; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310812) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310753) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310717) in_progress. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0f49ea67077b2c7f62f7256378e178f3d710432a/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: No cross-store ACID transaction: durable restore intent supports explicit retry; browser readback is client-reported, not native independent attestation. Focus evidence export-only (not runnable cohort restore). Audit and relationship snapshot IndexedDB covered in candidate, counts/measurement DB and complete workspace coverage pending. 8 MiB payload cap can block very large histories; no partial silent capture. Signed-in legacy restricted, existing local identity not independent authentication; no actual cache cleaner/reinstall or physical owner evidence. Repeated Android compositor compatibility failure not waived; no Android feature work, real account actions, release or actual data cleanup. #448 abierto; v120.83 estable y v120.84 retenida. Un PR abierto (mismo #452), no nuevas ramas funcionales. Reentrada: validar head exacto, leer fallos y reparar causa sin saltar a Android; completar Profile Counts y gates de recuperación/reinstalación/owner. No confundir anterior CI con final.

---

## Granada Windows-first — 9-dic-2026

**58% → 58% (7/12 P0).** [#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450) + [#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451) integrados mediante `c944f6e5575f9bc1ccaa9723b2e40d676bfa38d9`, candidato combinado `51700cc4293550c9515cefd26b205562e8ffe4de` **6/6 workflows SUCCESS**, incluido [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334422); #451 figura merged por ancestría. Windows-first según mandato maestro 2026-12-09; ninguna función Android nueva.

[#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) para #448, head `18489e49501d5f31f522751705c5c3a85a5f2e07`, 8 archivos, +543/−8. Extiende Vault y respaldo del actualizador: tres generaciones validadas por slot/owner/account, staging exclusivo, checksum y lectura posterior, guardas de datos vacíos/parciales, identidades faltantes, revisión obsoleta y claves sensibles; vista previa/exportación, restauración explícita solo de ledgers vacíos/idénticos con rollback verificable best-effort. **15/15 aserciones del script exacto en entorno V8 simulado PASS**, seis métodos Python y fixture UI Node agregados, ejecución completa pendiente. Exact CI al corte: **5/7 workflows SUCCESS**; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299950139) success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701) in_progress; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944383) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944357) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944320) success; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944351) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944396) success. No fusionar hasta pasar todos los gates. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/18489e49501d5f31f522751705c5c3a85a5f2e07/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: Polling 10s not synchronous durability; signed-in legacy intentionally blocked; known allowlist/credential-key guards, not independent auth or encrypted backup; refuses intentional reduction pending reconciliation; restore best-effort rollback, no full transaction or import of exported recovery, no active Focus/IndexedDB backup or installed cleanup/reinstall acceptance. No Android feature work, release, owner data cleanup or live Instagram actions. #448 sigue abierto. v120.83 estable, v120.84 retenida. #416 y cinco gates físicos pendientes. 2→1 PR abiertos. Reentrada: exact CI #452; resolver fallos si aparecen; completar protección del estado Focus/IndexedDB, restauración transaccional y round-trip del export, aceptación instalada, preservar claims. No saltar a Android.

---

## Granada GRANDE 9-dic-2026 — convergencia #449/#450/#451 y auditoría de recuperación

**58% → 58% (7/12 P0).** [#449](https://github.com/michels-lab/IG-Cleaner-Pro/pull/449) integrado `a934a456dacb83bda7e75468feb1945f69fb8514`; exact head `0da3ba7f150d40ea52ce6b6d678f1be166d4d976`, **7/7 jobs, 5/5 workflows SUCCESS**, [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289820142/job/148254022821), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289819781), [Android render](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289819785). Delta previo solo reportes/documentación; protección de visitas y pausas, no cambio de límites.

[#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450) y [#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451) reconciliados en candidato combinado `51700cc4293550c9515cefd26b205562e8ffe4de` sobre merge #449. Se verificaron 11 blobs exactos disjuntos, ambos heads originales como padres, sin force-push. **1/6 workflows SUCCESS** al corte; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334481) queued; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334390) queued; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334483) queued; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334422) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334389) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334541) success. No fusionar ni cerrar #451 hasta validar combinación y ancestría. La ejecución histórica Developer es un workflow existente, no nueva edición ni publicación.

[#448 auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/issues/448#issuecomment-7549641493): backup del actualizador excluye localStorage; backup HTML manual no cubre todas las bases IndexedDB y la restauración escribe ledgers secuencialmente; exportación cloud Android excluye datos locales no sincronizados. Reutilizar contratos existentes y recuperación local por owner/account_key; no se implementó #448 ni se ejecutó limpieza real. 3→2 PR abiertos; 20 issues observados al inicio (sin cierres). v120.83 estable, v120.84 retenida; #416 y cinco gates físicos siguen pendientes. Sin acción real, borrado ni nueva release. Reentrada: verificar los seis workflows del candidato exacto; si todos pasan, integrar y confirmar #451 por ancestría; después #448.

---

## Granada GRANDE 9-dic-2026 — CSV integrado, pausas durables, Focus y aislamiento Windows

**58% → 58% (7/12 P0).** [#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446) exact head `df386f34ce5c96bd7a04ecec501df5477ca174a2`, **7/7 jobs cinco workflows SUCCESS**, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139829), [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139990), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139863). Integrado `2c16183644fd57429a7336d6069e102e39e21c62`; delta previo solo documentación/file governance. Protege CSV restaurado, no atribuye aceptación física.

[#449](https://github.com/michels-lab/IG-Cleaner-Pro/pull/449): protección de visitas/pausas persistidas contra JSON duplicado, mapa obsoleto y staging fijo; compara estado previo y token al publicar, mantiene límites/ritmo del propietario. Inicial [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289142458/job/148251681866) 10/11 pacing tests, un NameError por import faltante de finish_visit; corregido y reconciliado con #446. [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289820142/job/148254022821) **cinco regresiones nuevas PASS**, 350 ejecuciones de tests en job. Head `0da3ba7f150d40ea52ce6b6d678f1be166d4d976`: 2/5 workflows SUCCESS observed. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0da3ba7f150d40ea52ce6b6d678f1be166d4d976/docs/audits/2026-12-09-pacing-journal-preservation.md).

[#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450): ambas fuentes HTML activas ligan versión raw observada a clave/owner/profile/generation antes de guardar, eliminar, confirmar, snooze y reabrir; confirmación explícita relee bytes y scope. Import rechaza baseline obsoleto antes de alterar otras decisiones; reset explícito actualiza baseline. CI inicial [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289636499/job/148253383737) detectó fixture que reasignaba A→B sin leer B; corregida para exigir rechazo y carga explícita. [Segundo CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48290165901/job/148255242196) prueba diccionario y regresiones nuevas de cohortes PASS en ambos HTML; luego falla fixture standalone que inyectaba identidad después de leer. Carga explícita de scope y protección adicional de modales legacy y reapertura directa. Head `edfce181af3c7439a88f9c7064fc13a0d91969cc`: 0/6 workflows SUCCESS observed; exact-head CI pendiente, no acreditar resultados de c73b73e. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/edfce181af3c7439a88f9c7064fc13a0d91969cc/docs/audits/2026-12-09-focus-observed-cohort-fence.md).

[#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451): diagnóstico, arranque normal y smoke comparten comprobación read-only de seis rutas UI/browser/robot, alias y hardlinks, nesting, tipo inválido; staging UI exclusivo. Cuatro regresiones nuevas, hardlink sintético y resolución simulada; no se abren cuentas reales. Head `83b98ad76cddf4145bd6a5edf5bd8932cbe82cdf`: 1/4 workflows SUCCESS observed. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/83b98ad76cddf4145bd6a5edf5bd8932cbe82cdf/docs/audits/2026-12-09-windows-isolated-path-admission.md).

1→3 PR abiertos (uno integrado, tres nuevos); 19 issues, tres líneas funcionales activas: no abrir más sin convergencia. v120.83 estable nueve activos, v120.84 retenida; #416 y cinco gates físicos siguen pendientes. Las guardas detectan cambios observables, no CAS atómico multiproceso; Focus no transacciona todos los ledgers independientes. No acción Instagram/Supabase real, nueva edición, release, migración ni borrado.

---

**Cierre de convergencia, 9-dic-2026:** [#447](https://github.com/michels-lab/IG-Cleaner-Pro/pull/447) integrado `841084db5b99b23e1a660d4d5b758fae8f574466` tras **6/6 jobs tres workflows SUCCESS** en `3f7c370662d8a28d0b7b55cd56ed4af41070f414`; [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287075516/job/148244543276) 17/17 ambos tamaños, prueba mismatchCannotActivateDifferentAccount ampliada ejecutada, cuatro capturas reales, [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287075460) PASS. El delta previo era solo documentación/file governance; el merge no crea una nueva edición. [#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446) conserva cinco blobs, reconciliado sin force con #447, head `df386f34ce5c96bd7a04ecec501df5477ca174a2`, exact combined CI pendiente al registro; anterior cinco regresiones PASS, frame Android fallido con reintento lanzado, Windows pendiente. No atribuir pruebas previas al nuevo head. 1→1 PR abierto (3 integrados, 3 nuevos), 19 issues; 7/12 P0 (58%), v120.83 estable/v120.84 retenida. Sin operación real, publicación ni aceptación física. Este cierre reemplaza el estado pendiente previo de #447.

**Cierre adicional 9-dic-2026:** [#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446) head `829bd401933f731b93442c798199d44b2b1b91e8`: [cinco nuevas regresiones PASS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287018386/job/148244319718), 345 ejecuciones de tests en el job de contratos; CI general y Desktop render PASS. [Android compacto](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287018339/job/148244320954) 17 tests, 1 fallo: no obtuvo frame Home enfocado/válido en 12 intentos; razón exacta de focus/frame/píxeles no aislada. Reintento único exact-head aceptado; 3/5 workflows SUCCESS al cierre. No merge con gates pendientes. [#447](https://github.com/michels-lab/IG-Cleaner-Pro/pull/447) head `3f7c370662d8a28d0b7b55cd56ed4af41070f414`: 3/3 workflows SUCCESS al cierre, conservar QA instalada obligatoria. Progreso 7/12, hold intacto. Si segundo fallo visual, instrumentar diagnóstico diferenciado antes de repetir. No trabajo de asistente en segundo plano.

## Granada GRANDE 9-dic-2026 — diarios integrados, evidencia Android, restauración CSV y preservación de sesión cifrada

**58% → 58% (7/12 P0).** [#444](https://github.com/michels-lab/IG-Cleaner-Pro/pull/444), exact head `77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61`: Android falló por captura Home idéntica a otra superficie; único reintento exacto [48283080797](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48283080797) PASS; todos los **7/7 jobs cinco workflows SUCCESS**, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48283080716). Integrado `fe5c9196dd40bb3ebbe972403c79a615bb21bb6c`; delta previo exclusivamente documentación/file governance.

[#445](https://github.com/michels-lab/IG-Cleaner-Pro/pull/445): defecto de captura confirmado por duplicado, causa exacta del compositor no comprobada. Nueva transición Home→About en misma actividad, focus y frame commit, diferenciación de contenido, verificador de píxeles RGB decodificados; prueba de diferencia de metadata. CI inicial detectó literal estático antiguo en android-contract.py, corregido sin bajar gates. Exact head `a5175cbd7ffd314ea4ea048afbcea450f7d99b3c`, **7/7 jobs cuatro workflows SUCCESS**; [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48285996074/job/148240699751) 17/17 ambos tamaños, cuatro capturas y nueve tests del verificador; integrado `fb1fedb7fc40ad145e77609e913f7735aba492c4`. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/fb1fedb7fc40ad145e77609e913f7735aba492c4/docs/audits/2026-12-09-android-focused-frame-evidence.md).

[#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446): reproducido sobrescrito de CSV restaurado por diccionario obsoleto y staging fijo/clave perfil discordante. Validación de índice previo y token durante staging, temp exclusivo, commit antes de promover mapa, rechazo de schema/clave erróneos; Collector comprueba también antes de archivar/confirmar y finalizar. **8/8 Python local** (2 reproducciones anteriores + 6 regresiones), fragmentos exactos por FNV1a 43e4834b / 362e5d5b. [Cinco nuevas pruebas en CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287018386/job/148244319718) PASS (incluida restauración durante observación simulada). Head `829bd401933f731b93442c798199d44b2b1b91e8`, 3/5 workflows SUCCESS al registro; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/829bd401933f731b93442c798199d44b2b1b91e8/docs/audits/2026-12-09-profile-counts-index-drift.md). No CAS ni transacción interarchivo.

[#447](https://github.com/michels-lab/IG-Cleaner-Pro/pull/447): vault rechazaba propietario ajeno solo al leer después de sobrescribir, guardado fallido podía abandonar sesión activa. Validación antes de escritura y tras descifrado; commit comprobado y rollback best-effort, lock dentro del proceso; Add/Switch rechaza abandonar sesión si respaldo falla, Sign out conserva semántica explícita separada. Prueba instalada existente ampliada con tokens sintéticos y commit=false, verifica conservación y cero red. Head `3f7c370662d8a28d0b7b55cd56ed4af41070f414`, 1/3 workflows SUCCESS al registro; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/3f7c370662d8a28d0b7b55cd56ed4af41070f414/docs/audits/2026-12-09-android-vault-preserve-session.md). No afirmar runtime nuevo hasta CI exacta.

1→2 PR (dos integrados, tres nuevos, dos reconciliados pendientes); 19 issues, v120.83 estable nueve activos, v120.84 retenida, #416 y cinco P0 físicos pendientes. Sin nueva edición publicada, release, operación real Instagram/Supabase, borrado ni migración. El workflow legacy de QA Android aislado se ejecutó por triggers existentes; no constituye nueva edición. No aceptación física.

---

## Granada GRANDE 9-dic-2026 — instantáneas, re-audit Windows e integridad de diarios

**58% → 58% (7/12 P0).** [#442](https://github.com/michels-lab/IG-Cleaner-Pro/pull/442) integrado `86a54b32218004c2556af4e0e1e20d973ad93def`, exact head `82b349bbd84403332fd511c56e97ce8969b7aa49`, **7/7 jobs cinco workflows SUCCESS**, [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48202445871), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48202445666). Instantáneas validadas por cuenta, evidencia histórica no actual, rollback de admisión y Stop.

[#443](https://github.com/michels-lab/IG-Cleaner-Pro/pull/443) anterior `33a7ec0` falló [Windows re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48203007651/job/147959831155), 10 errores/23 tests por comparación mixta de metadatos de descriptor y ruta. Reparación: tokens de ruta completos, descriptor compatible con Windows, verificación de identidad/longitud tras cerrar, staging único, rechazo de cola CR incompleta. 8/8 Python local (prefijo exacto 11685 caracteres, FNV1a 86e42d29), tres regresiones repo. **7/7 jobs cinco workflows SUCCESS** en `3c11adc8a926e48b00869a87a41addcaf44449f7`, [Windows instalado y re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48281640256), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48281639999). Integrado `dcb665d8fa551d376acea1afb7229abbdb24f5c0`.

[#444](https://github.com/michels-lab/IG-Cleaner-Pro/pull/444): reproducidos JSON last-wins ocultando click_intent y staging fijo sobrescrito. Rechazo de claves duplicadas/valores no finitos/lectura inválida; staging exclusivo fsync, preservación de bytes ante fallo. 8/8 Python local (dos reproducciones previas y seis comprobaciones; fragmento 2041 caracteres FNV1a d88ca0c8); tres nuevas regresiones repo (incluida admisión ActionRobot sin iniciar worker real). Head inicial `040b223744ac1e2e040819ecce6aa2b02a9401c3`, tres blobs reconciliados sin force con #443, nuevo head `77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61`; CI combinada pendiente, no acreditar mezcla por runs anteriores. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61/docs/audits/2026-12-09-action-json-evidence.md).

2→1 PR, 19 issues observados; v120.83 estable (nueve assets verificados), v120.84 retenida; #416 y cinco P0 físicos siguen pendientes. Sin nueva edición, release, acción real Instagram/Supabase, borrado ni migración. Tokens y staging no son CAS atómico multiproceso. QA física del propietario no acreditada.

---

## Granada GRANDE 8-dic-2026 — auditoría integrada, evidencia de instantáneas y recuperación de re-audit

**58% → 58% (7/12 P0).** [#441](https://github.com/michels-lab/IG-Cleaner-Pro/pull/441) integrado `ed81354fd48fd8610a776345c248aa11ee999347` tras **9/9 jobs seis workflows SUCCESS** del head `cc9326349c4ca46e272ad1cce572fb8b8d42fd1c`. [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48200626495/job/147951722828) PASS, [contrato Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48200626470/job/147951727789) PASS (durabilidad, tandas congeladas, A-B-A y chunks), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48200626477) SUCCESS. Delta previo solo documentación/file governance.

[#442](https://github.com/michels-lab/IG-Cleaner-Pro/pull/442) head anterior `035cb7b7bb5e2576e0adb5bed719a2ea02be7625`: **5/5 workflows SUCCESS**, [15/15 instantáneas + 4/4 localhost](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48200642952/job/147951784657), las siete regresiones nuevas ejecutadas, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48200643029) PASS. Cuatro blobs reconciliados sin force sobre #441, head `82b349bbd84403332fd511c56e97ce8969b7aa49`; [Profile Counts combinado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48202445871) SUCCESS, demás gates pendientes a última consulta. No se acredita combinación por pruebas anteriores.

[#443](https://github.com/michels-lab/IG-Cleaner-Pro/pull/443) head `33a7ec0a861803a25e459a0e74107e925ee18666`: defecto anterior de mark_attempt reproducido en Python, instancia vieja modifica recibo tras reemplazo, dos instancias cargadas duplican recibos y hacen journal inválido. Reparación: manifiesto nuevo ligado al filename scope, targets validados antes de reemplazar, fingerprints de manifiesto/recibos en admisión y durante trabajo, O_APPEND sin O_CREAT en existentes y O_EXCL para primer recibo, fsync antes de progreso. CSV histórico truncado no se prolonga ni publica; strict schema/shape en seed/read, header y cola en append. Continue requiere ID/cohorte exactos y prefijo de recibos no revertido. **11/11 pruebas Python locales** (dos reproducen defecto previo, nueve prueban reparación) sobre módulo íntegro reconstruido desde GitHub y verificado por Git blob `151b278531abfd2040e50d1656968f991a89abda`; seis nuevas regresiones en suite repo, incluida integración Collector, CI exacta pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/33a7ec0a861803a25e459a0e74107e925ee18666/docs/audits/2026-12-08-reaudit-journal-archive-admission.md). No CAS atómico entre procesos; manifests legacy path-only; CSV sin LF final se rechaza, interior validado al leer/seed, no scan completo por append. No cambio de ritmo, navegación ni operación real.

2→2 PR (uno integrado, uno nuevo, dos reconciliados), 19→19 issues. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos; v120.84 retenida, #416 y cinco gates físicos P0 pendientes. Sin nueva edición, release, acción Instagram, modificación real Supabase ni borrado de datos.

---

## Granada GRANDE 8-dic-2026 — transporte Android integrado, auditoría por bloques y procedencia de instantáneas locales

**58% → 58% (7/12 P0).** [#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) integrado `852c19371af552deda2c55d3ad33b2f446b2d9e3` tras **7/7 jobs cuatro workflows SUCCESS** en `eaa373e1a6082ce4d458c8b7316a2660bf12b2b7`; [Android instalado 17/17 ambos tamaños](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48198739838/job/147945275245), CI general, Desktop render y guard read-only histórico SUCCESS. Delta previo únicamente documentación/file governance.

[#441](https://github.com/michels-lab/IG-Cleaner-Pro/pull/441) `58b09ac15773b1c8792899350135fbc2963eddc4`: [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48198759231/job/147945318751) PASS (denegación lectura primaria, recuperación explícita); [contrato Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48198759383/job/147945320964) FAIL por fixture positivo sin callback de disponibilidad. Reparación: fixture exige estado listo y mantiene guard A-B-A; producción comprueba disponibilidad y scope antes/después de cada bloque de 500 eventos, deniega comienzo y continuación cuando historial desconocido, evita estadística falsa. **13 aserciones V8 de fuente PASS**; no cancela petición ya enviada. Siete blobs reconciliados contra #440, sin force; head `cc9326349c4ca46e272ad1cce572fb8b8d42fd1c`, CI combinada pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/cc9326349c4ca46e272ad1cce572fb8b8d42fd1c/docs/audits/2026-12-08-audit-primary-read-admission.md).

[#442](https://github.com/michels-lab/IG-Cleaner-Pro/pull/442): inspección base `8153da50a5e313392ef26fdd55a8d2b78d85cbd3` y colisión de bytes NUL reproducida; validación de namespace mantiene hash histórico válido, rechaza identidades ambiguas. Instantáneas locales verifican schema, read_only, usuario canónico, fecha con zona, listas únicas y diferencias contenidas en listas fuente (sin recomputar por nombres frente a IDs estables). JSON duplicado y scope ajeno rechazados sin reescribir; nuevas capturas incluyen digest de namespace, las anteriores válidas sin digest quedan históricas/path-only, no actuales. Reemplazo de archivo con mismo handle no certifica captura del proceso; fallo de admisión restaura owner/counters/worker/stop anteriores y commit local respeta Stop. **40/40 aserciones Python reales** sobre fragmento exacto de 3405 caracteres (FNV1a 6596b074) en `8bf50a1331ff4cabc66e56feecae993523465a48`; siete nuevas regresiones de suite, incluida ruta HTTP localhost, pendientes de CI. Cuatro blobs reconciliados contra #440 sin force, head `035cb7b7bb5e2576e0adb5bed719a2ea02be7625`. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/035cb7b7bb5e2576e0adb5bed719a2ea02be7625/docs/audits/2026-12-08-live-snapshot-provenance.md). Sin cambios de navegación, ritmo, credenciales, acciones Instagram o política cooldown; no CAS de archivos multi-proceso ni autenticidad criptográfica.

2→2 PR (uno integrado, uno nuevo, dos reconciliados), 19→19 issues, sin claims ajenos observados. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos; v120.84 retenida, #416 y cinco P0 físicos pendientes. No nueva edición, release, operación real ni borrado/migración.

---

## Granada GRANDE 8-dic-2026 — aislamiento de importaciones integrado, recuperación del historial primario y guard Android

**58% → 58% (7/12 P0).** [#439](https://github.com/michels-lab/IG-Cleaner-Pro/pull/439) integrado `b114f08d4455be1bf1e771de655f3031d307e452` tras **7/7 jobs cinco workflows SUCCESS** en `35b13d63c97f1a9092ecc279c9cf200e54c2cd46`. [122/122 Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197185934/job/147939922160) y [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197185608) PASS. Delta previo solo documentación/file governance.

[#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) `2b6a1371ae999f0458388906c616fcb51ce6501d`: [Android público instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197317138/job/147940381067) **17/17 en ambos tamaños**, incluidos los dos métodos nuevos de fencing REST; CI general y Desktop render SUCCESS. [Workflow legacy read-only](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197317071/job/147940380678) FAIL: la protección de escritura seguía denegando antes de red, pero devolvía error de sesión en vez del veto explícito esperado. Corregida precedencia de política en todos los puntos de mutación y raw, un guard compartido, sin nueva edición. Reconciliados cinco blobs contra #439 sin force, head `eaa373e1a6082ce4d458c8b7316a2660bf12b2b7`; [CI Android combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48198739838) pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/eaa373e1a6082ce4d458c8b7316a2660bf12b2b7/docs/audits/2026-12-08-android-request-scope.md).

[#441](https://github.com/michels-lab/IG-Cleaner-Pro/pull/441): reproducción aislada real del código `8845778e28ff8316bf3bc69c3f89cf453604ccb8`, una fila primaria durable, lectura denegada y fallback ausente => ready=true, cero filas publicadas. Reparación: lectura primaria validada como requisito de hidratación; ante fallo de escritura, lectura independiente antes de aceptar fallback, rechazo de IDs contradictorios, historial desconocido en Audit/Sync, veto de push desconocido y recarga explícita. Tanda congelada no se abre/completa/cancela con evidencia inaccesible; bytes preservados y recuperación explícita. **103+85+4 = 192 aserciones PASS** en adaptadores V8 de fuente; no equivalen a Node/Chromium real. Regresión real Chromium ampliada y prueba de push en suite cloud. Seis blobs reconciliados contra #439 sin force, head `58b09ac15773b1c8792899350135fbc2963eddc4`; [CI Chromium combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48198759231) pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/58b09ac15773b1c8792899350135fbc2963eddc4/docs/audits/2026-12-08-audit-primary-read-admission.md). Ante lectura primaria denegada, Audit queda indisponible aunque fallback legible; escritura fallback continúa si lectura independiente válida. No lock atómico entre ventanas/almacenes, ni migración, ni borrado.

2→2 PR (uno integrado, un nuevo, dos reconciliados), 19→19 issues, cero claims ajenos observados. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos; v120.84 retenida, #416 y cinco P0 físicos pendientes. No nueva edición, publicación, operación Instagram ni modificación de Supabase real.

---

**Cierre de convergencia (misma Granada, 8-dic-2026):** [#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) integrado `b6b92a3eea86261d489c55135760c5b8cf394915` tras **9/9 jobs seis workflows SUCCESS** en `84a19a5941d8aed959cd14d6438a05729725b373`, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862850) y [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862817/job/147935351118) PASS. [#439](https://github.com/michels-lab/IG-Cleaner-Pro/pull/439) reconciliado sin force preservando tres blobs, head `35b13d63c97f1a9092ecc279c9cf200e54c2cd46`, [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197185640) pendiente. [#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) cinco blobs preservados sobre #438, anterior Android build y RLS PASS; [contrato estático](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196784613/job/147938554560) falló por expectativa histórica 15 pruebas; nueva suite exige 17, se corrige aserción y se exigen ambos métodos nuevos, sin quitar gate. Head final `2b6a1371ae999f0458388906c616fcb51ce6501d`, exact combined CI pendiente. **2→2 PR, dos integrados, dos nuevos/reconciliados**, 19→19 issues; 7/12 P0, release hold intacto. No aceptación física ni release. Este cierre sustituye los estados pendientes anteriores de #438.

## Granada GRANDE 8-dic-2026 — integración Profile Counts, aislamiento de transferencias y transporte Android

**58% → 58% (7/12 P0).** [#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) integrado `1ed6335f57e304f0c4598d6380971b15295bb2b4` tras **7/7 jobs de cinco workflows SUCCESS** en `1767d7e3265b39fafe7d5b4610a9c667060ecd2b`, incluyendo [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565939). Delta previo únicamente documentación/file governance.

[#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) anterior seis workflows SUCCESS, incluida regresión real IndexedDB. Reconciliado con #437, seis blobs preservados sin force, nuevo head `84a19a5941d8aed959cd14d6438a05729725b373`; **5/6 workflows combinados SUCCESS**. [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862817/job/147935351118) PASS: aborto atómico ante conflicto, replay idempotente, recarga con historial desconocido; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862850) pendiente. No se acredita combinación por CI anterior.

[#439](https://github.com/michels-lab/IG-Cleaner-Pro/pull/439) `1657c96f80e1baf222cefa0348a6f88c8a1ab11b`: defecto reproducido en método Python aislado: begin_import de B reemplazaba transferencia de A. Staging separado por owner/account exactos, token ASCII válido, consumo exclusivo de scope tras admisión; ocho scopes pendientes máximo sin expulsión de otros, reinicio explícito del mismo scope conserva semántica previa. [122/122 pruebas Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196142912/job/147936327308) PASS, incluidas dos regresiones nuevas; CI general, Desktop render y Android About SUCCESS, Windows pendiente (4/5). Sin cambios a navegación, ritmo, verificación o acciones Instagram; staging sigue efímero. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1657c96f80e1baf222cefa0348a6f88c8a1ab11b/docs/audits/2026-12-08-profile-counts-staged-scope.md).

[#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) `9021b6e968ccbcaabe30eaf4839e2611f231135f`: ruta REST y bearer antes dependían de estado mutable y 401/403 podía reintentar usando otra identidad. Captura owner/profile/epoch, scope antes de ruta/payload, token congelado, renovación solo mismo contexto, rechazo de respuesta tardía A-B-A y copia de JSON upsert sin mutar caller. Dos pruebas offline Android con transporte inyectado sin red; gate público actualizado de 15 a 17 pruebas obligatorias en ambos tamaños; comprobación estructural PASS, [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196784660) y CI exacta pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/9021b6e968ccbcaabe30eaf4839e2611f231135f/docs/audits/2026-12-08-android-request-scope.md). No transacción multi-request ni cancelación de operación ya enviada ni protección entre instancias separadas de SyncApi.

2→3 PR (1 integrado, 1 reconciliado, 2 nuevos), 19→19 issues, sin claims ajenos observados. Máximo tres líneas activas: no abrir cuarto frente. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos; v120.84 retenida, cinco hitos físicos y #416 pendientes. Workflow histórico Developer se dispara automáticamente; no se crea ni publica otra edición. Sin operaciones reales sobre Instagram/Supabase ni release.

---

## Granada GRANDE 8-dic-2026 — auditoría recuperable integrada y protección de evidencia durable

**58% → 58% (7/12 P0).** [#436](https://github.com/michels-lab/IG-Cleaner-Pro/pull/436) integrado `6260e24f13da30ea0d3096264007a631ac540a8a` tras **9/9 jobs, seis workflows SUCCESS** en `20f53157ec4362ef966206d3aff9e227d9301a63`, incluidos [Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293461), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293391), CI general, Android y Profile Counts. Delta previo de main exclusivamente documentación/file governance.

[#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) anterior 7/7 jobs de cinco workflows PASS. Reconciliado con #436 preservando sus tres blobs, sin force; candidato `1767d7e3265b39fafe7d5b4610a9c667060ecd2b`: [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192566007), [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565959), Desktop render y Android About SUCCESS; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565939) pendiente (4/5 combinados). No se usa CI anterior para certificar combinación.

[#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) candidato `8662e16a68742c9624151a7117369dfd209463e8`: reproducida admisión de ID contradictorio IndexedDB/fallback en fuente anterior (ready=true). Rechaza contradicciones antes de reconciliar, comprueba ID en transacción IndexedDB, aborta lote completo sin degradar a fallback, replay exacto idempotente; preflight y readback fallback, estado UI desconocido si no hay scope listo. **77+68 aserciones V8 PASS** con adaptadores sintéticos; nueva regresión Chromium del HTML empaquetado/IndexedDB real conectada al workflow, CI exacta pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/8662e16a68742c9624151a7117369dfd209463e8/docs/audits/2026-12-08-audit-durable-identity-conflicts.md). No lock atómico entre IndexedDB/localStorage de varias ventanas, ni migración Web legacy, ni rework cloud. Ningún dato real modificado.

2→2 PR (1 integrado, 1 reconciliado, 1 nuevo), 19→19 issues, sin claims ajenos observados. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve assets; v120.84 retenida. #416 y cinco hitos físicos pendientes, sin release ni acciones reales Instagram.

---

**Actualización de evidencia exacta de los candidatos:** [#436 Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293461/job/147916080645) PASS, incluido selector con startup sync, cambio de cuenta y veto tardío; CI general y Profile Counts PASS (3/6 workflows). [#437 Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344895/job/147916208838) PASS **120/120**, incluyendo las cinco nuevas regresiones; CI general y Desktop render PASS (3/5). Instalación/runtime restantes pendientes. No cambia la certificación física (7/12).

## Granada GRANDE 8-dic-2026 — Historial y actualizador integrados; recuperación audit y admisión Profile Counts

**58% → 58% (7/12 P0).** [#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) integrado `5aa19c165119abac62f8726ce9a9db2096b15bd9` tras **9/9 jobs seis workflows** en `b450e8b04285f2e770706ac935093bde016b22f9`. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570549) PASS, Android público/Developer, render real y CI general [job 147899579381](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570607/job/147899579381) con paginación 4017 y persistencia audit PASS. [#435](https://github.com/michels-lab/IG-Cleaner-Pro/pull/435) conservados tres blobs y reconciliado con #434; integrado `1dae462f021593c3cfaa12942f54fb4e7a68a03d` tras **6/6 jobs cuatro workflows** en `c468eeabd9aed1b54611386f63dbdb9c66c496b6`, [23/23 updater Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48188512189/job/147909844755) y [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48188512188) PASS. No prueba física del upgrade ni publicación.

[#436](https://github.com/michels-lab/IG-Cleaner-Pro/pull/436) candidato `20f53157ec4362ef966206d3aff9e227d9301a63`: no perder/sustituir tanda activa ante escritura denegada, recuperación corrupta sin reset, serialización start/reopen/complete/cancel, scope A-B-A y readback, intención de apertura no visita verificada, excluye propio perfil conocido, finalización durable con IDs estables y recuperación de recibos legacy parciales, evita sobreescribir IDs históricos contradictorios, selección unconfirmed sin truncar a 1000. **68+53 aserciones V8 PASS**, negativo real en adaptador anterior: cuatro aperturas sintéticas con escritura denegada y aceptación de identidad contradictoria. [CI Node inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48189394525/job/147912925168) PASS. [Render inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48189394561/job/147912924863) falló por sync_busy entre poll y click; mantuvo selector y owner, no alcanzó segundo guard. Fixture corregido para click DOM en misma tarea que readiness, sin desactivar gates; seis blobs reconciliados contra #435, [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293384) pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/20f53157ec4362ef966206d3aff9e227d9301a63/docs/audits/2026-12-08-audit-session-recovery.md). No lock atómico multiventana del mismo origen, migración Web legacy ni rework completo de conflictos DB/fallback/cloud.

[#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) candidato `0ff7acb03f521cd769b8688ed2011c9bebd1eb68`: admission transaccional read-only Profile Counts, validar candidato y leer evidencia antes de mutar owner, recuperar estado/flags e importación staged si falla worker o disco, protección de tanda pausada frente a carga/reanudación ajena, Continue interno con locks, rechazo delimitador NUL ambiguo y offset bool. Cinco métodos de regresión añadidos; [CI offline](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344895), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344905) pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0ff7acb03f521cd769b8688ed2011c9bebd1eb68/docs/audits/2026-12-08-profile-counts-admission.md). No cambio a pacing, verificación o interacción Instagram; no rediseño de autenticación manual legacy ni staging múltiple.

2→2 PR (dos integrados, dos nuevos), 19→19 issues, claims activos ninguno. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos, v120.84 retenida. Cinco hitos físicos y #416 pendientes. No datos reales, no acciones sobre cuentas y no release.

---

## Granada GRANDE 8-dic-2026 — Android integrado y respaldo Windows consistente

**58% → 58% (7/12 P0).** [#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432) integrado `626ba8306c8e327a606fb5800657fd0bb801d192` tras **7/7 jobs de cuatro workflows** en `309bcd4cc719350b4765b70512c8edd9a09668a4`. [Android público instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344141/job/147895313544) OK (15 tests) en ambos tamaños (dos pruebas Developer no aplican al público); [Developer instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344149/job/147895314412) OK (2 tests), coexistencia public/Developer, WebView real. Maven Central 429 previo superado; CI general y render Desktop SUCCESS. Protecciones de almacenamiento owner/profile, selección legacy explícita, validación par de tokens/owner y callback WebView integradas; datos históricos no borrados.

[#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) anterior `01121cb4e04bc32e37606478b68ccdeb49bf13a2` **6/6 workflows SUCCESS**, incluyendo [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184278046). Reconciliado conservando seis blobs contra Android integrado, nuevo candidato `b450e8b04285f2e770706ac935093bde016b22f9`. [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570607), Desktop render y Profile Counts SUCCESS; otros 3 workflows en progreso. No contar anterior verde como aceptación del combinado.

[#435](https://github.com/michels-lab/IG-Cleaner-Pro/pull/435) candidato `f57fb1ae745799212a6c5584b52fcad44429c382`: corrige respaldo de actualización que aceptaba inventario incoherente durante copias; fingerprints stat de archivos antes/después y verificación del inventario final, scratch exclusivo, poda de reparse/junctions antes de recorrer, validación de rutas ambiguas Windows y JSON duplicado, flags explícitos de estabilidad y consistencia digest oficial vs SHA256SUMS. Cuatro regresiones nuevas de feed, aliases, cambios durante backup y poda reparse; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f57fb1ae745799212a6c5584b52fcad44429c382/docs/audits/2026-12-08-windows-restore-consistency.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185922924) aún no concluida. No filesystem snapshot ni defensa contra proceso local hostil, no extracción/restore, sin datos reales ni cookies, no lanzamiento de Setup real.

2→2 PR (uno integrado, uno reconciliado, uno nuevo), 19→19 issues. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve assets, v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin acciones Instagram.

---

## Granada GRANDE 8-dic-2026 — Focus y Profile Counts integrados, sesiones Android y auditoría durable

**58% → 58% (7/12 P0).** [#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429) integrado `d338f26b0cf653d9b426096db5c8e574ca7b8739`, candidato `2af0259664b990f46c9dbad6459b0de14e5d1cb6`, **9/9 jobs de seis workflows**; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48179984271) 33 pasos. Delta premerge exclusivamente docs/file governance. [#431](https://github.com/michels-lab/IG-Cleaner-Pro/pull/431) reconciliado preservando los tres blobs de historial contra #429, integrado `7beca56006d6e2cfcae698950512f13e75a8e2fb`, candidato `162948b32b5ea4a1000a2795034a0c2819eb7606`, **7/7 jobs en cinco workflows**. [Re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182048557/job/147887316350) 17/17 PASS, manifiestos corruptos, cola truncada y offsets extremos; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182048589) PASS.

[#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432) [CI inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181044765/job/147883762024) falló en regex obsoleta de prohibición de borrado legacy, el guard reforzado se mantiene, y [emulador inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181045007/job/147883761958) 14/14 ambos tamaños. Reparación `66980d457b7e3fe585adcf47c6b71025bcf8e5f0`. Nuevas protecciones: `a43380fe1d70a3b510ac784b8b4ea2de595e9d06` exige identidad esperada y par completo antes de modificar sesión nativa (OTP/password/refresh/bridge), no usa refresh de otro owner; `cbe1833c0c1c4f5dcd9e00c3bd48f23c36b6c8f4` descarta callbacks de WebView antigua por origen/época y añade fixture sintético de respuestas incompletas/ajenas. Candidato `570772ac29874ad46402b72ce381b88c02fa5cce` [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820182) y render Desktop PASS, [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820173/job/147890036858) OK (15 tests) compacto y amplio; dos pruebas exclusivas Developer no aplican al flavor público. [Developer](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820160/job/147890010509) falló ANTES de instrumentación por Maven Central 429 JUnit/Hamcrest. Reconciliado con #431, nueve blobs exactos, candidato `309bcd4cc719350b4765b70512c8edd9a09668a4` [CI nueva](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344176) en cola. No se rebaja el gate. Cache vieja sin owner verificable se conserva, puede requerir selección y restore online.

[#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) candidato `01121cb4e04bc32e37606478b68ccdeb49bf13a2`: writer de auditoría persiste antes de contadores/sync, serializa eventos/import/merge, rechaza IDs duplicados/fechas inválidas, no borra fallback malformado, reconcilia DB+fallback sin perder filas, decisión cambiada y Reviewed en una transacción, guard A-B-A de paginación y confirmación durable, exportación solo de scope actual. **45+108 aserciones V8 PASS** sobre blobs exactos con adaptadores sintéticos, no navegador instalado. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/01121cb4e04bc32e37606478b68ccdeb49bf13a2/docs/audits/2026-12-08-audit-durable-history.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184278057) en cola. No se migra namespace Web legacy ni se afirma rework completo de sesiones de auditoría. 

PR abiertos 3→2, dos integrados, uno reparado/reconciliado y uno nuevo; #433 Sources v2.1 documental concurrente no es avance funcional de esta campaña. Issues 19→19. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos, v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin datos o cuentas Instagram reales modificados.

---

## Granada GRANDE 8-dic-2026 — convergencia de auditoría y aislamiento nativo Android

**58% → 58% (7/12 P0).** [#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428) integrado en `bb96fb060e9d72f39227af841b6d3593aed383fa` tras 6/6 jobs de cuatro workflows exactos del candidato `6c8a0ae8b0b7a34adba9567b1349857a42e22d64`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48177574529/job/147871581430) 33 pasos y Android/HTML/RLS SUCCESS. Delta de main previo exclusivamente documentación/file governance.

[#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429) anterior 5/6 workflows PASS, [#431](https://github.com/michels-lab/IG-Cleaner-Pro/pull/431) anterior 4/5 PASS, incluidos contratos offline Profile Counts y CI general. Siete blobs candidatos conservados y reconciliados sin force ni solapamiento sobre #428: Focus `2af0259664b990f46c9dbad6459b0de14e5d1cb6` [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48179984281), re-audit `cb3d0ca08ffc9e810b8f0f1c05f9c925aa883a3c` [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48180005665). CI combinado 2/6 y 1/5 workflows PASS respectivamente al corte; no merge aún.

[#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432), candidato `1914294d2c4d44ac4cb8c1209f8b4b7542c81aaf`: corregida colisión reproducible de hash Java de 32 bits en selección y caché nativa Android. Namespace SHA-256 del owner + account_key exacto, parse de caché transaccional, confirmación de selección antigua sin atribuir bytes históricos a otro owner, guardas de scope/época para diálogos y resumen. **15/15 escenarios JDK PASS** sobre blob exacto verificado por git hash-object. Nueva prueba Android instalada de dos correos sintéticos con hash antiguo idéntico, A-B-A y bytes históricos intactos; suite 13→14. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1914294d2c4d44ac4cb8c1209f8b4b7542c81aaf/docs/audits/2026-12-08-android-native-owner-storage.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181044765) y [emulador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181045007) en cola. Decisión conservadora: la caché antigua sin procedencia queda intacta pero no se muestra automáticamente; puede requerir re-selección y restauración online. No prueba física ni modificación de datos reales.

3→3 PR (1 integrado, 1 nuevo, 2 reconciliados), 19→19 issues. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) verificada mediante releases/latest, nueve activos; v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin acciones Instagram.

---

## Granada GRANDE 8-dic-2026 — exportación Android integrada y persistencia Focus

**58% → 58% (7/12 P0).** [#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) integrado en `3213b556c13f47bc25fc2e3f36fd6844a37af840` tras **4/4 workflows exactos SUCCESS** del candidato `4ac38cb852be8c64697b451d2b83303a1bf2b581`, CI general 3/3 jobs. [Emulador instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48174884096/job/147862192497) registró **OK (13 tests)** en ambos viewports, incluyendo NativeExportTest (dos nombres duplicados, bytes exactos, IS_PENDING y limpieza de fallos). El fallo previo de nombre idéntico queda reproducido y corregido en el emulador, no en el dispositivo físico del propietario. Respaldos y confirmaciones nativas owner/profile/epoch también integrados.

[#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428): [CI previo](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48175232896/job/147863386884) 17/18 auditoría; el decoder admitió JSON profundo y lo clasificó como INVALID_ACTION_RECORD. Se añade límite explícito de profundidad 64, independiente del intérprete; aserción negativa conservada. Se reconcilia con #427 preservando tres blobs exactos de auditoría sin solapamiento. Candidato `6c8a0ae8b0b7a34adba9567b1349857a42e22d64`, CI combinado pendiente.

[#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429), P0 #371/#360: Desktop y standalone rechazan formatos futuros desconocidos, filas malformadas, usernames inválidos o duplicados case-insensitive; no sobrescriben evidencia previa. Android empaqueta la fuente Desktop, no el espejo histórico. La capa Desktop audit persistía un ID de tanda en una segunda escritura y emitía batch_opened incluso si la primera fallaba; el ID entra en la primera escritura y solo se emite el evento tras éxito. Confirmación Focus, checkbox y selección múltiple comparan metadata antes/después sin temporizador; una fecha antigua sin cambio no acredita Reviewed, y un cierre fallido no acredita batch_completed aunque se haya guardado la decisión. Tests ampliados del fixture existente: siete formas malformadas, bytes A/B y revisiones previas, fallo de guardado sin evento, exactamente una escritura de identidad, cancelación/cleanup fallido/mismo timestamp/selección repetida/retiro. Candidato `328da49e865c004a360d57fb5c4915231848b0f8`; [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48177425024) pendiente. No se afirma ejecución local de JS ni validación física. El writer de auditoría de bajo nivel requiere revisión separada de su persistencia y scope; no se afirma que toda la auditoría esté resuelta.

PR abiertos 2→2; uno integrado, uno reparado y reconciliado, uno nuevo P0. 19→19 incidencias. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), nueve activos; v120.84 retenida. No operaciones Instagram reales, borrados, ni publicación.

---

## Granada GRANDE 8-dic-2026 — Focus Android integrado, exportación real y evidencia Windows

**58% → 58% (7/12 P0).** [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) integrado en `5b764ec3db83ba8fbc11b4f82ca6b6b440b0a818` tras **4/4 workflows exactos SUCCESS** de `0e8334b03fb8b2c127940ac8a33c493928700344`, incluido Android instalado. Delta previo de main exclusivamente documental/file governance. Fechas y procedencia de Focus, cobertura y revisiones no verificables ya convergidas en fuente.

[#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427): [fallo real de emulador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173556936/job/147857509988) en nombres duplicados; el candidato consultaba DISPLAY_NAME antes de publicar la fila MediaStore. Se mueve la consulta después de IS_PENDING=0 y se exige nombre no vacío y estado publicado; fixture de bytes duplicados y cleanup intacto. CI general anterior 3/3 SUCCESS, Desktop y Developer SUCCESS, About FAIL. Candidato `4ac38cb852be8c64697b451d2b83303a1bf2b581` reconcilia #426 y conserva ambos contratos estáticos (Focus en inglés + 13 tests instalados + guardas de exportación/cuenta). [CI combinado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48174884136) pendiente, Desktop render SUCCESS.

[#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428) independiente: auditoría Windows de solo lectura, normalización de identidad y conflicto de mayúsculas, rechazo de claves JSON duplicadas y lectura acotada, alerta de cohortes por scope en vez de global, validación de evidencia histórica y reevaluaciones del lote (identidad, estado, fecha y read_only), degradación segura ante JSON profundo o fechas fuera de rango. Seis regresiones negativas añadidas al suite existente. Candidato `1aa39c5cfa70c637c07a862c926138d4780f0871`; CI exacto pendiente, no se declara ejecución Python local. No se modifican diarios reales, no se amplían acciones ni reintentos de robots.

PR abiertos 2→2 (1 integrado, 1 nuevo, 1 reparado), 19→19 issues. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) 9 activos. v120.84 retenida; cinco hitos físicos y #416 pendientes. No publicación ni aceptación física.

---

## Granada GRANDE 8-dic-2026 — diagnóstico Windows integrado y protección nativa de cuentas Android

**58% → 58% (7/12 P0).** [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) fusionado en `52b16d0df708ebb489b8f1182afae03261265a57` tras **4/4 workflows exactos SUCCESS** de `036134421bd1c260ed1ab58ef6897045ac6e1e3a`, incluido [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171004414). Delta de main previo al merge exclusivamente documentación/file governance.

[#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426): [CI fallido](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171068006/job/147848880521) por aserción obsoleta `Lo seguiste:` en el contrato estático de Focus; las otras tres ejecuciones y build Android PASS. Se actualizaron expectativas de presentación y se reforzaron aserciones de fechas congeladas, evidencia de diferentes snapshots, timestamps no verificables y cobertura desconocida; los cuatro blobs funcionales previos se conservaron. Candidato reconciliado sobre #425 `0e8334b03fb8b2c127940ac8a33c493928700344`; [CI exacto](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173021949) pendiente.

[#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) ampliado sin nueva rama: prueba instrumentada de exportación real con dos payloads binarios y nombres duplicados, filas MediaStore publicadas y pendientes, rechazo de payload nulo y cleanup de fixtures UUID; suite instalada 12→13 sin quitar pruebas existentes. Corregida además la aserción antigua de Confirm Double Check. Se añadió contexto inmutable de propietario/perfil/época independiente de refresh para respaldos de perfil y globales, confirmaciones y operaciones existentes de borrado; se verifica en cada página, antes de publicar, al mostrar callbacks y antes de mutar. **8/8 escenarios JDK PASS** sobre blobs exactos comparados con git hash-object. Candidato `e27a8f4eac7fd7e1bd78c04155efa3bf7cd5599a`, [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173557011) y emulador pendientes. No acceso/borrado de datos reales ni acciones Instagram. Próxima integración debe combinar las aserciones compartidas de android-contract.py.

PR abiertos 3→2, 1 integrado, 2 ampliados/corregidos; sin nuevas ramas. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), 9 assets; v120.84 retenida, cinco hitos físicos P0 y #416 pendientes. No publicación.

---

## Granada 8-dic-2026 — Android: exportaciones transaccionales y continuidad de integración

**58% → 58% (7/12 P0).** [#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) abierto con código candidato `a1f6642ddd87e5dad2b179a905d39e5f4e01305d`: backups de perfil, datos de nube y exportaciones WebView se publican únicamente tras escritura, flush, close y publicación; MediaStore con IS_PENDING en API 29+, temporal hermano en API 26–28, sin reemplazar exportaciones anteriores. Se intenta limpiar fallos sin ocultar la excepción original. Corrección de etiquetas nativas de cuenta, Double Check, auditoría y exportación, sin reescribir los códigos ni etiquetas históricas guardadas. **9/9 escenarios JDK PASS** ejecutados localmente con los dos blobs exactos del commit, comprobados con git hash-object. [Auditoría del candidato](https://github.com/michels-lab/IG-Cleaner-Pro/blob/a1f6642ddd87e5dad2b179a905d39e5f4e01305d/docs/audits/2026-12-08-native-export-transaction.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171788500) pendiente. No se probó almacenamiento MediaStore físico ni cuenta real.

[#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) integrado previamente en `c129eb6bd6172fd18507f800bb840c94f29e84eb`, cinco workflows exactos SUCCESS. [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) y [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) siguen abiertos; Desktop render exacto SUCCESS en ambos, demás CI pendiente. 2 → 3 PR abiertos; tercer frente independiente sin tocar HTML/FocusInsights/Windows. Convergencia antes de más ramas. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), 9 assets; v120.84 retenida y aceptación física no certificada. No acciones Instagram ni publicación.

---

## Granada GRANDE 8-dic-2026 — History integrado, diagnóstico Windows y Focus nativo Android

**58% → 58% (7/12 P0).** [#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) fusionado en `c129eb6bd6172fd18507f800bb840c94f29e84eb` tras 7/7 jobs del SHA `f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618/job/147842945164) PASS. Delta frente a main exclusivamente documental. [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) candidato original `959667628bea1de8efc769fb93a5ef4ab1bcdda2` 6/6 SUCCESS y [33/33 pasos instalador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803788/job/147840841452); seis blobs reconciliados sin force ni solapamiento sobre #423/main, candidato combinado `036134421bd1c260ed1ab58ef6897045ac6e1e3a`, CI exacto nuevo pendiente. [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) corrige Focus nativo Android: fechas congeladas de Pending, fechas de distintos snapshots, identidad de fila congelada, cobertura desconocida y decisión ligada a revisión válida más reciente; localiza etiquetas generadas y amplía tres pruebas instrumentadas existentes. Dos commits funcionales y reconciliación de cuatro blobs sobre #423/main; candidato `9a8559bc9b60cf4783bf86d260c5f63898617494`, CI exacto/emulador pendiente. No alteración de estado persistido ni acciones Instagram. PR abiertos 2 → 2, 1 integrado, 1 nuevo, 0 cierres históricos; issues abiertos 19 → 19. Estable v120.83; v120.84 retenida. #416 y cinco hitos físicos pendientes. No publicación.

---

## Granada GRANDE 8-dic-2026 — contadores integrados, History corregido y diagnóstico Windows independiente

**58% → 58% (7/12 P0).** [#424](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424) integrado `8c2fe4e3ead6a5ad7e90b036bf003690f9325c72` tras **9/9 jobs SUCCESS** en seis workflows de `f12138a99594ada8d6459a3567c13704e12aab59`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674081/job/147829807359) 33/33 pasos y [pruebas reales de tres HTML](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674030/job/147829805746) PASS; delta solo documental. Contadores manuales Web/Android/Desktop, seis periodos, dedup, cero/fechas futuras/conflictos y cobertura del log integrados.

[#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) candidato `3485bbe336bf980a4500627e29c1569c0dcc27c9`. [CI anterior](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165432575/job/147828921398) falló porque fixture Playwright no seleccionaba History y Next estaba correctamente oculto. Backend de case variants, periodos/warnings y A-B-A anteriores sí PASS. Corregido fixture con panel inicialmente oculto, selección explícita y assertion de visibilidad; sin alterar UX ni debilitar test. Nuevo CI pendiente.

[#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) candidato `ee3f9ccaff4bf376dbb2edaf5a5899274006c1eb`: diagnóstico independiente desde Inicio para #416/#377, reporte redactado de versión, UI, Chrome, rutas separadas y disponibilidad de slots; dos controladores locales desechables, puertos distintos, autenticación correcta, rechazo de token cruzado/vacío y origen externo; socket cerrado ante fallo de construcción/start del hilo. No Chrome, Instagram, updater o lectura/escritura de diarios reales. Smoke instalado invoca implementación; regresiones Python añadidas, ejecución exacta pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/959667628bea1de8efc769fb93a5ef4ab1bcdda2/docs/audits/2026-12-08-windows-startup-diagnostics.md).

PR abiertos 2 → 2: uno integrado, uno nuevo independiente. Estable v120.83, v120.84 retenida. Cinco hitos físicos y #416 pendientes; no se afirma Chrome/login/upgrade real ni acciones Instagram.

**Validación posterior #425:** [CI inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167872859/job/147837546044) falló por contar textualmente dos llamadas a window_collector; el diagnóstico desechable añade una tercera. Se sustituyó por comprobaciones AST de main, smoke y raíces temporales del diagnóstico, preservando pruebas de sesiones/WAL reales. [Candidato corregido](https://github.com/michels-lab/IG-Cleaner-Pro/commit/959667628bea1de8efc769fb93a5ef4ab1bcdda2), CI exacto reiniciado, pendiente. #423 sigue sin merge.

**Validación posterior #423:** [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167493741/job/147836188926) SUCCESS 33/33 pasos; los cinco workflows y siete jobs de `3485bbe336bf980a4500627e29c1569c0dcc27c9` PASS. Main incorporó #424 en archivos distintos; verificado delta sin solapamiento y reconciliados los siete blobs sin force, [candidato combinado](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee) sobre `df52a005a7179ef2f3600c6f762f4ad06fddb8a1`. CI combinado exacto pendiente; no merge ni release de #423.

**Último corte de CI:** [#425 contrato Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803754/job/147840841514) SUCCESS, incluida la prueba AST corregida y aislamiento de sesiones/WAL; Desktop render y Android build PASS. Ejecución de diagnóstico nuevo en instalador aún pendiente. #423 candidato combinado [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390671) y [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618) en ejecución/cola. No nuevo merge o publicación.

---

## Granada GRANDE 8-dic-2026 — actualización integrada, History navegable y actividad manual fiable

**58% → 58% (7/12 P0).** [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422) integrado en `2a8446d37b526f7729c233a189bbfc08c9ed8f6f` después de **9/9 jobs SUCCESS**, seis workflows, candidato `d9564e912d5e45e3d53d65c7874c8a8b2784fc7a`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074469/job/147809941569) 33/33 pasos y [19/19 pruebas updater](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074416/job/147809975988). Delta de merge solo documentación/file governance.

- [#423 History](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423), candidato `e2484ec89f32fa2f1302b978fe1a9890d70dd99c`: paginación completa, búsqueda de perfil y estado, CSV local filtrado y bloqueado en historial parcial/cambio de cuenta, fechas UTC estrictas, conflictos y fechas no verificables visibles, deduplicación de warnings, proyección read-only de claves legacy con mayúsculas y detección de claves dañadas. V8 exacto PASS: 42 filas, 36 confirmadas, 1 conflicto, 2 sin fecha verificable y búsqueda/scope. [CI anterior falló](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48164837670/job/147826782632) por expectativa estática del listener anterior; corregida prueba con reset de paginación y nuevos asserts. Candidato actual Profile Counts PASS al último corte; CI/Windows restantes pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/e2484ec89f32fa2f1302b978fe1a9890d70dd99c/docs/audits/2026-12-08-history-explorer.md).
- [#424 Manual](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424), candidato `f12138a99594ada8d6459a3567c13704e12aab59`: Web/Android/Desktop distinguen solicitudes de abrir perfiles de apertura/revisión real; cero, cantidad inválida, fecha futura y eventos contradictorios no inflan las cifras; deduplicación, seis periodos y cobertura limitada por log retenido. V8 de los tres blobs exactos PASS (37 solicitudes actuales, 43 semana, 4 no cuantificables en fixture). CI completo pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f12138a99594ada8d6459a3567c13704e12aab59/docs/audits/2026-12-08-manual-activity-integrity.md).

PR abiertos 1 → 2: uno fusionado, dos nuevos independientes, no drafts ni cierres históricos. Sin cambios de datos, operaciones de cuenta, reglas de mutación o publicación. v120.83 estable; v120.84 reservada retenida. Cinco hitos físicos y #416 permanecen abiertos; no atribuir acciones manuales a robot ni sumar sin prueba.

**Validación posterior #424:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674030/job/147829805746) SUCCESS, regresiones Node reales de los tres HTML y no-repeat PASS, contrato inglés PASS. Android build job 147829806242 SUCCESS y Desktop rendered run 48165674008 SUCCESS. #423 y #424 aún requieren sus restantes jobs/Windows instalado; no se declara merge ni publicación.

---

## Granada GRANDE 8-dic-2026 — integración #421 y actualizador transaccional Windows

**58% → 58% (7/12 P0).** [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) integrado en `3d62a968d519e4160266300338142ff7819ca72b` tras **9/9 jobs SUCCESS** en seis workflows del SHA `1226d439dc0efb6abfda82c0af61b67122c58dbd`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48158100961/job/147802902408) 33/33 pasos completados. Delta del merge frente al candidato limitado a documentación/file governance. [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422), nuevo frente independiente #110, incorpora temporales exclusivos y rutas verificadas por digest, veto a cancelación en EOF, estados recuperables de disco/hilo, rechazo de feeds ambiguos y borrado de metadatos obsoletos, respaldo de ambas interfaces sin cookies, reserva de instalación y doble SHA256, SetupMutex y salida neutral del lanzador. Reconciliado sin force sobre #421, candidato `d9564e912d5e45e3d53d65c7874c8a8b2784fc7a`, cinco archivos respecto de main. V8 función real de render Windows Updates PASS en cuatro estados; pruebas Python de fallos añadidas, CI exacto combinado pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/d9564e912d5e45e3d53d65c7874c8a8b2784fc7a/docs/audits/2026-12-08-windows-update-transaction.md). v120.83 sigue publicada; v120.84 no publicada. #416 y cinco hitos físicos siguen abiertos. No cambio de cuenta Instagram ni eliminación de datos.

**Validación posterior del mismo SHA:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074416/job/147809975988) SUCCESS; **19/19 pruebas del actualizador** incluidas (concurrencia, EOF, fallo de disco/hilo, metadatos, respaldo, doble hash y salida del lanzador). Windows instalado y resto de CI de #422 todavía pendientes; no se declara merge ni publicación.

---

## Granada 8-dic-2026 — Focus CI y diagnóstico de arranque Windows

**58% → 58% (7/12 P0).** [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) conserva el mismo PR. CI general anterior [48155260872](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48155260872/job/147792785081) falló por expectativa obsoleta de clave física en `focus-quota-alternative.test.cjs:67`; se conserva redacción con nombre lógico y se verifica cuota/denegación. [Corrección](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8e736479e824c3f196a6d2ae10969e0dbc1965c6); funciones reales Web y Desktop ejecutadas en V8 PASS (v4/v2, bytes y ausencia de claves/valores privados). Nuevo código [1226d439dc0e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/1226d439dc0efb6abfda82c0af61b67122c58dbd): el lanzador Windows devuelve fallo ante cierre no cero de Chrome, presenta etapa/versión/códigos numéricos redactados y conserva cierre del controlador y mutex. Regresiones de ambas ventanas, error de selector sin arranque y versión inaccesible. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1226d439dc0efb6abfda82c0af61b67122c58dbd/docs/audits/2026-12-08-english-workspace-parity.md). Seis workflows del candidato actual iniciados; no PASS de Windows ni merge/publicación de este SHA todavía. v120.83 estable, v120.84 retenida, #416 y cinco hitos físicos pendientes. Ningún cambio en datos o cuenta Instagram.

---

## Granada GRANDE 8-dic-2026 — convergencia, paridad y recuperación Focus

**58% → 58% (7/12 P0).** [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) integrado `51efc9e64650956b06ab35e87f3cc158d88a7635` con 9/9 trabajos exact-head `ace02915caf0c3ad25dd1073bea501d116d1026f`; quedaron cero PR anteriores. [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) concentra 11 archivos: Web, Android, Desktop, History nativo (limpieza de indicador parcial y mensajes), guardas de reintento Focus por propietario/generación y descarga local de diagnóstico redactado. Primer candidato `6ffc7d32c5465f544a000a6b7528c7f8edc0f870`: contrato Desktop y Profile Counts PASS; Chromium detectó expectativa antigua de nombres españoles; corregida preservando geometría/navegación/aislamiento. Candidato `f0c72456af1d1b56aa1af8f7ed902f6c6815a48a`: ejecución directa de funciones exactas en V8 Desktop/Web PASS (redacción, exportación local, A→B→A y cambio de propietario); sintaxis JS History PASS; CI completo pendiente. [Auditoría del candidato](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f0c72456af1d1b56aa1af8f7ed902f6c6815a48a/docs/audits/2026-12-08-english-workspace-parity.md). No release, datos borrados ni acciones reales Instagram. Cinco hitos físicos más #416 siguen abiertos. Estable v120.83, v120.84 retenida.

---

## Granada 8-dic-2026 — integración verificada y preflight v120.84

**58% → 58% (7/12 P0).** #413 integrado por esta operación `a6c16cd5452cb6d87470b7e179e2f3f10127d6af`; 6/6 exact-head jobs y delta de documentación solamente. #143 anterior 9/9, nuevo candidato concurrente `ace02915caf0c3ad25dd1073bea501d116d1026f` conserva las dos regresiones de auth; 4/9 jobs SUCCESS y 5 pendientes al corte. [Preflight de distribución](audits/2026-12-08-v12084-integration-preflight.md) registra fuente desde v120.83 y gates reales. No nueva rama, versión, publicación ni acciones Instagram.

---

## Granada 8-dic-2026 — History integrado y convergencia de idioma

**58% → 58% (7/12 P0).** [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) integrado `a6c16cd5452cb6d87470b7e179e2f3f10127d6af`, candidato `11390cce8adfae8b00c995ddba95cc5c612df6e9`, 6/6 jobs en cuatro workflows. [Desktop Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48138008071) y [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48138008097) PASS. Delta tras merge limitado a bitácoras y métrica; History, filtros y cuenta canónica protegidos. [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) candidato anterior `d18b1660660cb1cc4c307512191e929e1ee77e3e` con 6/6 workflows SUCCESS; reconciliado sobre History en `ace02915caf0c3ad25dd1073bea501d116d1026f`, conserva prueba de veto tardío y añade diagnóstico de cambio de cuenta; CI combinado pendiente. v120.83 confirmada estable, v120.84 reservada; autorización previa consumida y gates físicos pendientes. No nueva publicación ni acciones reales.

---

## Granada 8-dic-2026 — #143 segundo candidato

**58% → 58% (7/12).** Primer candidato `a2d5369413d51c4df74d0771c56bfcbd6550526f`: Desktop visual y Profile Counts PASS; [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48137943854) falló en `review-current-vs-historical.test.cjs` por etiqueta española antigua, no por el valor del contador. [Segundo candidato](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d18b1660660cb1cc4c307512191e929e1ee77e3e) conserva cantidades exactas, adapta únicamente sus etiquetas, incorpora main con #418 y suma ocho archivos respecto de main. CI exact-head nuevo pendiente; no merge ni release.

---

## Granada 8-dic-2026 — recuperación de traducción Windows #143

**58% → 58% (7/12 P0).** [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) recuperado sin force ni rama nueva: candidato `a2d5369413d51c4df74d0771c56bfcbd6550526f` sobre main `d462140715e2ab02ab0f9ce4a61be327e46adf7c`, siete archivos, 66 grupos de traducción Desktop recuperados y dos adaptados, cuatro grupos del launcher recuperados más tres mensajes adicionales, UI de dos ventanas y Double Check conservadas. Invariantes de texto y claves históricas comprobadas; seis workflows exact-head iniciados, pendientes al corte. No merge de #143 ni release. [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418) integrado concurrentemente `43246271fd507b6fe8f14ba82d8d875b0b069c9f` con 9/9 jobs; #413 sigue siendo trabajo concurrente. Estable v120.83; cinco hitos reales y #416 pendientes. Ninguna acción real Instagram.

---

## Granada 8-dic-2026 — recibo oficial y protección History

**58% → 58% (7/12 P0).** [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418) integrado `43246271fd507b6fe8f14ba82d8d875b0b069c9f`, candidato `9a73d63ccc1730c1fc23d17b1bae1eef4470b9aa`, 9/9 jobs en seis workflows; delta posterior al candidato limitado a documentación. [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48136294883) y [contrato de distribución](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48136294903) PASS. En main, v120.83 es estable y su autorización consumida; v120.84 reservada sin autorización. [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) candidato `53dab1596ad384d0612a5aaf561ed65aeed0e5b3`: fixture de veto tardío armado en clic tras sync inicial, render History valida identidad antes de repintar filtros y prueba negativa cambio+filtro en una misma tarea. CI pendiente; no merge ni release nuevo. Cinco gates físicos y #416 pendientes.

---

## Granada 8-dic-2026 — convergencia Chrome y History

**58% → 58% (7/12 P0)**. [#420](https://github.com/michels-lab/IG-Cleaner-Pro/pull/420) integrado en `fd187883f5c384f8f9bf5a99cb692cf3ba586494`, candidato `d7b6638d05de8e58f38a7b48ebdd0ad5903d98a8`: 7/7 jobs en cinco workflows exitosos, árbol integrado idéntico al probado. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130281), [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130297), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130396), [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/audits/2026-12-08-chrome-lane-collector-live-isolation.md). Exclusión de perfil Chrome entre procesos, Collector, LiveRelationships y probe. [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) actualizado sin force y con tres archivos originales sobre main `0242607afae386fccbc592d776828f740ed5bba1`, candidato `52f73192b3404ed0ac61a456fc1178abdd92b963`, CI pendiente. [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) confirmada en Releases API, nueve activos y 4/4 jobs del publicador; no nueva distribución. #418 recibo sigue pendiente; #416 y cinco hitos reales sin validar. Ninguna acción real en Instagram.

---

## Granada 25-nov-2026 — v120.83 FINAL publicada: reparación de arranque

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), exact tagged source `23a4759b0aae444e876f54017050f59a252720e3`, [publicador #45568444602](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45568444602) **4/4 SUCCESS**, nueve activos SHA-256. Instalador Windows y selector nativo instalado (dos botones y Cancel), actualización y conservación de datos, render visual y Android firmado en emulador aprobados. [Recibo](docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md). #416 aceptación física pendiente; #413 desarrollo independiente excluido. Ruta P0 **58% (7/12)**; v120.84 reservada sin autorización. No RC/beta.

---

## Granada 25-nov-2026 — v120.83: reparación de arranque normal Windows

P0 [#416](https://github.com/michels-lab/IG-Cleaner-Pro/issues/416): v120.82 falla en el selector nativo en el equipo del propietario. [#414](https://github.com/michels-lab/IG-Cleaner-Pro/pull/414) MERGED `940e657ca465580f5bcf02da01b24fefcb147dfa`, 6/6 exact-head SUCCESS; [Windows installed runtime/upgrade/data preservation PASS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45540032613/job/138956033580), incluye prueba de ambos botones reales y Cancel. ABI packed, fallback, ventanas disponibles, mismos directorios. v120.83 FINAL solicitada bajo autorización Granada para hotfix, no publicada todavía. v120.82 sigue estable publicada pero con fallo físico de arranque. #413 independiente excluido. Ruta histórica P0 58% (7/12); aceptación física pendiente. No RC/beta.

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

## GRANADA 24-nov-2026 — #410 integrado; #411 Automations responsive

**58% (7/12) → 58% (7/12).** [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410) integrado `7e3dd5420362c9e235b9966da5e5bffc8955da5f`, 8/8 SUCCESS exact-head `5e6e84f035974b02b920f39fa344b995b4295065`. [Auditoría](docs/audits/2026-11-24-visible-owner-controls-viewport.md). [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411) abierto HEAD `16f4f7f30a385471ceb0f0ca7fc02b66a4d7a196`: tiempo máximo de lectura local 8 s incluso JSON, estado de tanda independiente del historial, reintento tras fallo, supervisor no verificable no equivale a detenido. Regresión Chromium de timeout parcial, total y recuperación en revisión; CI pendiente. No modificación de datos ni acciones Instagram reales. Cinco hitos físicos #371/#377/#360/#164/#172 pendientes. FINAL v120.81 publicada; #409/#410 no distribuidos y #411 no integrado; v120.82 retenida.

---

## GRANADA 24-nov-2026 — PR #410 source abierto; verificación de identidad visible

**Cambio de código en revisión:** [PR #410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410) modifica `tools/profile_counts_instagram.py` para no usar un enlace Profile fuera de pantalla ni un botón Edit profile transparente/desplazado como evidencia de identidad activa. Nueva regresión [Chromium sintético](tests/test_profile_counts_home_identity.py), análisis [raíz y controles](docs/audits/2026-11-24-visible-owner-controls-viewport.md). No se conectó a Instagram ni se modificaron cuentas; **CI exact-head por confirmar**, no etiquetar merge o publicación hasta evidencia.

**Avance P0:** 58% (7/12) → 58% (7/12); cinco criterios físicos siguen abiertos (#371, #377, #360, #164, #172), y navegación real del perfil propio #230 aún requiere aceptación. **Última FINAL publicada v120.81**; #409 ya integrado pero no distribuido, #410 aún no integrado. v120.82 retenida. Sin release ni RC en esta Granada.

---

## GRANADA 24-nov-2026 — PR #409 integrado · CI 9/9 · avance 58% (7/12)

**Cambio real de código:** [PR #409](https://github.com/michels-lab/IG-Cleaner-Pro/pull/409) **MERGED** `61e18ef212815c0939cfcc720e78692c0d9acb2b` tras **9/9 controles SUCCESS exact-head** `12f519bb40bc8c8efe2a6e4d91418d9a4bd5e1c8` (Desktop real/contratos, Windows Setup instalado, Android WebView/render, firma de CI, Supabase). [Auditoría de causa raíz](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/audits/2026-11-24-global-operations-account-aba-fence.md).

- Captura dueño/cuenta/generación **al iniciar** export y DELETE CLOUD, respaldo y eliminación individual; revalida después de cada await, página, confirmación, borrado y antes de completar o cerrar sesión. Una confirmación de A **no puede continuar bajo B**, incluso al regresar a A (A→B→A).
- `refreshInstagramAccounts` descarta respuestas obsoletas por epoch de solicitud y cambio de perfil/propietario; ya **no** llama `purgeLocalWorkspace` durante una simple actualización. Un perfil ausente de la nube puede salir del selector, pero sus historiales originales locales/IndexedDB quedan preservados. El borrado local exige eliminación individual explícitamente confirmada y guardas posteriores a esperas de IndexedDB.
- Timer de Double Check congelado a su propietario desde que se programa; exportación con múltiples páginas falla íntegramente ante cambio de cuenta en vez de producir archivos cruzados. [Nueva prueba negativa de funciones reales](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/tests/cloud-owner-global-lifecycle-aba.test.cjs), con cuentas ficticias, sin clics reales ni conexión Instagram.

**Métrica global:** **58% (7/12) → 58% (7/12)**. No sumar hitos por compilar o fusionar. Cinco hitos P0 reales aún abiertos: #371 cuota real Focus, #377 dos sesiones Windows, #360 contador tras recargar y A→B→A, #164 Unfollow real, #172 Cancel Pending real. El usuario aún debe probar en navegador/cuentas/dispositivos físicos; **no** se declararon robots exitosos sobre Instagram.

**Distribución:** [v120.81 FINAL](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81) es la última **publicada**, anterior a #409; **este cambio NO está en v120.81**. v120.82 está reservada **sin autorización**; `release_hold=true`, `owner_final_acceptance=false`. No RC ni publicación automática.


---

## Granada v120.81 FINAL publicado — 23-nov-2026 Saltillo (24-nov UTC)

**Evidencia oficial:** [GitHub FINAL v120.81](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81), tag fuente exacta `fc1cd03a476dc4c5797e90e89e18d22733c34175`; [publicador gobernado #45319438358](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358) **4/4 SUCCESS**, **9 activos SHA-256 verificados**, instalada/iniciada APK Android firmada de producción en emulador, Setup Windows integrado instalado/iniciado/desinstalado y capturas reales de Home/About en Android y Desktop. [Recibo de nueve activos](docs/GRANADA_V12081_FINAL_RECEIPT_2026-11-23.md) . PR de publicación [#407](https://github.com/michels-lab/IG-Cleaner-Pro/pull/407) **10/10 SUCCESS exact-head**; código fuente #404/#405/#406 previamente integrado.

**Avance P0 anterior → actual: 50% (6/12) → 58% (7/12)** por el hito nuevo y real `stable_publish`. Cinco hitos restantes **NO** validados con cuentas/dispositivos reales: Focus 30 cuota/contador al recargar, dos ventanas Windows con distintas sesiones IG al mismo tiempo, confirmación Unfollow de objetivo exacto, Cancel Pending real, y otros escenarios de aceptación física/estado. La ruta 12/12 mide este P0, no todo el código histórico.

**Gobierno:** v120.81 ya es la última pública estable, la autorización única fue consumida; próxima v120.82 **reservada, no autorizada**. `release_hold=true`, `owner_final_acceptance=false` permanecen: una entrega para que el dueño la evalúe NO equivale a aceptar funcionalidades en Instagram real. Datos locales/historial intactos en pruebas simuladas; exportar backup antes de actualizar. No RC ni Developer release. Bitácora maestra y Main Repo deben concordar con el SHA real.

## Registro previo (antes del release, conservar como historial)

## GRANADA 23-nov-2026 — v120.81 solicitud oficial activada; todavía NO publicada

- **Código fusionado:** #404 (`c0fa2b61`, 10/10 CI), #405 (`c6d3ec41`, 7/7 CI), #406 (`57d596f1`, 9/9 CI): evita descargas y subidas atrasadas A→B→A, cambio de dueño entre fases del Sync, falso contador/history Windows y recarga de estados. Son pruebas de producción simuladas, no acciones reales sobre Instagram.
- **Publicación solicitada:** [PR #407](https://github.com/michels-lab/IG-Cleaner-Pro/pull/407) **MERGED** `fc1cd03a476dc4c5797e90e89e18d22733c34175`; `.michelslab/release-request.json` solicita sólo **v120.81 FINAL estable** para que el dueño la pruebe físicamente después. Reconciliados Gradle `12081`, Android signing `120.81` con certificado permanente sin cambiar, Desktop About `v120.81` y manifest de nueve activos. La revisión PR cerró con 9/10 CI SUCCESS y el visual Desktop aún ejecutándose, sin failures; el **publicador independiente** revalida visual/instalación/firma exact-SHA.
- **Workflow oficial:** [run #45319438358](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358) creado para el SHA del merge. Al cierre está **queued, release v120.81 aún NO disponible**. Última [v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80) verificada con nueve assets. No declarar publicación hasta cuatro jobs oficiales SUCCESS, tag real, activos y SHA256SUMS.
- **Avance anterior → actual 50% → 50% = 6/12 hitos.** Publicación, cuando se verifique, podrá completar el hito 7; no se finge real Focus30/counter no rebound, ventanas A/B independientes con login, Unfollow real, Cancel Pending, teléfono Samsung/upgrade y export privada. `release_hold=true`, `owner_final_acceptance=false` significa producto pendiente aunque el usuario pidió distribución única para pruebas físicas posteriores. No RC/beta/Developer.


---


## 2026-11-23 — GRANADA #405 integrada y #406 P0 nueva carrera de escritura

- [#405](https://github.com/michels-lab/IG-Cleaner-Pro/pull/405) MERGED `c6d3ec4144a5d682589af98f39f4ddc0badbbfc2` después de **7/7 CI SUCCESS exact-head** `32a78d9be624d79e0407726b285b30862841d456`. Windows History read-only no publica datos de un request A tras A→B→A; prueba Chromium ejecuta mismo script del producto.
- [#406](https://github.com/michels-lab/IG-Cleaner-Pro/pull/406) abierto SHA `711ace0054be8376b78b5cbd76b4c490b4e0b247`: causa confirmada en el HTML Desktop, `rest()` capturaba contexto DESPUÉS de `await ensureAuth()`, exponiendo subidas a otro `account_key` en cambios rápidos de cuenta. Se agregó guard propietario/IG/generación al entrar; protección de `syncNow` entre todas las etapas, y de `pushEvents`, `pushListSnapshots` y `pushPreparedBatches` entre páginas/metadata.
- Regresión de funciones reales `tests/cloud-write-preauth-aba.test.cjs` (A→B→A, cambio de dueño, token renovado válido, 501 audit, 550 Focus, listas y pipeline) integrada a CI. Dos primeras corridas del Desktop contract fallaron en la **aserción de tiempo del test** `Sync reads registered Instagram account first` (no esperó microtask de Auth VM), no en fuentes de Instagram. Tercer HEAD usa `setImmediate` acotado y diagnóstico del error real; **CI pendiente**. No degradar guard o falsificar QA. [Auditoría](docs/audits/2026-11-23-cloud-write-preauth-account-fence.md).
- Ruta de aceptación **50% → 50% (6/12)**: #371/#360/#377/#164/#172 físicos todavía abiertos; v120.80 publicada, v120.81 retenida, sin acciones reales ni release nuevo. Master y Main Repo actualizados con evidencia de #405 y estado candidato de #406.

---

## 2026-11-23 — Granada #404 integrado; #405 Windows History candidato (6/12 = 50%)

- [#404](https://github.com/michels-lab/IG-Cleaner-Pro/pull/404) fuente cloud A→B→A **MERGED** `c0fa2b61f56127d92fd60f57181b59ed8e301d88` tras 10/10 exact-head SUCCESS. No confundir con prueba física.
- [#405](https://github.com/michels-lab/IG-Cleaner-Pro/pull/405) **OPEN / CI pending** a HEAD `a75f06b544fa4a9f4d645ff3ae4883a16c9a7c39`: corrige respuestas tardías de History nativo Windows con `scopeEpoch` y propietario de consulta inmutable, prueba Chromium A→B→A más cambio de dueño. [Auditoría](docs/audits/2026-11-23-windows-history-aba-epoch.md).
- **Avance anterior→actual 50%→50% (6/12)**, aceptación de Chrome/Windows dual/robots reales pendiente, [v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80) última estable. No release v120.81. Reentrada: revisar checks exact-head PR405; QA física #371/#360/#377/#164/#172.

---

## 2026-11-19 — Granada #394 INTEGRADA: prueba de identidad entre pestañas del robot (5/5 CI)

- **Código en `main`:** [PR #394](https://github.com/michels-lab/IG-Cleaner-Pro/pull/394), merge `3c6ad280f64fe7b870dee61b587575655ce47beb`, corrige identificación de un dueño aparentemente correcto en la pestaña del objetivo cuando otra pestaña del mismo Chrome muestra identidad contradictoria, desafío/login o el ID de sesión cacheado cambió. Bloquea la acción en lugar de confiar en el sidebar antiguo; sin navegación extra a /owner/ ni acceso a cookies externas.
- **Verificaciones reales de CI en SHA del PR `d5372d18...`:** 5/5 SUCCESS: CI, Profile Counts, Desktop rendered, Android About rendered, Windows Setup integrado + Chromium offline. Fixture Browser.context existente actualizado; cuatro regresiones negativas nuevas. [Análisis](docs/audits/2026-11-19-verified-owner-visible-sibling-guard.md).
- **Estado honesto del producto:** **50% → 50% (6/12 hitos)** de la ruta P0 v120.81. No hay QA física del dueño con dos cuentas, Unfollow/Cancel Pending real, Focus sin rebote real ni instalación/upgrade física. No cerrar #230/#377/#360/#371/#164/#172. Release estable v120.80, `release_hold=true`.
- **Bitácora/Main Repo:** actualizar registros estructurados y tablero central, conservar numerador, documentar SHA de la fuente y sin atribuir al usuario una aprobación no dada.

---

## 2026-11-19 — GRANADA #230 / #377: verify owner in *all* open robot Chrome tabs (P0 safety)

- **Causa original:** la prueba de identidad `_verified_action_owner` aceptaba un `signed_in_handle` correcto de la pestaña del objetivo sin mirar los *siblings* del mismo Chrome. Una barra lateral desactualizada de la cuenta A podía coexistir con una cuenta B visible en otra pestaña o con login/challenge. Si el cookie de sesión faltaba, el inspector de siblings también omitía los conflictos negativos.
- **Cambios implementados:** [PR #394](https://github.com/michels-lab/IG-Cleaner-Pro/pull/394), SHA candidato `d5372d18bb076ff849a86c692d51f4651c80c90b`; verificar hermano con sesión distinta/challenge/login aun con cookie ausente; invalidar `ds_user_id` previamente ligado; conservar la optimización de NO navegar repetidamente al perfil del dueño. Cuatro nuevos fixtures de conflicto y pruebas de contexto Playwright realista, [auditoría](docs/audits/2026-11-19-verified-owner-visible-sibling-guard.md).
- **Pruebas revisadas:** CI principal, Profile Counts, Desktop rendered y Android About **SUCCESS en el SHA candidato**; Windows integrada **EN CURSO** al hacer esta anotación. No llamar P0 cerrado ni integrado hasta PR+CI exactos; aceptación física A/B real e Instagram pendiente.
- **Avance global:** **50% estimado (6/12 hitos)** de la ruta final P0 v120.81, **sin incremento**, porque se mejoró la seguridad de código pero siguen sin completarse los seis hitos de prueba real/distribución. Publicada v120.80, `release_hold=true`. Próximo: terminar CI Windows; integrar PR al pasar, verificar fuente, ejecutar QA propietario con dos sesiones, luego actualizar Main Repo con fase/fecha/SHAs. Si acceso al master no disponible, declarar `MASTER_SYNC_BLOCKED`.

---

## 2026-11-19 — Granada: avance global 50% (6/12) y convergencia #391/#392/#393

- **Alcance fijo:** cierre P0 funcional y validación para v120.81, **no porcentaje de líneas ni roadmap infinito**. [Tablero local](docs/PROJECT_PROGRESS.md) y [estado estructurado](.michelslab/project-progress.json); la misma síntesis debe aparecer en el Main Repo.
- **Integrado:** #391 aisla la sesión de robot de cada ventana; #392 protege Cancel Batch con WAL entre procesos y lo recupera tras reinicio; **#393 fusionado** a `main` como `fd52d8760ae0bc7e6863db123e17cd722b4afd8a`, con escritura de Focus/Reviewed/Pending de todo-o-nada y pruebas de Double Check.
- **Evidencia exacta #393:** 6/6 workflows de PR SUCCESS, incluidos Windows instalado/offline Chrome, CI principal, Profile Counts, Desktop, Android About y antiguo workflow Android Developer (legado de QA, **no** autorización para nueva Developer Edition).
- **Sin certificar:** prueba física real de dos cuentas/ventanas Windows #377, Focus 30 A→B→A y datos grandes #360/#371, Unfollow #164, Cancel Pending #172 y publicación v120.81. Última estable v120.80; release_hold=true. No ejecutar actos en Instagram sin consentimiento.
- **Prevención:** el propietario observó que se omitía el avance global en las respuestas y Main Repo aunque GLOBAL_RULES ya lo exigía. Registrar porcentaje en cada Granada, hitos y justificación, publicar Main Repo y no reportar solo PR/CI.

---
## 2026-11-18 — GRANADA Focus history RAM/disk rollback after denied writes (source only)

- Root cause: `recordRowsHistory()` incremented per-profile in-memory open/reopen history before calling `saveProfileHistory()`; browser quota failure left phantom events in RAM, later persisting during an unrelated write or disappearing after reload. Fix snapshots affected record references/fields and restores in place on failed mutation/write; new uncommitted RAM rows are discarded but persisted ledgers are never touched. Unreadable saved history fails before mutation.
- Extended CI-wired production-function `tests/focus-history-compaction.test.cjs`: existing record twice + new record, simulated rejected history write, exact RAM/disk rollback, preserved event-array identity, successful retry and reload; unreadable history negative case. [Audit](docs/audits/2026-11-18-focus-history-transaction.md).
- Scope #360/#371 source correctness only; real owner's browser, real Instagram actions, A/B physical windows and Android sync remain unverified. Official v120.80 unchanged, future v120.81 unauthorized. No release requested.

## 2026-11-18 — GRANADA #371 · exact failed Focus write diagnostics (source only)

- Found source evidence gap: existing Focus storage warning always reported full v2 cohort size even when the actual final failed write was compact v3, without key or attempt bytes. Added only fixed key, format and attempted UTF-16 bytes as volatile metadata before each save; failed v3 and blocked v2 are distinct. No profile names, cookies, raw localStorage values or provider error messages are exported. Successful retry clears stale diagnostics.
- CI-wired production-function negative fixtures extend `tests/focus-quota-alternative.test.cjs` for failed final v3 quota write, denied SecurityError without v3, privacy, previous cohort survival and retry; preserve original `tests/focus-storage-diagnostic.test.cjs` contract. [Audit](docs/audits/2026-11-18-focus-write-diagnostics.md).
- This fixes observability, **not** a completely full browser; real owner Focus 30, counters #360, Android/browser sync and physical Windows two-window #377 remain open. Official stable v120.80 untouched; v120.81 not authorized.

## 2026-11-18 — GRANADA P0 REST A→B→A and Reviewed durability consolidation (source only)

- Integrated [PR #383](https://github.com/michels-lab/IG-Cleaner-Pro/pull/383) into main at `cc26f5dc`: manual Reviewed confirmation uses a fail-closed two-key durable transaction before UI/session counters or cloud sync. Six exact-head checks succeeded; no real Instagram acceptance and no release claimed.
- Reconciling [PR #382](https://github.com/michels-lab/IG-Cleaner-Pro/pull/382) on top of the atomic Reviewed code in an isolated clean branch: stamp cloud REST calls with app owner, Instagram slot and switch generation; late A→B→A or old-account JWT retries fail closed. Regression tests for race and persistent original histories; [audit](docs/audits/2026-11-18-inflight-instagram-rest-guard.md).
- Existing #360/#371/#377 remain open until physical browser and dual-account acceptance. Release stable v120.80 unchanged; reserved v120.81 not authorized. No account cookies or historical decisions deleted.

## 2026-11-18 — GRANADA Focus cuota almacenamiento (fuente)

- Reproducción lógica #371: v2 compacto todavía puede exceder la cuota de localStorage. Nuevo fallback v3 **solo ante error de cuota**, reversible, conserva la representación entera de la tanda, flags y enlaces originales, sin modificar Reviewed/Pending/protegidos/historial. Con 30 perfiles, 4,091→2,510 caracteres, rond-trip exacto. Si no cabe, falla de forma explícita y no registra revisiones ni abre pestañas.
- Nuevo test de near-quota, error de seguridad, segunda escritura fallida, datos previos intactos y cohort corrupta; CI obligatorio. [Análisis y límites](docs/audits/2026-11-18-focus-quota-fallback.md). No resolver #371 ni #360 físicamente hasta la prueba del navegador real. No release: v120.80 sigue estable y v120.81 reservada sin autorización.

## 2026-11-18 — GRANADA installed two-window slot persistence + Automations keyboard UX (source only)

- Built on merged #376: primary and secondary windows have separate Chrome and file origins, but previous installer installed-smoke tested only primary. Add real installed EXE `--workspace secondary --smoke-startup`, verify separate UI/files and distinct Chrome directories, preserve both synthetic markers across in-place setup and uninstall. This is offline install/persistence evidence, **not** proof of two concurrently open physical GUI windows or genuine Instagram A/B logins.
- The four Automations sections are now visibly named **Analizar / Acciones / Revisar / Historial**, with descriptive subtitles, accessible linked tabpanels, roving tabindex and keyboard navigation (arrows/Home/End). No new robot buttons, no repeated two-account panes, no action or data logic changes. Owner can still use only one task workspace at a time.
- Additional native regression: chooser Cancel performs no Chrome spawn, mutex, file write or backend start. Exact-head Windows installer and desktop Chromium checks required. [Full audit](docs/audits/2026-11-18-two-windows-installer-ux.md) · issue #377.
- Release: existing immutable stable v120.80; reserved v120.81 unauthorized. Physical owner actual two windows and cross-account Focus/Unfollow/Cancel Pending remains OPEN.

## 2026-11-18 — owner-rejected same-window dual accounts, native account picker and Automations rebuild (SOURCE)

- Screenshot from owner's v120.80 installed Windows: multiple overlapping account layouts. Previous implementation's `igc-dual-workspace` rail, injected `DUAL_ACTION_PANEL` and singleton launcher were at odds with user's **two separate app windows** requirement.
- On PR #376: delete obsolete rail/tab-pinning and dual Chrome buttons in actual Desktop HTML, delete injected dual-action UI module and UI-specific regression suite, while retaining backend robot global safety locks and historical WALs. Native `TaskDialogIndirect` offers primary/secondary window selection; original window's mutex, file:// origin and Chrome profile remain exactly in place; secondary is isolated by named mutex, HTML path and user-data-dir. Do not infer signed-in identity from slot name.
- Replace Action/Analysis duplicated summary cards and giant third stats sidebar with single view navigation **Analyze / Actions / Review / History**. Keep existing Action Robot, original issue Review drawer (moved not cloned), current-user history and no invented OK. History's main session/today/7d counters and extra periods; legacy origin filter preserved.
- Regression source: `tests/test_windows_single_window_layout.py`, `tests/test_native_desktop.py`, `tests/dual-workspace-sidebar-contract.test.cjs`, `tests/automation-center-browser.test.cjs`, and Windows preview steps now test standalone and native history. Archived dual-card DOM test files removed because product behavior intentionally retired, not because backend action security was removed.
- Validation requires same-head CI/installed Windows browser evidence and **physical** TaskDialog/two actual windows/account A/B acceptance; not equivalent to unit tests. No real Instagram credentials, click, local data deletion or version/release changes. Stable v120.80 remains latest official; next reserved v120.81 unapproved.
- [Detailed audit and owner acceptance](docs/audits/2026-11-18-automations-origin-integrity.md) · [issue #377](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377).

## 2026-11-18 — GRANADA Windows Automations provenance integrity (development branch only)

- Issue #298: existing Windows activity period tiles and result histories had no owner-facing origin selector; a combined view showed historical unknown-origin OK beside proven robot activity. Added robot/unknown/all source selector across period tiles, action breakdown and 15-entry journal; stated that manual actions are not invented or silently added. Existing browser actions, target WAL, protected sets and account isolation remain untouched.
- Integrity: reconcile all canonical records before applying any provenance filter so a contradictory same-time `robot`/`unknown` pair remains unresolved instead of becoming a spurious OK. Archived warning events retain their recorded origin and timestamp. Negative assertions added to existing `tests/automation-warning-events.test.cjs` which already runs in CI.
- Source branch: `granada/automations-origin-integrity-20261118`; [root-cause and acceptance audit](docs/audits/2026-11-18-automations-origin-integrity.md). No user account access or code publication; v120.80 is still latest official stable. CI exact head, installed Windows visual/manual comparison, owner physical Acceptance #298 and P0 Instagram #360 are OPEN until separately evidenced. v120.81 authorization not granted.

## 2026-11-17 local / 2026-11-18 UTC — FINAL v120.80 published and single-use authority consumed

- [Official v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80), immutable tagged commit `e5396cf2710cbd6d9f9ac7f03e5e6eeef948560b`. [Governed publisher #44235048175](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44235048175) **4/4 SUCCESS**; 9 GitHub SHA-256 recorded public FINAL stable assets, including installed Windows Setup, production-signed Android APK installed/started, exact-commit rendered UI, Desktop standalone HTML.
- PR #374 Focus owner/profile A→B→A isolation merged (7/7), PR #373 Pending HTML explicit zero vs Android stale 52, review pagination, provenance, unique profile counts merged (11/11); PR #375 candidate version and authorized publication merged with **12/12** exact-source checks. Real user Instagram data was not touched.
- Release request now **published/authorized=false**, lastPublishedRun 44235048175, readiness exception v120.80 **consumed**, `release_hold=true` and `owner_final_acceptance.approved=false`. Next `v120.81` is reserved **NOT AUTHORIZED**. No RC, beta or public Developer Edition.
- **Owner acceptance remains pending** for signed-in Instagram Focus/rebound (#360), Android/HTML Pending A/B provenance (#24), real Unfollow/Cancel, simultaneous two-owner action robots and physical Android/Windows behavior. Installed automated QA is not real-account proof. Back up Vault before changing standalone HTML path/browser.
- Detailed [immutable FINAL v120.80 evidence and SHA-256 receipt](docs/GRANADA_V12080_FINAL_RECEIPT_2026-11-17.md). Do not republish tag or reset owners' browser history.

## 2026-11-17 — P0 Android 52 Pending vs HTML 0 · preserve verified empty imports

- Owner observed 52 Pending on Android but 0 in HTML and believes HTML is right. **Not a real-account verification:** Android reads cloud/cached snapshots; standalone HTML can have separate local imported Pending and may show 0 due to missing import or filter.
- Root cause in `desktop/ig_cleaner_pro_v120_27_synced_companion.html`: `pullListSnapshots` ignored freshness of **explicit new empty Pending** because it guarded only `current.length>0`; older cloud Pending could be restored before publication. Fix checks the import timestamp even when local list is empty; missing/partial export never silently clears cloud.
- Native Android `MainActivity.java` and `screen_mobile_workspace.xml`: Pending source distinguished as SAVED REQUESTS vs CACHED REQUESTS, with import date on Requests screen, missing snapshot shown as unknown, account switch resets stale provenance and saved metadata remains scoped in existing local cache. Android now also pages **all** owner/account-scoped `profile_state` review records instead of silently accepting a server-truncated `limit=20000` response; duplicate/invalid pages fail closed, and Home and Focus share this loader. **No Instagram login/actions or destructive data mutation.**
- Offline regressions: `tests/cloud-list-snapshot-freshness.test.cjs` adds exact 52 cloud vs newer explicit 0 HTML and missing-import guard; `tests/test_android_workspace_sync_races.py` checks Android source/cached markers, origin timestamps and A→B→A isolation. Exact-head CI, Android install/render and physical owner verification remain required, not assumed.
- [Detailed audit](docs/audits/2026-11-17-pending-android-html-52-vs-zero.md). Release verified at start: v120.79; this source branch is **NOT published** and does not authorize another release. Preserve Pending history, saved ZIP files, reviewed/protected data and prior cloud snapshots until a verified newer import.

## 2026-11-17 — P0 Granada: native Focus account-transition barrier (PR #374)

- Source-level race discovered: queued Instagram profile switch posted to UI without waiting, allowing a later native IO/Focus job to begin before the account change became effective. Sign out directly rotated auth from UI, and WebView session adoption was not serialized with IO.
- Corrected with IO-thread-only UI handoff latch, serialized logout and WebView auth adoption, owner reset generation bump, and owner/account/generation snapshot verification at all six native Focus entrypoints; A→B→A stale work fails without issuing another Focus operation.
- New production-source regression `tests/test_android_focus_account_transition.py`, detailed audit `docs/audits/2026-11-17-native-android-focus-account-transition-barrier.md`. Physical signed-in two-account Focus acceptance and exact-commit CI are separate requirements, not claimed.
- Work remains on isolated PR #374; published stable still v120.79. Pending Android 52 vs HTML 0 remains separately under PR #373, without release authorization. No client cloud rows, Instagram sessions or user backups modified.

## 2026-11-17 — Operación Granada: Automations action-history casefold reconciliation (source PR)

- Issue #298: read-only Windows Automations statistics used the *first* saved action journal row for a case-insensitive username. Distinct legacy JSON keys (e.g. `Example.User` and `example.user`) with different statuses/timestamps could hide a later verified action or show an obsolete OK; previous regression tested only identical duplicate rows.
- `tools/automation_activity_ui.py` now chooses the latest dated outcome per owner-selected account/task/casefolded username, preserves warning event timestamps across all variants, de-duplicates warnings, and fails closed on equal-timestamp conflicting status/origin. Original WAL, local reviews, Instagram sessions and live actions remain untouched.
- Negative production-function regression expanded in `tests/automation-warning-events.test.cjs`: reverse insertion order, repeated rows, prior Review+blocked events, newer Review, equal-time ambiguous origin, same-handle distinct Unfollow vs Cancel.
- Audit: [docs/audits/2026-11-17-automation-history-casefold-reconciliation.md](docs/audits/2026-11-17-automation-history-casefold-reconciliation.md). Branch `granada/automation-history-casefold-reconciliation-20261117`. CI/installed Windows evidence and exact merged SHA pending verification; no fabricated Chrome/Instagram acceptance.
- Official stable at branch creation: v120.78. Independent v120.79 official publisher was already in progress on an earlier exact source SHA; DO NOT assume this fix is included in v120.79 or modify the release request/hold.

## 2026-11-17 (Mexico) / 2026-11-18 UTC — FINAL stable v120.79 published

- [Official v120.79 release](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.79): 9 SHA256-verified stable assets, exact tag source `b226cc7dbf4d3013959a303a05847ca03c6cd4e2`, [publisher 44204338029](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44204338029) **4/4 SUCCESS**, installed Windows Setup, signed Android APK installed/launched, exact-source Desktop/Android screenshots and integrity.
- Fixed official Android screenshot artifact selection: cancelled-run 186-byte placeholder was rejected; unique complete artifact ID validated with exact SHA/APK/pixel hashes. Repeated publisher succeeded. See [full receipt](docs/GRANADA_V12079_FINAL_RECEIPT_2026-11-17.md).
- Shipped Focus storage compaction, quota-safe retry and preserved historical Reviewed/Pending/Done on inconclusive rechecks. **Real Instagram acceptance not established**; P0 #360/#371 remain open, as do live Windows Unfollow/Cancel and physical Android/Windows sync.
- Release authorization consumed; v120.80 is reserved without approval, release_hold=true and owner_final_acceptance=false remain.

## 2026-11-17 — Granada P0: no borrar revisiones antiguas al cancelar un Recheck

- **Diagnóstico confirmado en fuente:** `markSafeFocusNotReviewed()` borraba `pendingReviewedMeta` de Pending normal y eliminaba `doneSet`/`reviewedMeta` en Followers/Mutuals, aunque esos perfiles podían tener una decisión válida de una tanda anterior. Un reintento inconcluso no debe deshacer una revisión confirmada.
- **Corrección:** commit [`450a859f`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/450a859f537c1cea4577ba7a81c22d5d11d03a24) conserva siempre revisiones previas y solo registra `unconfirmed` para la nueva tentativa; en Pending libera solo aperturas no revisadas, no el histórico confirmado. Fallo al guardar historial revierte el evento en memoria y conserva la tanda; error al guardar Pending restaura la reserva en memoria.
- **Regresiones:** [`c97e1f82`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/c97e1f82020ac0e1a2a7363eebe6e937a2bf374d) añade escenarios para Pending, Pending Double Check, Following, Followers, Mutuals, cuotas insuficientes e historial previo; pruebas antiguas adaptadas sin cambiar su intención ([`5d2e3005`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/5d2e30052606f9f335ad10f9a46807bc04744b92), [`4fafa6de`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/4fafa6de616f535c0aa28a13a10775f8136cee45)). CI conectado en [`9932676c`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/9932676c91212709696c04db4e32531fdace7b96).
- **QA:** [CI exact-commit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44201283993) Desktop `SUCCESS`; Android/RLS seguían en ejecución al escribir este registro. La auditoría anterior de visuales de recuperación (`1d74a4e6`) había pasado. Aceptación física Instagram, rebotes #360 y almacenamiento #371 siguen sin comprobarse en sesión real.
- **Distribución:** ningún release nuevo; el último público sigue siendo v120.78. La reparación solo está en `main`, sin RC/Developer ni cambios de datos del usuario.

## 2026-11-17 — Operación Granada: recuperación explícita de Focus tras bloqueo de almacenamiento

- El propietario reportó «Focus pausado · almacenamiento» y «Sin abrir · guardado fallido» sin pestañas. Una tentativa fallida no es una revisión.
- Código de lote e historial compactos y migración reversible (`27e5d762`, `e9b1c352`), diagnóstico privado (`9c61ab56`), protección ante historial ilegible (`69cc55ab`). [CI verde 3450a638](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44197985712).
- Recuperación explícita: botón Reintentar guardar y abrir, deshabilitados Reviewed/Reopen/Can't review/Snooze mientras el guardado falla; reintento solo con la misma cuenta, sección y cohorte, sin otro lote activo y sin abrir pestañas antes de persistir. Código `7cc0a0f1`, tests `1d74a4e6`; [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44199379873) con contrato Desktop PASS, Android/RLS aún en ejecución cuando se registró.
- Issue [#371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371) abierto; QA Instagram real, rebotes [#360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360), Chrome/Windows/Android físicos sin validar. Último release público v120.78; v120.79 no publicado. No borrar datos del navegador; exportar respaldo.

## 2026-11-17 — InstaCleaner Pro v120.78 FINAL stable published (source and owner QA distinguished)

- **Official stable v120.78 published:** [GitHub release](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.78) at 2026-11-17T21:06:55Z, immutable tag/source SHA `1c75831c59b457171c113978a6acb282d915d71c`. [Governed publisher #44174641647](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44174641647) finished **4/4 SUCCESS**. Nine released assets with SHA-256 digests, production-signed stable Android APK, standalone HTML/ZIP, Windows native Setup/robot ZIP; no RC, beta or Developer binaries.
- PR [#368](https://github.com/michels-lab/IG-Cleaner-Pro/pull/368) versioned and authorized a *single* stable release. Its head `721e07615c0261a8ee228cd2458a03e2ad41e267` passed 10/10 CI/QA before merger. Exact tagged commit `1c7583` then passed separate official publisher authorization, installed Windows, rendered UI, Android production signing + install/launch, checksum and release artifact gates.
- **Product repair:** PR #366 fixed Focus 30 ephemeral batch available-counter loss and missing Reviewed when browser storage fails. Reviewed/recovery modal and manual links are resilient to Chrome tab exceptions; no auto-Reviewed and historical confirmed reviews never deliberately reset. Includes Pending Double Check backup and per-account no-repeat.
- **Owner acceptance pending:** user Chrome real storage failure remains unconfirmed by console; physical Focus 30, previous Reviewed history across HTML file/path/browsers, cross-account A→B→A, live Instagram Unfollow/Cancel, dual autonomous robot work, and physical Windows/Android sync are NOT proven by GitHub CI. P0 [#360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) stays open. Export Vault backup before replacing standalone HTML to preserve site-origin scoped state.
- **Authorization consumed:** release request now authorized=false/status=published with run, commit and date evidence. Manifest currentStableRelease v120.78, nextRelease v120.79 *not authorized*. release_hold=true and owner_final_acceptance=false preserved. [9-asset official receipt](docs/GRANADA_V12078_FINAL_RECEIPT_2026-11-17.md).

## 2026-11-17 — Owner-directed Operación Granada: stable v120.78 publication authorization

- Owner requested **"op granada y release"** after integrated PR #366 and docs PR #367. **Exact-version one-time** final stable v120.78 publication only; not product completion or owner acceptance.
- Release version synchronized in Desktop HTML/About, Android Gradle/versionName/versionCode, production signing metadata and manifest artifact names. Persistent Android signer fingerprint retained; no new secrets or Developer edition.
- Release request now authorizes one normal v120.78 publisher; release readiness carries matching new owner post-publication device-review exception with release_hold=true, unfinished critical acceptance false and open P0 issues retained. The old v120.77 authorization remains consumed in history; no standing permission.
- Official publisher must pass exact-SHA Windows installer + real offline Chromium, Android signed production install/launch, rendered visual Home/About, SHA-256 integrity and update feed. **NOT YET PUBLISHED at staging**; current stable v120.77 until GitHub release evidence confirms otherwise.
- Product changes: Focus 30 no-tabs/rebounding counter root-cause correction [#366](https://github.com/michels-lab/IG-Cleaner-Pro/pull/366) (9/9 source checks), Pending Double Check state/backup, protections for all Focus/Recheck/Double Check variants. Owner physical testing and full P0 #360 remain open.

## 2026-11-17 — Operación Granada: Fusionado el arreglo del Focus 30 que descontaba perfiles sin abrir pestañas

- **Resultado real:** PR [#366](https://github.com/michels-lab/IG-Cleaner-Pro/pull/366) integrada, commit de main `bc75385c0d1a78e2e64124b698b2aa69b6057341`; 9/9 jobs de CI de la versión fuente `91a5a8bc31577ba6de6375baf9211be50dd54dbb` SUCCESS.
- **Reproducción:** en el standalone v120.77 la vista previa de Focus 30 mostraba 30 elegibles, al aceptar no abría ventanas ni Reviewed, bajaban los disponibles y el número volvía tras refrescar. Otra cuenta en otro navegador no presentaba el fallo.
- **Causa en el código:** `activeFocusBatch` se asignaba en memoria antes del guardado del historial; una excepción de persistencia abortaba antes de abrir ventanas o el diálogo. El error exacto de la sesión local sigue pendiente de la consola del navegador.
- **Correcciones:** guardar primero cohorte recuperable, rollback si falla persistencia, mostrar Reviewed antes de pedir pestañas, contener errores por pestaña, reencolar solo intentos expresamente no revisados con rollback si falla guardar, y proteger las rutas Focus/Recheck/Double Check contra avances de ciclos sin persistencia.
- **Regresiones:** `tests/focus-confirmation-storage-popup-regression.test.cjs`, `focus-failed-attempt-requeue.test.cjs` y `focus-storage-all-modes.test.cjs`. Recibo completo: [Granada Focus phantom batch](docs/GRANADA_FOCUS_PHANTOM_BATCH_2026-11-17.md).
- **Sin release:** última FINAL v120.77 conserva el defecto; v120.78 sigue NO PUBLICADA. **P0 #360 permanece abierto** para rebotes posconfirmación / sincronización y QA físico de dos cuentas.

## 2026-11-17 — GRANADA: Pending Double Check full-backup and monotonic no-repeat recovery

- **Bug encontrado:** `exportFullBackup()` omitía `igc_pending_double_check_seen_v1`; restaurar o migrar el estado podía presentar de nuevo perfiles previamente inspeccionados en la segunda ronda, pese a conservar `pendingReviewedMeta` y la navegación guardada.
- **Corrección real:** respaldos completos incluyen `pendingDoubleCheckSeen`. Su importación valida el Instagram activo como ya exige el importador, combina el ledger respaldado con el ledger local más reciente (UNIÓN; nunca rebobina), descarta entradas inválidas, conserva respaldos anteriores sin este campo y actualiza el contador de Pending. El borrado local explícito también reinicia este ciclo, como corresponde al borrado de todo el progreso.
- **Pruebas:** nuevo `tests/pending-double-check-backup.test.cjs` conectado al job Desktop de CI: 45 visitas, lotes 30+15, restauración idempotente, respaldo anterior, valor corrupto, dos cuentas aisladas, conservación de historial previo y limpieza explícita.
- **Publicación:** v120.77 es el último release oficial; el código de Double Check de #364 y este respaldo NO están en un instalador publicado. v120.78 continúa reservada SIN autorización. Los P0 #360 y aceptación de robots con cuentas reales siguen abiertos.

## 2026-11-15 local / 2026-11-16 UTC — v120.77 GRANADA FINAL officially published

- **OFFICIAL PUBLISHED stable:** [v120.77](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.77), tag SHA `7326d3293fabc606ddf336cfedc35c324b63795e`, published 2026-11-16T05:45:01Z. [Governed official publisher 43811216485](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/43811216485) **4/4 required jobs SUCCESS** on the exact tag: permission, native installed Windows Setup/Chromium, rendered Android+Desktop Home/About evidence, production-signed stable Android installed/started, immutable 9-asset checksum-verified publication. No RC/beta/Developer artifacts.
- **Functional source integrated:** PR [#361](https://github.com/michels-lab/IG-Cleaner-Pro/pull/361) fixes reserved visit no-repeat for archived/new-batch handoff and preserves canonical WAL. Release PR [#362](https://github.com/michels-lab/IG-Cleaner-Pro/pull/362) (10/10 exact-head checks) also corrected local Windows denied-token POST socket RST with framed JSON 403, bounded body drain, and an exact denied/authorized negative regression.
- **Evidence/receipt:** [nine exact SHA-256 GitHub digests and owner QA boundary](docs/GRANADA_V12077_FINAL_RECEIPT_2026-11-15.md). Windows installer is not Authenticode-signed; checksum integrity is separate from publisher signing.
- **Authorization consumed:** `.michelslab/release-request.json` marked `authorized=false,status=published`; current stable `v120.77`, next reserved `v120.78` **NOT authorized**. `release_hold=true` and unverified physical owner acceptance retained; no second automated release allowed by this request.
- **Still pending and not claimed:** actual logged-in two-account Unfollow/Cancel Pending and bulk follower scan acceptance, physical Windows/Android state/backups, and Focus counter rebound P0 #360. Keep open issues open; owner validates only official published installers.

## 2026-11-17 — Granada: Pending Double Check independiente (rama de desarrollo, aún NO publicada)

- Petición: los 45 Pending excluidos de Focus normal por estar revisados deben tener **Pending Double Check** propio, no un botón destructivo que borre la revisión original. Se integró botón `🧿 Pending Double Check 30`, selección múltiple desde la tabla `View blocked`, acción `Revisar otra vez` por fila y `Reiniciar ciclo Pending`. La opción de todos se ejecuta por tandas de máximo 30 para reducir bloqueos del navegador: 45 = 30 + 15, sin repetición dentro del ciclo.
- Nuevo ciclo `igc_pending_double_check_seen_v1`, almacenado con el proxy de localStorage ya aislado por perfil de Instagram. Al intentar abrir se persiste el identificador ANTES de pedir pestañas Chrome. Un ciclo agotado NO se reinicia silenciosamente y A→B→A conserva cada historial.
- La segunda revisión se identifica con `activeFocusBatch.reviewMode='double'` y sigue usando el modal de confirmación real. Una revisión previa NO resuelve la tanda nueva por accidente; `Could not review` preserva `pendingReviewedMeta` y `pendingOpenedSet`; al confirmar nueva decisión se archiva el registro previo en `previousReviews` y se agrega evento de historial. No se cambia ningún estado de Instagram ni se declara un `Unfollow/Cancel Pending` real.
- Prueba offline `tests/pending-double-check.test.cjs`: 45 en 30+15, sin segunda tanda sobre una activa, no-repeat, reinicio explícito, selección individual/grupal, preservación de metadatos y WAL, reanudación tras recarga y aislamiento por cuenta. Se conecta al job principal de CI.
- **Estado de publicación:** código en PR pendiente de QA. La última estable sigue siendo **v120.77**; v120.78 continúa reservada y **no autorizada**. El P0 #360 de contadores y la validación de robots con cuentas reales siguen abiertos.

## 2026-11-15 — Granada v120.77: integrate verified no-repeat fix; stage stable-only owner physical review

- **Integrated functional source:** #361 merged into main at `eef1d6ed23bb97d547d24151ad83a986841aef05` after all five PR-head workflows succeeded. Both `ActionRobot.attempted_history` and `_set_aside_incomplete_batch_under_lease` now exclude already-reserved Chrome visits without needing a click WAL, including previously manually opened profiles. Historical confirmed zero-click evidence stays reviewable, while uncertain-click records remain ineligible for automatic replay.
- **Proof:** two explicit offline regression fixtures in `tests/test_action_batch_history.py` demonstrate crash between visit reservation and action history, saved-cohort handoff, account/task isolation, protection and byte-preserving source history.
- **Additional Windows CI bug found during release staging:** PR #362 Windows integrated test `test_authenticated_local_bridge_matches_exact_account` failed on a denied token POST with `ConnectionAbortedError [WinError 10053]`, caused by server closing with an unread POST body. The local bridge now drains only bounded (≤64 KiB) denied POST request bytes, returns explicit `Content-Length`, retains the 403 and all CORS/auth guards; regression rejects wrong token and origin with JSON 403 even for an 8 KiB body, then checks that the authenticated account route still works. No action is executed and no WAL is rewritten. Exact-commit Windows CI must prove the repair before merge. The real owner Instagram relationship actions and full Windows/Android device behavior are NOT claimed tested.
- **Owner request and scope:** the owner explicitly requested doing the Granada work and then publishing a normal stable build for their own hands-on verification. Reserve exact `v120.77` with a one-time device-review release exception, preserve `release_hold=true` and `owner_final_acceptance.approved=false`, do not close #360/#164/#172/#176; previous v120.76 authorization remains consumed.
- **Governed distribution:** candidate must pass exact-SHA CI, installed Windows Setup, installed production-signed stable Android, real Home/About UI screenshot checks, SHA256 and update feed. Publisher creates only immutable final stable `prerelease=false` assets after those green; no RC, beta or Developer binary. Until publisher succeeds, official stable remains v120.76.

## 2026-11-15 — GRANADA: no ofrecer como reutilizable un perfil cuya visita ya se reservó (source only)

- **Causa reproducible en código:** `ActionRobot.attempted_history` **y** `_set_aside_incomplete_batch_under_lease` construían `reusable_usernames` desde `original_targets` comprobando el journal de clics, pero omitían el ledger duradero `*-target-visits.json` (el handoff también omitía visitas manuales). Un cierre entre reservar la navegación y guardar un resultado deja el usuario en `visited_usernames` sin `journal[username]`: el backend rechaza la nueva acción, mientras la lista de UI todavía lo ofrecía para otro lote.
- **Corrección:** ambas rutas usan el ledger canónico (`_visited_usernames`) también para filtrar `reusable_usernames`. Se mantienen las excepciones históricas de **cero clic comprobado** con entrada de journal válida y las exclusiones de cuentas protegidas y navegación manual. La respuesta sigue siendo solo lectura; no se borra, reescribe ni completa ningún WAL o visita.
- **Regresión negativa:** `tests/test_action_batch_history.py` añade los casos `test_archived_reusable_excludes_reserved_navigation_without_action_wal` y `test_set_aside_handoff_excludes_crashed_and_manual_visits` para reproducir reserva sin journal, fallo seguro de primera interacción, clic incierto, protegido, apertura manual, nuevo intacto, cuenta/tarea separadas y conservación byte a byte del historial.
- **Estado:** cambio en rama de fuente; ejecutar CI sobre SHA de PR y validar interfaz Windows instalada antes de merge/publicación. **No se afirma** verificación física de Chrome ni resultado real de Unfollow/Cancel Pending. Estable publicada `v120.76` sin modificar; `v120.77` no autorizada, ninguna RC/Developer Edition.

## 2026-11-09 — GRANADA P0: corregir CI Windows falsamente verde tras fallar pruebas de robots

- **Prueba real del fallo:** la ejecución integrada Windows #1317, commit `65218336`, reportó éxito del instalador, pero el registro de `test_dual_action_workspaces.py` contenía **dos FAIL**: se esperaba `ValueError` para un WAL corrupto y `review_one` devolvía la vista vacía. El bloque PowerShell corría `test_dual_action_coordinator.py` después y sólo comprobaba `$LASTEXITCODE` del último comando; por eso una segunda suite exitosa ocultaba la falla.
- **Código corregido:** `review_one` comprueba el WAL solicitado aunque no haya lote abierto. `start_one` y `preflight_new_one` validan WAL de Unfollow **y** Cancel Pending de la cuenta antes de iniciar una nueva tarea, de modo que cambiar de tarea no esquive una advertencia de integridad. La otra cuenta conserva el funcionamiento independiente; no se reescribe ningún WAL.
- **CI corregida:** Windows comprueba inmediatamente `$LASTEXITCODE` de `test_robot_interlock.py`, `test_action_scoped_admission.py` y `test_dual_action_workspaces.py`, con `throw` para impedir verde engañoso. Nuevo test `test_windows_ci_exitcode_gate.py` ejecutado tanto en Linux CI como en Windows asegura que nunca se vuelva a separar una suite de su comprobación de salida.
- **Límites:** la ejecución anterior **no** es evidencia de éxito de esa suite; exigir pruebas sobre SHA exacto nuevo y compilar Windows final. Sin tag/release/RC/APK, sin Instagram real, sin publicar v120.72 hasta aprobación y aceptación física.

## 2026-11-09 — GRANADA P0: un WAL de acciones ilegible no apaga ambas cuentas Windows (source only)

- **Fallo reproducido en código:** la protección de tandas JSON dañadas de #344 sólo cubría `*-batch-reviews.json`. Con un robot anterior todavía enlazado en memoria, `DualActionWorkspaces._snapshot_locked()` llamaba a `ActionRobot.snapshot()`, que lee `*-actions.json` antes de los resúmenes protegidos. Un JSON de acciones truncado o con tipo incorrecto levantaba `ValueError` y hacía fallar toda la vista de A+B. En arranque frío, sin tanda activa, un WAL roto también podía pasar desapercibido como lista vacía.
- **Arreglo:** recuperar sólo la lectura de estado de la cuenta afectada; mostrar `blocked` y contadores `null` desconocidos en vez de 0/OK, también cuando el estado se restaura en frío; preservar si el worker realmente sigue activo y continuar presentando los datos de la otra cuenta. Los resúmenes read-only validan ahora el WAL por propietario/cuenta/tarea incluso sin tanda abierta, señalando `unverifiable` sin inventar aprobaciones. Se impide `start_one` y `preflight_new_one` en esa cuenta mientras el WAL de cualquiera de sus dos tareas sea ilegible, aunque se intente iniciar la otra tarea. `review_one` tampoco afirma una tanda vacía cuando el WAL solicitado está corrupto. Ni Chrome, ni históricos, ni protecciones se escriben durante esta recuperación.
- **Regresión:** `tests/test_dual_action_workspaces.py::test_damaged_action_journal_blocks_only_its_own_warm_lane` prueba dos tipos de WAL dañados en A, la excepción original de `ActionRobot.snapshot()`, la vista B independiente, contadores desconocidos, preservación byte por byte y relectura tras un reinicio sin robot ligado. Todas las pruebas son offline; aprobación y clic incierto permanecen prohibidos.
- **Liberación:** PR de fuente solamente; `v120.71` sigue como estable publicada, `v120.72` no autorizada. Instagram real, ZIP original y dos robots de acción simultáneos requieren aceptación independiente.

## 2026-11-09 — GRANADA: bloquear edición concurrente de tandas entre procesos Windows (source only)

- **Riesgo P0 concreto:** `ActionRobot.approve_batch` ya usa bloqueo OS global+owner/account (#340); sin embargo, `replan_incomplete_batch` (p. ej., 40→10), `set_aside_incomplete_batch` (apartar tanda para otra nueva) y `defer_protected_batch` (archivar tanda por perfiles protegidos) aún modificaban el archivo de lotes bajo `threading.RLock` local. Abrir edición pública y Developer en procesos Windows separados podía producir lectura/escritura de una misma lista en plena acción, perder `carryover_targets` o hacer que se mostrara un lote como archivado mientras otro robot lo ejecutaba.
- **Solución:** los tres métodos comprueban confirmación exacta de propietario, cuenta, tarea, id y tamaño, adquieren `self._lease_factory(self.data_dir,owner,account).acquire()`, ejecutan toda la lectura/revalidación + escritura atómica bajo el mismo `ScopedActionLease` OS que protege un clic real, y lo liberan incondicionalmente `finally`. Si otro proceso tiene la acción, deniegan la modificación antes de leer y sin cambiar ni un byte del WAL o la tanda; no ejecutan Chrome ni acciones en Instagram.
- **Pruebas:** `tests/test_action_cohort_mutation_lease.py` usa `ActionLease` de producción para simular segunda app; bloqueo de replanificación/archivado/protegidos, evidencia byte-a-byte original, preservación de clic incierto, carryover sin reabrir perfiles, cuenta B y confirmación incorrecta, liberación de bloqueo tras éxito y errores. Integrado explícitamente como paso Linux y Windows para evitar regresiones.
- **Liberación:** sin release, RC, instalador ni APK nuevos hasta aceptación con el ZIP completo y con los dos perfiles reales en Chrome; los tests offline no confirman acciones reales.

## 2026-11-09 — GRANADA: abrir perfiles Review en tandas canceladas por cuenta (fuente, sin release)

- **Fallo funcional:** #338 ya enseñaba los totales de tandas canceladas por cuenta, pero ocultaba definitivamente el detalle de los perfiles cuando un lote pasaba a `deferred_at`; `review-one` consulta únicamente la tanda todavía abierta. El propietario no podía localizar los **clics inciertos y pendientes originales** desde la UI después de cancelar una tanda.
- **Corrección real:** `ActionRobot.deferred_batch_details` lee exclusivamente un lote archivado concreto (owner + account + task + batch_id), valida el conjunto original de hasta 1.000 perfiles, sanitiza cada estado mediante `_public_action_record`, mantiene `possible_click` y `safe_no_click` sin escribir un byte del WAL. `DualActionWorkspaces.archived_detail_one` exige confirmación de lectura exacta, el bridge nativo Windows expone ruta local autenticada `archived-detail-one` y rechaza en Developer.
- **Interfaz:** botón **«Ver perfiles · Review primero»** en cada archivo cancelado, con búsqueda/paginación y prioridad visual: clic incierto amarillo arriba, pendientes sin acción, no disponibles, ya resueltos sin clic y acciones confirmadas verdes al final. Un botón secundario **«Abrir perfil solo para revisión»** aparece únicamente en registros con posible clic real y resultado incierto; requiere confirmación explícita y reutiliza `open-review-one` que consulta WAL original y abre exclusivamente el Chrome persistente de esa cuenta. No hay aprobación, reintento automático, autofollow ni cambios de relación en Instagram; una respuesta tardía no se dibuja si cambió la cuenta/tarea.
- **Pruebas:** se expanden `tests/test_dual_action_archived_history.py` para recuperación en frío, falsos OK sin outcome, verdes comprobados, clics inciertos, aislamiento A/B, batch inexistente y token local incorrecto; `tests/dual-action-windows-panel-browser.test.cjs` verifica clic real del botón de consulta en Chromium, orden amarillo→pendiente→azul→verde, identidad exacta y cero órdenes de acción. CI Linux y Windows ya ejecutan estos archivos.
- **Liberación:** continuar sin release, RC, instalador publicado ni APK. Pendientes la aceptación real con ZIP completo y dos sesiones Instagram; las pruebas offline no confirman acciones reales.

## 2026-11-09 — GRANADA: impedir snapshots Pending parcialmente truncados aunque haya cientos de usuarios válidos

- **Fallo P0 verificado por el runtime:** tanto el JSON manual `processPendingFiles` como el ZIP `parseZipPending` contaban los registros `relationships_follow_requests_sent` ilegibles, pero permitían publicar el resto si `rows.length>0`. Así un archivo con 725 usuarios verificables y uno ilegible sobrescribía el historial completo del dueño con solo 725. El ZIP por fragmentos ya rechazaba fragmentos totalmente ilegibles (#335), **no** fragmentos mixtos.
- **Cambio real en HTML distribuible:** helper compartido `pendingUnreadableEntries(data,source)` inspecciona registros declarados en JSON nativo (incluidos fragmentos `pending_follow_requests_N.json` y legado `label_values`). Rechaza si algún registro declarado no aporta usuario verificable, también cuando una identidad secundaria de `string_list_data` resulta ilegible. Los duplicados válidos se cuentan como fuente pero se deduplican normalmente. Importaciones manuales y ZIP fallan **antes** de modificar `pendingRequestsRaw`/`savePendingRequests`, con nombre de archivo en ZIP y mensaje claro de reexportar/verificar; las aprobaciones, abiertos, protegidos y resultados previos permanecen.
- **Pruebas con JavaScript real:** `tests/pending-zip-completeness.test.cjs` valida 725 usuarios/726 registros válidos (incluyendo duplicado), fallo sin persistencia de un archivo con un registro ilegible, fallo en segundo fragmento aun con el primero bueno, rechazo de identidad secundaria dañada, lista explícita vacía, `label_values`, cuenta activa. `tests/pending-zip-shards-runtime.test.cjs` valida ZIP con fragmento parcialmente ilegible y varios hijos. Suite existente Linux y Windows ejecuta ambos scripts.
- **Sin release/RC:** esto no sustituye comparar el ZIP real original y la verificación de cancelación/unfollow de las dos cuentas; las pruebas son offline.

## 2026-11-09 — GRANADA: evitar importación manual Pending bajo otro perfil (source only)

- **Fallo funcional:** `processPendingFiles()` permitía importar uno o varios archivos `pending_follow_requests*.json/.html` con `await readFile(file)` sin comprobar la identidad de cuenta activa. Cambiar de cuenta Instagram durante la lectura hacía que `pendingRequestsRaw=...` y `savePendingRequests()` publicaran los Pending de A en el espacio de B, aunque el ZIP completo `applyZipCore` sí verifica el ámbito de cada importación.
- **Corrección:** congelar `zipImportScope()` del propietario/perfil antes de leer, llamar `assertZipImportScope` después de **cada** lectura asíncrona y nuevamente **antes de escribir** el snapshot; excepción capturada conserva el historial anterior y presenta aviso de cuenta cambiada/no verificada. No se ejecutan bots, clics o navegación de Chrome.
- **Pruebas reales del JS distribuible:** `tests/pending-zip-completeness.test.cjs` extrae el runtime exacto del HTML, simula un ZIP manual con 2 fragmentos, cambia de cuenta antes del segundo resultado, exige cero writes y conservación byte-lógica de la lista anterior, valida importación normal con 725 solicitudes y pérdida de verificación del perfil. Las rutas Linux CI y Windows integrado ya ejecutan esta prueba.
- **Liberación bloqueada:** no publicación, RC, instalación o actividad real en Instagram. Seguir esperando el ZIP del propietario y aceptación de ambos perfiles por separado.

## 2026-11-09 — GRANADA: consultar tandas canceladas por cuenta (source only)

- **Fallo funcional:** tras cancelar una tanda por cuenta (#333) sus entradas se conservan como `deferred_at` en el WAL de revisiones. El panel dual muestra únicamente `review-one` (tanda pendiente), así que la lista cancelada desaparece del flujo habitual y obliga a buscar registros técnicos. La necesidad de revisar primero advertencias de la tanda cancelada persiste.
- **Corrección:** `DualActionWorkspaces.archived_one` llama al `ActionRobot.deferred_batch_history` ya existente con **owner + account + task** exactos y confirmación de lectura; devuelve sólo 20 resúmenes redacted, sin los perfiles, cookies ni rutas de Chrome. API autenticada `POST /api/actions/dual-action-workspaces/archived-one` de Windows estándar, no habilitada para Developer. Nuevo botón por carril **«Ver tandas canceladas»**, con número histórico, lote, fecha, registros de acción, perfiles intactos y protegidos; distingue Cancel Pending de Unfollow y NO marca Reviewed/OK. Cambiar de tarea borra los resultados obsoletos; respuestas atrasadas no se atribuyen a otra cuenta.
- **Pruebas:** nuevo `tests/test_dual_action_archived_history.py` para recuperación tras reinicio, dos cuentas y tareas, evidencia de posible clic preservada byte a byte, propietarios incorrectos, token falso y ruta HTTP real local. `tests/dual-action-windows-panel-browser.test.cjs` prueba botones auténticos de Chromium, identidad A/B, límites y prohibición de cualquier POST de inicio, cancelación, aprobación o navegación. CI Linux + integrada Windows obligatorias.
- **Sin release:** pendientes originales del ZIP #317 y aceptación del propietario en sesiones reales; las comprobaciones offline no cambian relaciones en Instagram. No RC/tag/setup/APK ni versión nueva.

## 2026-11-09 — GRANADA: bloquear ZIP Pending parcialmente ilegible (SOURCE ONLY)

- **Fallo funcional restante tras PR #334:** `parseZipPending` comprobaba `expectedRows>0 && !all.length` solo a nivel del ZIP completo. Si una parte `pending_follow_requests_1.json` contenía cientos de perfiles legibles y otra parte JSON formalmente válida declaraba solicitudes pero no tenía ni un @usuario extraíble, `all.length>0` permitía guardar únicamente la primera parte y reemplazar el snapshot original, ocultando la pérdida de la segunda.
- **Corrección:** validación por **cada fragmento reconocido**: una parte sin perfiles verificables solo puede estar vacía cuando declara explícitamente `relationships_follow_requests_sent: []`. Una parte no vacía pero ilegible, o HTML no corroborado, aborta la importación completa *antes* de asignar `pendingRequestsRaw` o llamar `savePendingRequests()`. Error visible identifica nombre de parte y señala que los Pending anteriores se conservaron. No altera WAL/Review/protecciones, ni confunde Recent con Pending.
- **Regresiones reales del JS distribuible:** `tests/pending-zip-shards-runtime.test.cjs` añade ZIP sintético mixto (350 solicitudes válidas + segunda parte declarada no reconocible), verifica error explícito, **cero escrituras**, mismo snapshot anterior; cubre además un tercer fragmento explícitamente vacío que debe aceptarse junto a dos fragmentos legibles (725 usuarios). Conserva pruebas previas contra fragmentos corruptos, importador manual duplicado y separación de categorías.
- **Limitaciones:** archivos sintéticos y CI, NO ZIP del propietario ni validación de sesiones Instagram reales. No liberar versión ni declarar issue #317 resuelto. Mantener release freeze y sin RC.

## 2026-11-09 — GRANADA Pending ZIP dividido + importador manual único (SOURCE ONLY)

- **Causa P0 reproducible:** `zipCategoryFor` reconocía sólo `pending_follow_requests.json`, mientras el clasificador genérico de `Array<{string_list_data}>` convertía las partes `pending_follow_requests_1.json`, `pending_follow_requests_2.json` (y `recent_follow_requests_1.json`) en **Followers**. Un ZIP con segmentos de solicitudes enviadas podía mostrar menos Pending y contaminar el conjunto Followers. Ahora acepta sufijos `_N` por categoría y honra la categoría reconocida del payload **antes** del fallback de array genérico; Recent/Blocked/Following/Followers permanecen separados.
- **Segundo defecto confirmado:** en el mismo HTML, un script de compatibilidad posterior asignaba `window.processPendingFiles=async function(){...}` y **reemplazaba** al importador manual `async function processPendingFiles()` corregido en PR #316. El segundo handler guardaba `dedupePending([])` cuando algún JSON inválido/equivocado/parcial no producía filas, con posible borrado de la fotografía histórica sin autorización. Eliminada sólo esa asignación duplicada, conservando el importador transaccional que primero valida **todos** los archivos, conserva snapshot previo si falta evidencia y restablece filtros al importar.
- **Pruebas de regresión:** `tests/pending-zip-shards-runtime.test.cjs` ejecuta `zipCategoryFor` y `parseZipPending` **reales extraídos del HTML distribuible**. Importa 725 solicitudes en dos segmentos, exige clasificación exacta de todas las categorías, verifica primero/último objetivo, una única persistencia y conservación del snapshot si un tercer fragmento JSON es inválido. Exige además que sólo haya un importador manual. `tests/pending-zip-completeness.test.cjs` continúa verificando el rechazo de importaciones manuales corruptas, parciales y de categoría incorrecta. Ambas exigidas por CI Linux y Windows integrado.
- **Límite:** sólo fuentes y fixtures offline; los 725 objetivos son sintéticos, NO el ZIP real del propietario. Mantener issue #317 abierto hasta confrontar número y usuarios primero/último del ZIP original, lotes sin repetición, sesiones de Instagram, instalador Windows y aprobación explícita. **Sin release, RC, tag, APK ni cambio de versión.** 

## 2026-11-09 — GRANADA: cancelar una tanda exacta en una de dos cuentas (SOURCE ONLY)

- **Defecto funcional**: el panel Windows de dos cuentas sólo ofrecía `Pausar esta cuenta`; no existía `Cancelar tanda` independiente, y una tanda guardada después de reiniciar no tenía su robot vinculado a memoria, por lo que `ActionRobot.cancel_current_batch` la rechazaba. El propietario no podía archivar la tanda cancelada sin arriesgar la continuidad de la otra cuenta.
- **Implementación**: nuevo botón `Cancelar tanda (conservar historial)` en la tarjeta de cada cuenta de `Automations`. Exige cargar la tanda original y confirmar el `owner`, `account_key`, tarea Unfollow/Cancel Pending y `batch_id`. Nueva ruta del puente local autenticado `POST /api/actions/dual-action-workspaces/cancel-batch-one` utiliza `DualActionWorkspaces.cancel_batch_one`, no otro robot ni navegación a Instagram. El modo Developer ordinario sigue rechazando esta ruta.
- **Integridad**: si el robot de esa cuenta está activo, se solicita la cancelación a su `stop_event`; no se inicia otra acción, pero la visita actualmente en curso puede acabar antes de archivarse. Si la tanda sólo existe en el disco tras reiniciar, el controlador toma el **bloqueo OS global y por cuenta** (o el cohorte compartido si la segunda cuenta continúa en paralelo), comprueba que es la última tanda pendiente exacta y registra `deferred_at/cancelled_by_owner_at/deferred_reason=owner_cancelled` sin modificar el WAL, las protecciones ni los resultados inciertos. La cuenta hermana no se pausa ni se reescribe. El código de archivado canónico es compartido con el cancelador antiguo.
- **Regresiones negativas**: `tests/test_dual_account_cancel_batch.py` cubre cancelación desde reinicio, historial original con intención de clic incierto, lote equivocado, owner/task/account distinto, lease interproceso ocupado, ruta con token incorrecto y cancelación del worker A mientras B sigue vivo. El Chromium de `tests/dual-action-windows-panel-browser.test.cjs` comprueba que no se envía POST sin cargar una tanda y que la cancelación exacta no inicia acciones ni pausa a B. Añadido a Linux CI y Windows integrado.
- **Límites**: pruebas offline y de Windows CI no comprueban sesiones Instagram reales. Dos acciones simultáneas requieren el consentimiento explícito ya existente; no hay publicación de versión, tag, RC, instalador ni APK. Congelación de release intacta y validación de cuenta real PENDIENTE.

## 2026-11-08 — GRANADA Automations: historical Review event counting (SOURCE ONLY)

- **Root cause / user-visible failure:** `/api/actions/history` exposed only the current canonical per-target `status`/`at`. A later verified `ok` replaced an earlier `review` or `error` in the Automations metrics, even though that warning was preserved under the existing `attempt_history`. Warnings were incorrectly erased from the earlier hour/day; the last verified action could appear sound without its preceding attempted failures.
- **Fix:** The *read-only* history endpoint now returns `warning_events` with only historical status/time/known robot origin per exact owner/Instagram workspace/task. No stored journal changes and no browser navigation. Excludes prior success/unknown statuses, malformed dates and duplicate identical warning snapshots. No older diagnostic messages, browser URLs, cookies or click-WAL fields are exported.
- The native Automations sidepanel counts each saved historical warning independently in its original exact time window, even when a later verified OK exists; it continues to count that latest confirmed action once, never mistakes `already_not_requested` for a clicked cancellation, and distinguishes `Hoy` from rolling 24 hours. Warning label clarifies these are **events**, not unique accounts.
- **Negative fixtures:** `tests/test_automation_warning_events.py` covers archived warning survival, strict source-account/task separation and redaction; `tests/automation-warning-events.test.cjs` covers repeated records, warning + confirmed OK, local-midnight boundaries, old errors, no-click states and old warning from before this native app session. Both run in Linux CI and integrated Windows preview on their exact PR commit.
- **Status:** No live owner's Instagram, no release or installation claim. CI outcome must be inspected separately; physical account and larger manual/robot combined provenance remain PENDING. Keep release freeze / no RC / no version bump.

## 2026-11-08 — GRANADA dual-Chrome blocked identity status cannot revive (source-only)

- **Root cause:** `tools/dual_robot_lanes.py::_report` previously accepted a late `verified=True` callback after the same lane had already entered `blocked` (e.g. wrong Instagram login or challenge). It could overwrite the failure and the next cleanup could incorrectly classify the browser as an ordinary `closed` session. No fixture covered this precise late-callback transition.
- **Change:** terminal `blocked`, `stopped`, and `closed` states now ignore late browser status callbacks. Explicit owner-authenticated `restart_one` resets the named lane to `starting` so genuine recovery remains possible without touching the sibling lane, saved Chrome profiles, batch history or action WAL. Existing no-action read-only authority is unchanged.
- **Negative regression:** new `tests/test_dual_lane_terminal_status.py` reproduces wrong-owner `blocked` -> stale `verified`/`login` and verifies the lane stays blocked; confirms sibling keeps running and only explicit restart enables a fresh verified state. Source-only test; no real Instagram account or Chrome accessed.
- **Dual-window launch recovery:** `tools/dual_chrome_sessions.py` now validates malformed requests before touching Chrome, returns a neutral window-A error if the first process fails, and best-effort terminates only the newly launched first child when B fails, leaving all persistent login directories intact. The message explicitly warns the owner to close any remaining A window before retrying. New negative regressions in `test_dual_chrome_sessions.py` cover malformed input, first-window failure and B-failure partial child cleanup. 
- **CI wiring:** exact-source unit checks are required in Linux general CI and integrated Windows preview; status remains unknown until those actual jobs finish.
- **Evidence:** commits and PR CI must be checked independently; physical owner identity/Unfollow/Cancel and two concurrent relationship-changing action workers remain **PENDING**. No RC, version bump, stable release, tag or installed app claim.

## 2026-10-27 — GRANADA source-only two independent Chrome robot lanes (NO RELEASE)

- Owner explicitly vetoed premature releases. `release/release-readiness.json` remains `release_hold=true`; no tag, version change, publishing request or updater change in this source block.
- Found the root of the two-account gap: original dual Chrome windows only launched separate human login profiles; the single `ActionRobot` continued using one legacy browser, one serialized action journal lease and a shared UI action status. Implemented `DualRobotLanes` as **two concurrent independently controlled Playwright Chrome workers** with one persistent SHA256(owner, account) profile directory each, visible-account proof from the actual Instagram UI, challenge/wrong-owner fail-closed, per-lane states and stop/restart, and application-shutdown cleanup.
- New Windows loopback endpoints: token protected `/api/actions/dual-robots/start|stop|stop-one|restart-one` and owner-bound `GET /api/actions/dual-robots/status?owner=...`. Developer Edition normal actions are still disabled. GUI in profile rail: run two read-only robot identity checks, see distinct A/B states, stop/restart a selected account, stop both; human Chrome windows must be closed first if they use the same session directory.
- Fixed real UI bridge integration: existing `Open both in separate Chrome windows` button was calling a lexical bridge function unavailable to its module. It now uses `window.igcLocalActionRequest`, the same session-token authenticated localhost transport used elsewhere in the app; real browser regression verifies the previously broken action.
- Negative offline tests cover simultaneous worker execution, directory isolation, exact owner and account consent, wrong owner rejection, one-lane failure, independent stop/restart, token-protected HTTP start/status/stop, and NO relationship actions. Real Playwright app-window rendered test checks capability preservation and real controls. **Mutating Unfollow/Cancel workers still remain serialized intentionally** until per-account action admission leases, durable WAL, true exact-target and physical Instagram owner acceptance are proven. Existing action history and protected profiles untouched; issue #176 remains OPEN.

## 2026-10-27 — OWNER RELEASE FREEZE: previous v120.71 was premature

- Owner explicitly rejected publishing releases before the requested features and actual-app verification are complete. V120.71 is an already-published historical fact, **not product-complete signoff**. Stop generating versions, GitHub release tags, RCs, download/update prompts as a substitute for finishing the tasks.
- Current P0 app blockers include #164, #172, #173, #176 plus further account/session, batch, installed app and email deliverability acceptance tasks. In particular TWO Chrome browser windows for manual separate logins is not two independently controlled automated action robots, and the private Instagram real-account verification is untested.
- Introduced mandatory `release/release-readiness.json` with `release_hold=true`, acceptance flags false and named required GitHub issues, `tools/release_readiness_gate.py` fail-closed live issue checks, publisher early and last-moment checks, and CI negative tests. Do NOT authorize v120.72 until owner says product is genuinely complete and has verified real app behavior. Preserve signed v120.71 as historical artifact; do not overwrite.

## 2026-10-28 — GRANADA v120.71 NORMAL FINAL published; authorization consumed

- Confirmed official [v120.71 FINAL](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.71): normal non-prerelease, no draft, 12 assets and published UTC 2026-10-28T00:32:34Z from exact merged commit `74a91104dd2f2f29c88b8abadbff76a6f3bfd466`. Governed publisher [run 40608318126](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40608318126) completed all five jobs SUCCESS including installed Windows public+Developer, signed Android public+Developer co-install, real Desktop/Android rendered Home+About, integrity and updater gating.
- Features: two detachable owner/workspace-pinned InstaCleaner windows and two persistent **manual** Chrome sessions with separate account-specific browser directories (#278/#279). Seven account-safe bulk relationship scan controls (#274/#275) released. No parallel automatic Unfollow/Cancel, and no claim that the owner's live Instagram logins/counts/actions completed. Prior ZIP, protected, historical snapshots and action WAL untouched.
- Reconciled manifest current stable v120.71, reserved v120.72 NOT authorized, and consumed v120.71 one-time release request to prevent duplicate publication. Quickstart/receipt recorded and current documents corrected without changing published binaries.

## 2026-10-27 — GRANADA combined official FINAL candidate v120.71 after #278

- Reconciled stale #277 release-version branch against post-#278 current source without overwriting its detachable per-owner/per-workspace windows or permanent history. The v120.71 candidate includes both saved owner-scoped Instagram live-list controls (#274/#275) and separate manual Chrome session windows (#278), not parallel autonomous action workers. Bumped visible Windows HTML, Android public+Developer version 12071, manifest artifact basenames and one-time governed release request; stable remains v120.70 until real publisher success.
- Safety: two manual Chrome user-data profiles, no cookies copied, no false claim of two independent Unfollow/Cancel robots; preserve action WAL, protected, snapshots and backups. Existing exact-source candidate CI and release publisher complete gates required; physical Instagram account identity verification still pending.

## 2026-10-27 — GRANADA two detachable Instagram workspaces and two isolated Chrome windows

- **Root cause:** multi-account app data was scoped by `account_key`, but active identity was held in a single shared localStorage selector. A second Chrome app tab could pick the wrong account after reload. The old automated browser session is one shared Playwright `user-data-dir`, so enabling two parallel action robots without redesign would risk a wrong-owner click or WAL replay.
- **App UI:** dedicated secondary account selector, `Open as tab`, `Detach to window`, and `Open both in separate Chrome windows`. New tab/window pins the selected account using per-tab sessionStorage **bound to the app login**, with a verified registered `account_key` and URL fragment. Original shared selected profile and legacy namespaces are preserved; Android native selection is unchanged.
- **Chrome:** `DualChromeSessions` requires the exact two different app workspaces/usernames plus manual confirmation; requests two physical Chrome `--new-window` launches with distinct persistent SHA256(owner+account) `--user-data-dir` directories. Login is performed manually in each Chrome window. No password/cookie export, no reuse or deletion of legacy robot Chrome; endpoint is local, token protected, and is not available in Developer's normal action flow.
- **Safety boundary:** two manual browser sessions **do not yet mean two concurrent automated relationship-changing robots**. Existing serial leases, profile verification, WAL, protected and history guards are kept unchanged. No live Instagram data or actions were accessed in CI. Never advertise dual Unfollow/Cancel without a separate identity-bound worker and action regression.
- **Tests:** `test_dual_chrome_sessions.py` exercises distinct directories, owner separation, invalid-input fail-closed, and second-launch failures; real Chromium `two-workspaces-windows-browser.test.cjs` asserts A/B detached profile pinning, reload independence, and isolated backing state. CI desktop workflow now runs the actual built standalone HTML. Branch is source-only and requires exact-head tests; **published v120.70 remains unchanged**.

## 2026-10-27 — GRANADA verified official v120.70 and integrated scan control source

- GitHub v120.70 **normal FINAL** was published with 12 SHA-256 tracked assets on tag `55a9f1d0865c4280d9ef0f9866b51476f8b8c786` after governed run `40555013922` passed 5/5. Corrected manifest and consumed the obsolete pending authorization to prevent republishing.
- Source-only PRs #274 and #275 now merged into main: visible configurable bulk read settings by verified owner/workspace, no-click identity guard, test suite 6/6 green at #275 exact PR SHA. **These settings are NOT yet in published v120.70** and the actual owner Instagram live full lists are not validated. Next v120.71 must pass fresh gates before FINAL release. Historic source actions, original journals, protected and ZIP data preserved.

## 2026-10-27 — GRANADA original Instagram bundle deep audit + settings discoverability

- Recovered the previously uploaded user's complete `Pasted text(3).txt` (~149 KB Webpack/React bundle) from Project Files, no resend needed. Inspected real constant defaults (50 users/request, 1s baseline, nominal 10s extended rest every 15 search cycles) and five persisted `iu_timings` controls, randomized pauses, 250-page cutoff and sometimes a 30s stepped error retry. These are reference observations, not proof of official Instagram quotas; in InstaCleaner no 429/challenge retries are adopted.
- Source PR #274 had already integrated seven separately validated **read-only-list-only** controls, Recomendado, Más pausado, Personalizado, per-owner/workspace storage and backend route, and passed 6/6 CI. This work now opens the previously collapsed Instagram live-scan settings panel visibly, shows the recommended default and live profile summary, and adds a per-account settings reload button.
- New guard: before any Verify live scan, assert the UI has loaded the saved timing values **for the currently selected exact app owner and Instagram workspace**, refusing to start with a stale visible profile. Auto-refresh selected account on live polling; do not alter Unfollow, Cancel Pending, ZIP, WAL, protected profiles or Instagram authentication.
- [Full source/reference audit and safety rationale](docs/GRANADA_ORIGINAL_REFERENCE_DEEP_AUDIT_AND_VISIBLE_SETTINGS_2026-10-27.md). Source branch only; v120.70 official published package still lacks #274 controls until new separate FINAL, and physical real Instagram list completion remains unverified. New exact-head source/visual/installed Windows/Android CI required, no RC or background release promises.

## 2026-10-27 — GRANADA P0: audit owner's original minified JS, expose real bulk scan safety settings

- Owner screenshot of v120.70's Automations shows no configurable **bulk** pacing controls and misleading `2s rest after 12 pages`. Audited original user-uploaded `Pasted text(3).txt` (Webpack/React, ~149 KB): editable/persistent timings, cycles, rests, per-cycle users and temporary-block warnings. Reused **concepts** not its source or Unfollow code. Audit: [docs/GRANADA_BULK_SCAN_CONFIG_ORIGINAL_CODE_AUDIT_2026-10-27.md](docs/GRANADA_BULK_SCAN_CONFIG_ORIGINAL_CODE_AUDIT_2026-10-27.md).
- Backend `tools/live_scan_settings.py`: Recomendado (default), Más pausado, Personalizado; strict bounds, no less-safe custom values; persisted by exact app login and IG workspace using atomic JSON; saved settings wire through local `/api/actions/live-settings` to new bulk reader per-request page size and rests. Settings frozen per scan; editing locked while scan running; STOP and global Chrome-wide 429/feedback cooldown remain non-negotiable. Corrected `2s` truncation to `2.5s` status and added real member/page progress.
- Windows UI presents a dedicated collapsible `⚙ Ajustes de verificación` with recommended default, cautious/custom values, risk explanation, Save/apply/reset, and account-specific reload. Existing batch/profile Unfollow controls remain untouched. Added tests for validation, persistence, account separation, UI↔backend and scanning state.
- This source PR is NOT retroactively present in published v120.70, no new FINAL authorized. Owner account real Instagram private API acceptance stays open P0; no new negative membership from incomplete pages.

## 2026-10-27 — GRANADA Instagram account-protection controls required before v120.70

- Owner added a requirement to mirror the **protective principles** of their previously supplied reference: pause between collection cycles, rest after every five JSON pages and a longer rest every 25, detect rate limiting/challenges and **stop**, avoid automatic retries and give a persistent owner-scoped cooldown to avoid restart hammering. Implemented in `tools/profile_lists_live.py` and `tools/live_relationship_snapshot.py`: 2.5-second base delay, 12-second cycle rest, 90-second longer rest; page sleeps are interruptible by Stop; server `Retry-After` is honored with at least 30-minute blocking after HTTP 429/403/503 or Instagram `feedback_required`; a successful scan imposes a 15-minute repeat interval. Cached complete snapshots survive blocks, no negative inference on partial results. These timings are conservative app settings, **not official Instagram rate limits or any guarantee against account restrictions**.
- Added offline tests for cycle timing, cancellation without next GET, 429/backoff and persisted per-workspace cooldown across app restart. This version remains FINAL-only candidate pending new exact-head CI; real Instagram availability remains unverified.

## 2026-10-27 — GRANADA v120.70 FINAL staging after real owner's 250-page live list failure

- User's v120.69 installed screenshot showed 250 JSON page cutoff with no complete snapshot. User insisted on their originally supplied code's **principle**, independent same-origin authenticated JSON list requests, **no profile-per-profile browser visit**, and not a literal script copy. [P0 #270](https://github.com/michels-lab/IG-Cleaner-Pro/pull/270) implements 200 requested members, guarded 1500-page budget, 100k unique-member budget, explicit 429/challenge/owner/cursor fail closed and stable-ID set comparison, with progress loaded counts, and passed five exact source CI checks after a flaky Android screenshot rerun. Tests use no real Instagram session.
- Stage v120.70 Windows/Developer and Android/Developer twins plus standalone Desktop, preserving actual official [v120.69](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.69) and its 12 assets unchanged. Authorize a distinct NORMAL FINAL only after exact-source installed Windows/Developer, signed Android public/Developer coexistence, Home/About visuals, SHA256 and official updater-feed checks.
- **Physical real Instagram acceptance is still open**: user's existing failure is real, new API route availability and complete list counts unknown. Do not mark solved or publish any RC; no changes to Unfollow, Cancel Pending, profiles protected, old history, ZIP or action journals.

## 2026-10-27 — GRANADA real-user v120.69 live list 250-page failure: redesign with bulk IDs

- Owner provided a Windows screenshot: `Live list verification unavailable: Live list reached its 250-pages safety limit`; zero complete snapshot. Their explicit requirement: use the principle of the previously supplied JavaScript scanner (authenticated same-origin bulk Followers and Following JSON list pages), NOT copy the source literally and NEVER traverse one profile at a time for this feature.
- Diagnosed `tools/profile_lists_live.py`: previous code already fetched JSON pages without opening target profiles, but used fixed 250-page×100-*requested* sizing (actual returned membership may be smaller). Implemented true bulk unique-ID comparison with up to 1500 bounded cursor pages and 200 requested members each, 100k-member ceiling, fail-closed repeated/stalled cursors, verified owner, read-only GET and 800 ms pacing. `LiveRelationships` now compares immutable numeric account IDs and displays loaded-members/page progress; no ZIP, Unfollow/Cancel/WAL/protected histories are mutated.
- Added offline regression for 275 one-member JSON pages, 250+ incomplete boundary, stalled pagination, invalid/conflicting IDs, and username renames in the two lists. Detailed technical spec: [docs/GRANADA_LIVE_BULK_ID_PAGING_2026-10-27.md](docs/GRANADA_LIVE_BULK_ID_PAGING_2026-10-27.md).
- This branch is **source only**, NOT v120.69 hotpatch. Must pass exact-head tests and later distinct full normal FINAL publisher; physical owner Instagram API availability and actual counts are not verified. Publication status v120.69 remains unchanged.

## 2026-10-27 — GRANADA v120.69 FINAL published; owner download unblocked

- Verified official GitHub [v120.69](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.69) is NORMAL, not draft/prerelease, 12 published assets with separate Windows public/Developer, Android public/Developer and SHA256SUMS; tag points to `3808c58fab35768fc769f1afef270897da014276`, exact [governed publisher 40539017886](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40539017886) finished SUCCESS including five required gates. Last failed run 40530976884 was canceled in Windows Setup; PR #267 bounded watchdog was merged before successful publisher.
- New Windows Automations **Verify live Followers and Following** read-only on-demand screen shipped without ZIP requirement. Strict owner scope, snapshot timestamp, complete pagination, last-complete snapshot isolation; does NOT unfollow. Actual Instagram session endpoints and physical owner's counts remain unverified; no false live acceptance. [Publication receipt](docs/GRANADA_V12069_FINAL_RECEIPT_2026-10-27.md) and [Windows quickstart](docs/LIVE_FOLLOWERS_WINDOWS_QUICKSTART.md).
- Reconciled release manifest current=v120.69, next=v120.70; consumed previous v120.69 authorization status=published, authorized=false; updated README, sync/updater docs and release notes. This source-only receipt updates documentation, does NOT ship a new binary, create an RC or modify already immutable v120.69 assets.

## 2026-10-27 — GRANADA: bounded Windows installer QA rebased after FINAL v120.69 source merge

- Exact original #267 head `c71b7b197fe612404977eb8063563f38b4f85b6a` passed six required CI jobs incl installed Windows, but it predates source v120.69. Merge this guarded process watchdog without rewriting app HTML, release-version metadata or owner-account history. Real Windows Setup `Start-Process -Wait` had no per-child deadline; the common watchdog enforces bounded 75–150s waits, PID/time reporting and process-tree kill. Source tests include a real sleeping child timeout and each Windows CI workflow retains logs on failure. Original v120.69 publisher run 40530976884 on tagged candidate 153fa2bd is independent and must not be altered by this source branch; exact new HEAD tests pending.

## 2026-10-27 — GRANADA user-requested v120.69 FINAL staging: independent live relationship verification

- User requires **Verify live Followers and Following** immediately without ZIP in Windows Automations. Code source #266 merged with seven exact-head CI gates green; account chooser #265 merged with six. Last official v120.68 published with 12 assets via successful publisher 40499536879 at exact tagged SHA `2943e735`.
- v120.69 staged for installed Windows public/Developer and Android public/Developer with persistent signer, standalone Desktop HTML, checksums and updater. The authorized one-time NORMAL FINAL request is conditional on all exact-source rendered and installed tests; does not publish merely from source commit or PR review. No RC, prerelease or changes to original Chrome/WAL/protected accounts.
- User's real Instagram live endpoint access **not verified**; incomplete or >25k list fails closed, no wrong negative relationship conclusion. Actual physical Windows owner acceptance still required. v120.68 remains official until release v120.69 is independently confirmed.

## 2026-10-27 — GRANADA account chooser rebased onto full live lists integration

- PR #265 conflict resolved by joining current main's #266 read-only Followers/Following live snapshots and the original account-chooser safety fix without replacing the full Desktop file with an older source. Git merge commit has two parents; account switch stays guarded during sync/active robot. All exact new-head checks must rerun. Normal FINAL v120.68 already published separately; feature remains source-only pending a later distinct release.

## 2026-10-27 — GRANADA v120.68 normal FINAL staged after source-integrated Pending Unfollow

- Verified previous independent normal FINAL [v120.67](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.67) public with 12 digest-bearing assets at 2026-10-27T10:32:15Z; [governed publisher 40487321040](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40487321040) finished SUCCESS with all five jobs. Previous tag remains immutable.
- New [functional source PR #261](https://github.com/michels-lab/IG-Cleaner-Pro/pull/261) merged as `8ee2f044fca52f335a3128d22f354d9a2eda9d49` only AFTER seven exact-head checks passed, including installed Windows public+Developer and offline real Chromium. Implements Pending/yellow Review for unverified Unfollow, verified safe next-target continuation, and never reclassifies uncertain action as OK from later read-only scans.
- Synchronize Android public+Developer `versionCode=12068`, Windows/Android/Desktop/Developer asset names, manifest next v120.68/current v120.67, signed Android cert provenance unchanged, docs/updater and one-time normal FINAL request. The v120.68 request is conditional on independent exact-source signed installed Windows/Android public+Developer, screenshots, integrity and updater-feed gates; no RC/beta, no false live Instagram acceptance. User-protected records, Chrome session, original saved batch WAL, account data and previous releases untouched. **v120.68 NOT YET PUBLISHED.**

## 2026-10-27 — GRANADA: pending Unfollow verification safely advances to next target (SOURCE PR)

- Owner requirement: if still Following or final relationship unverified, **never mark OK**. Record as Pending/yellow Review and advance to a new profile if authentication is still valid, without repeating a possibly completed click.
- Isolated branch changes post-action read-only verification to explicitly name still-Following as Pending. Only AFTER atomic WAL/result write, a fresh same-owner proof and no login/challenge in any live robot Chrome tab can release an unresolved Unfollow page so subsequent targets proceed. Wrong owner, challenge, blocked outcome or unsafe session still stops. A prior uncertain Unfollow/Cancellation cannot be relabeled successful by a subsequent read-only scan at cohort approval. No original journals/history or protected records cleared.
- Tests for durable pending continuation, no duplicate action, still-Following and absence of stable Follow, and read-only approval no-reclassification for Unfollow/Cancel. Detailed docs [GRANADA_WINDOWS_UNFOLLOW_PENDING_CONTINUE_2026-10-27.md](docs/GRANADA_WINDOWS_UNFOLLOW_PENDING_CONTINUE_2026-10-27.md). All source checks/physical owner acceptance pending. This work is **NOT part of** officially published FINAL [v120.67](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.67) (published with 12 checksum-tracked files on 2026-10-27).
 
## 2026-10-27 — GRANADA: second v120.67 FINAL publisher held by legacy screenshot artifact verifier

- Official [publisher 40484849226](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40484849226) ran on integrated main SHA `02336fb5360f19eb342612b93546b0b1db7ef511`; the installed native Android workflow passed with exactly four distinct Home/complete About images, but publisher rendered-ui-qa job `122124513956` failed: `verify_android_visual_release_evidence.py:31 Missing Home/6 About screenshots`. The downloaded-artifact verifier still demanded eight legacy images; existing strict upstream and master gates correctly rejected fake/duplicate frames. **v120.67 NOT published on this evidence.**
- Isolated Granada correction repairs the actual production release validator to share the collector's canonical four-file contract, check actual binary digest, source SHA, unique PNG contents, exact dimensions/sections/provenance and blank/corrupt/extra negative cases. Wires tests into native Android visual and final release CI, preserves the strict master gate, adds stable retry audit.
- Exact branch head tests, merge and **new official publisher** on a different SHA remain required. Current official stable v120.66 remains untouched; real owner Windows Instagram and Samsung physical acceptance still pending. Existing Chrome, journaling, protected accounts, old cohorts, App HTML and Android runtime assets are unchanged.

## 2026-10-27 — GRANADA: repair Android visual adapter drift on active PR #259

- [Android About CI 40444904289](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40444904289) executed native tests and captured four actual Home/complete About frames (compact+wide), but failed afterward: master adapter still expected obsolete Android section author instead of complete. Do not report the failed exact-head job as passed.
- Patched the same PR #259: adapter now requires four Android frames, exact complete section, unique screenshot digest and correct screenshot platform, keeping Desktop initial unchanged. Added negative tests against legacy eight-frame evidence, obsolete author and duplicate bytes. Universal strict visual gate remains unaltered.
- Latest FINAL published remains v120.66; v120.67 is held until all new exact-head installed UI, signed distribution, Windows public+Developer and publisher gates succeed. Real owner Instagram Unfollow/Cancel acceptance remains open (#164/#172/#230); no user account, cookies or saved journals touched.

## 2026-10-26 — GRANADA v120.67 publication BLOCKED by duplicate Android visual evidence (root cause fixed in source branch)

- Official [publisher run 40443259064](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40443259064) started on exact merged `bed8b620466cae87608775fa09be2a0c75e05782`. Windows installed public/Developer and Android public+Developer installed gates passed, but exact-source [Android About workflow 40443259036](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40443259036) failed **`screenshot[1]: duplicate screenshot bytes`**. Gate remains required; NO v120.67 release is confirmed. Official published stable remains **v120.66**.
- Root cause: native `AboutRenderTest.java` photographed **unchanged full About screen three times** (author/studio/socials) in each viewport; a lenient helper had allowed repeated same-viewport pixels while mandatory `visual_release_gate.py` rightly rejected any duplicate. Fixed with one actual complete About capture plus one Home capture per compact/wide size (4 unique physical PNGs); all native visibility/rectangle assertions for author/studio/portrait/five links remain; pixel/asset/viewport/hash/duplicate gates remain strict, and negative regression catches old identical About captures.
- [Permanent source investigation, failure proof and owner acceptance](docs/GRANADA_ANDROID_VISUAL_DUPLICATE_FIX_2026-10-26.md). Exact-head UI/installer CI and a **new governed publisher must pass** before v120.67 is released; no RC/beta or a fake screenshot. Real Windows Instagram and Cancel Pending acceptance still open.

## 2026-10-26 (local) — GRANADA v120.67 gated FINAL staging: unavailable Instagram target without manual robot error

- Owner's physical Windows screenshot displayed an Instagram unavailable-page template **“Esta página no está disponible”** while the Unfollow robot still showed REVIEW and left Chrome open. The old exact-profile-header readiness wait treated this expected website state as an error. [Source PR #256](https://github.com/michels-lab/IG-Cleaner-Pro/pull/256) merged as `46eaf4858a7a784cf20de90fa9a20c3adf10a2cb` after **all six exact-head workflows passed**.
- New read-only two-observation localized unavailability detector classifies exact URL only, checks no login/challenge and no valid profile heading; never assumes definitive account closure. Save `profile_unavailable` separately from verified Unfollow, yellow uncertain click and genuine navigation error. Close only no-click tab, continue batch; old possible-click WAL stays unresolved even if latest URL unavailable. Historical re-audit separately stores `observed_unavailable` and avoids repeated manual issue loops. [Detailed negative regression and physical QA boundary](docs/GRANADA_UNAVAILABLE_PROFILE_2026-10-26.md).
- Stage v120.67 Android public/Developer versionCode/name, Windows/Android/Desktop artifact paths, visible UI version and one-time normal FINAL request under Michel's standing conditional Granada authority. **v120.66 remains the officially published stable** with immutable prior tag/run 40423739934 and 12 digest-bearing assets. Next publication only after exact-source installed public+Developer Windows, production signed Android public+Developer coexistence, rendered UI, checksum/feed gates. Never create RC/beta or auto-edit an older tag.
- Physical owner Instagram validation of v120.67, actual Unfollow/Cancel Pending confirmations, and protected/history behavior remain **PENDING**. This staged source release does not touch Instagram, Chrome sessions, saved actions, WAL, account records, or protected profiles.

## 2026-10-26 (local) — GRANADA v120.66 FINAL OFFICIALLY PUBLISHED and release receipt reconciled

- [Official v120.66 FINAL stable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.66) published `2026-10-27T00:16:00Z` as normal GitHub release (not draft/prerelease), tag `af291cc6687f527a36fe1d64f31c08615fe216c0`, **12 SHA-256-digested assets**; [governed publisher 40423739934](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40423739934) completed **SUCCESS on five mandatory jobs**, independently validating Windows installed public+Developer, production-signed Android twins, Desktop/Android Home/About visuals, integrity and official update feed.
- [Functional PR #253](https://github.com/michels-lab/IG-Cleaner-Pro/pull/253) merged with green/yellow/grey final outcomes, targeted read-only Review Chrome scan, and second explicitly approved zero-click subset retry. [FINAL PR #254](https://github.com/michels-lab/IG-Cleaner-Pro/pull/254) merged on SHA `af291cc6687f527a36fe1d64f31c08615fe216c0` after seven exact-head checks green. Last untouched target early-rejection found and corrected BEFORE release; historical read-only audit preserved.
- **Post-publication metadata-only reconciliation:** consume one-time request `authorized=false,status=published`; set manifest current stable **v120.66**, next reserved **v120.67 NOT authorized**. Reconcile owner README/sync/update notes and archive [full twelve-asset SHA-256 receipt](docs/GRANADA_V12066_FINAL_RECEIPT_2026-10-26.md). No republish, tag rewrite or changes to binaries.
- **Owner physical QA still OPEN:** real v120.65 Unfollow worked but one last target remained unchecked; installed v120.66 Review recovery and real Cancel Pending have not yet been observed on owner Instagram. Keep #164/#172/#230 active; no Instagram session, personal WAL, protected accounts or saved 10/40 historical batch was accessed or reset.

## 2026-10-26 — GRANADA v120.66 governed FINAL candidate: Review recovery / green-yellow result states

- Owner reports installed Windows v120.65 actually Unfollows, but Chrome closed before the last target was checked. New targeted **Open Review profiles · robot checks** reopens only original saved-cohort Review/untouched profiles in read-only mode. Separate **Retry verified no-click** requires positive fresh Following/Requested observation, verified zero earlier click, and new exact-target user approval. Green OK, yellow Review, grey untouched in the final modal; no original WAL/protected/history/10–40 batches reset.
- Functional [PR #253](https://github.com/michels-lab/IG-Cleaner-Pro/pull/253) merged in `7998564be573ff39eb7e6530336d4832ea6deb86` after **six** exact-head checks all SUCCESS (Windows installed public/Developer, Profile Counts/action fixtures, Desktop rendered UI, Android Developer + About, general CI including Supabase RLS). Historical audit regression was caught by the first CI run and corrected before merge; original historical results preserved.
- [Root-cause, safety cases and physical QA handoff](docs/GRANADA_REVIEW_RECOVERY_AND_COLORS_2026-10-26.md). Real owner installed v120.66 Chrome behavior and Cancel Pending remain **unverified**; no real Instagram navigation or relationship mutation occurred from CI. Existing #164/#172/#230 remain open.
- **Release staging ONLY:** v120.66 Android public/Developer versionCode/name, visible Desktop v120.66, Windows/Android/Desktop/Developer asset filenames and one-time authorized FINAL request. Official **published stable v120.65** remains unchanged until successful governed publisher; previous immutable 12-asset receipt and exact provenance `8570e128`/run 40416690593 preserved. No RC/beta or live owner actions. All exact-head/installed/signing/visual/integrity/updater gates must pass before source merge and independent official publisher.

## 2026-10-26 — GRANADA v120.65 FINAL stable officially published

- [Official GitHub release v120.65](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.65) published `2026-10-26T23:09:53Z`; NORMAL stable `draft=false,prerelease=false`, **12 SHA-256-bearing assets**, exact source `8570e12836afd3fde966eb8c590c7604aaf224a8`. [Governed publisher 40416690593](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40416690593) finished **SUCCESS in all five jobs**, including installed Windows public+Developer Setup and data-safe uninstall, signed Android public+Developer emulator co-install, rendered Desktop/Android Home/About and official release feed.
- Functional [PR #249](https://github.com/michels-lab/IG-Cleaner-Pro/pull/249) merged 9/9 exact-head checks; v120.65 [PR #250](https://github.com/michels-lab/IG-Cleaner-Pro/pull/250) merged **10/10**. New action batches no longer include **any** previous owner/account/task target visit, including pre-click/no-action and already confirmed Unfollow. Durable navigation ledger reserves each target before Chrome visits; separate click WAL, original evidence, protected accounts and saved cohorts remain. Only explicit saved-cohort Continue can retry a proven no-click result. Prior v120.64 owner observed real Unfollow success but v120.65 new-batch owner-device acceptance remains separate.
- Full [v120.65 FINAL release receipt](docs/GRANADA_V12065_FINAL_RECEIPT_2026-10-26.md) retains all twelve official SHA-256 asset digests, signer and staged/installed evidence. One-time authorization consumed as `authorized=false,status=published`; stable manifest v120.65, next reserved `v120.66` **unpublished/unauthorized**. No old tag, assets or local data mutated.
- Source, CI and published installers have been verified; real signed-in owner Unfollow/Cancel Pending per-target acceptance and Samsung physical validation remain independent.

## 2026-10-26 — GRANADA v120.65 governed FINAL candidate (new-batch visited-target exclusion)

- [#249](https://github.com/michels-lab/IG-Cleaner-Pro/pull/249) **merged** into main at `ef60e6710fa2e0bf0c390a7c26edd819c8355ef3`, passing **9/9 exact-head checks**, including Windows installed Setup and real Chromium UI, Android public/Developer, Supabase RLS and offline target-history regression. Real owner reports Instagram Unfollow functions in published v120.64 but NEW batches reopened previously visited profiles. New durable visit ledger, visited-vs-clicked distinction, fail-closed start admission and UI filter are source-complete. No owner Chrome credentials or local accounts were touched.
- Official v120.64 was previously published normally with **12 assets** on exact tagged `593f9d4d0598ea6056bca2247c99e899970ffcb1`, [SUCCESS publisher 40404587656](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40404587656). [Verified v120.64 receipt](docs/GRANADA_V12064_FINAL_RECEIPT_2026-10-26.md), including exact official SHA-256 asset digests. Avoid overwriting or republishing v120.64. The old administrative PR #248 is redundant once this candidate reconciles the published receipt, and must not overwrite this branch.
- Stage next **v120.65 candidate ONLY** in independent branch: Android public/Developer versionCode 12065 and versionName 120.65, Desktop/UI matching v120.65, Windows public+Developer and ZIP/HTML/Android artifacts specified in manifest; stable release shown in README remains v120.64 until the official publisher succeeds. One-time FINAL-only authorization uses standing GRANADA instruction, `previous_publication` v120.64 exact run/SHA/date. All exact-head installed/real browser/Android rendered/signing/checksum/updater gates are required before merge/publication; no RC/beta.
- Real Instagram accepted per-target Unfollow and Cancel Pending proof remains separate from source/emulator CI. Data, existing cohorts/protection and original click WAL must not be modified, and no automatic retry of uncertain clicks is ever allowed.

## 2026-10-26 — GRANADA: prevent already visited profiles in NEW action batches

- **Owner-observed:** Windows InstaCleaner v120.64 now performs actual Unfollow, but a fresh batch reopens profiles from earlier review. Confirmed source cause: `attempted_usernames` intentionally excludes safe no-click rows and the new-batch UI/worker reused those rows from stale imported Following/Pending lists.
- **Code:** new `visited_usernames` response = every owner/account/task journal entry plus write-ahead reserved target navigation. Record each target before opening Chrome URL, independently from any relationship-changing click. Fresh batches exclude ALL visited names and the backend refuses stale direct calls; exact saved cohort Continue and owner-requested read-only recheck remain separate. Invalid evidence blocks, never resets. Protect prior batches, journal, click WAL, account separation and owner data.
- **Regressions:** `tests/test_action_batch_history.py` and `tests/automations-next-batch.test.cjs`; full explanation [here](docs/GRANADA_NO_REPEAT_NEW_BATCH_2026-10-26.md).
- **Status:** isolated source branch; requires exact-head CI and new official FINAL stable installer before owner acceptance. Published v120.64 is unchanged. No real Instagram clicks were initiated from this development environment.

## 2026-10-26 — GRANADA v120.64 FINAL packaging: sequential Chrome target navigation

- **Published stable:** v120.63, exact tagged source `cb47df2eeda2f158df408e7a57dbda84600b622d`; successful publisher [40394937018](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40394937018) and 12 assets. Release receipt reconciled by [#246](https://github.com/michels-lab/IG-Cleaner-Pro/pull/246).
- **Functional code merged:** [#245](https://github.com/michels-lab/IG-Cleaner-Pro/pull/245) passed ten exact-head jobs. Sequential Chrome target navigation is the default instead of the observed A → B → ... → A foreground backtrack. Original ten-tab opt-in retained per selected account and task; no-click, account protection, WAL no-replay, identity proof and timing histories stay intact.
- **This pass:** candidate versions 120.64 for public/Developer Windows, signed Android, standalone Desktop and UI; create one-time guarded FINAL request. Manifest stable stays v120.63 and next reserved v120.64 until official release completes.
- **Publication remains gated:** exact-source installed Windows public/Developer, Android signed public/Developer co-install, native and rendered UI, SHA-256 and update-feed checks. No RC or beta. Owner's real Instagram Unfollow/Cancel Pending success remains **UNVERIFIED** (#164/#172), with no user data or live relationship mutation in CI.

## 2026-10-26 — GRANADA: Chrome returns to past target tabs after preparing ten

- **Owner's observed behavior:** robot visibly opens profile A, then B and other targets, then returns to an earlier profile, appearing to open it repeatedly. This is distinct from the already-fixed redundant **owner** `@realmichelduarte` verification and distinct from the necessary one-time **same-target** post-click read-only reload.
- **Confirmed cause in `tools/profile_actions.py::stage_next_wave`:** `ActionTabPool.open` allocated up to **10** Chrome target tabs and navigated to every target in the wave before any relationship action. Since Chromium foregrounds newly opened tabs, the robot displayed A → B → ... → J. The action loop then called `bring_to_front()` on the first prepared tab and processed A → B → ... → J again. This is real tab/focus backtracking, not automatic Unfollow replay. Previous regression only asserted exactly ten tabs and therefore *required* the behavior rather than preventing it. One independent read-only refresh per actually clicked Unfollow/Cancel remains safety-critical.
- **Correction:** new account/task-specific **Chrome tab flow** selector defaults to **One profile at a time (recommended)**: open A, process/verify A using its prepared page (no extra pre-click navigation), close only a verified/no-click result, then open B. No speculative visits to later targets and no A→B→A foreground bounce. Preserve **Prepare 10 tabs (legacy)** as an explicit opt-in for the owner's earlier ten-tab requirement. Both have the same 10-slot upper bound, per-visit spacing and batch rests, same session/challenge protections and durable no-replay click journal. Existing selected batch/history/owner-protected records are neither reset nor silently reapproved. Read-only recheck defaults to sequential regardless of previous job.
- **Negative regressions:** `tests/test_action_tab_flow.py` verifies default/legacy/rejected modes, chronological navigate-process order, single tab per completed target, unresolved tab blocks future staging, the real `stage_next_wave` using `action_tab_stage_limit`, and persisted UI selection. Both installed Windows preview and official FINAL workflow fail closed on regressions.
- **Evidence limits:** actual owner Chrome target navigation history was not accessible to the code audit. Offline test and source prove the algorithm and expected normal load/focus behavior; actual Instagram relationship changes remain independently unverified. Official currently published v120.63 is unaffected; this is an unreleased *next* fix until exact-source QA and governed FINAL release. Do not create beta/RC.

## 2026-10-26 — GRANADA FINAL v120.63 packaging candidate (not yet published)

- Earlier root causes and same-failure negative regression documented: owner self-profile repeated fallback ([#241](https://github.com/michels-lab/IG-Cleaner-Pro/pull/241)); invisible 20-visit/60m limiter creating 2670-second owner wait despite 1-minute batch rest ([#242](https://github.com/michels-lab/IG-Cleaner-Pro/pull/242)). Both merged into main, six exact-head workflows each passed.
- New gated FINAL release staging: versionCode `12063`, versionName `120.63`, Desktop/embedded Android UI `UI v120.63`, exact Windows/Android public and Developer distribution filenames; last published verified stable **v120.62**, next proposed `v120.63`. Original published provenance (run `40121318686`, tagged SHA `9ad3719aa49378ee38bfb035bc4587ec1af7e7d4`) reconciled and preserved as `previous_publication`.
- FINAL publisher now must run both `test_action_owner_proof_reuse.py` and `test_action_visit_pacing.py` as hard Windows Setup gates. Existing owner profile challenge, protected targets, WAL no-replay, recorded attempts, action cohorts, rest history, physical acceptance #172/#164 and cloud isolation remain unchanged. **No user-account Instagram mutation performed by these changes; no release claimed before exact-source full required publisher SUCCESS and all 12 assets.** No RC.

## 2026-10-26 — GRANADA: fix 2,670-second false action-batch wait

- **Owner screenshot:** Windows showed `Batch size 20`, `Rest between batches 1 min`, `Delay between profiles 8 sec` yet refused to open the next target tab for `2,670 s` (~44m30s). This is a misleading, implicit pacing coupling, not evidence of an Instagram rate-limit response.
- **Code root cause:** `tools/profile_actions.py` passed the selected batch size into `check_pacing(batch_size, 60, gap)`. `wait_required` then enforced a rolling **20 visits / 60 minutes**, even though owner only configured a **1 minute rest after 20**. Further, `finish_batch_visit` reused this rate count to determine which batch gets its minute break. All attempts, including read-only prefetched tabs, count in persisted visit history.
- **Fix candidate:** independent explicit hourly visit safety limit `120 visits/60min`; selected batch size now controls only the owner-visible batch rest. Existing `gap_seconds`, `rest_minutes`, cancel checks and the persistent timestamp ledgers remain intact. Both ten-tab prefetch and single-target fallback share `action_wait_detail`, which identifies the actual wait reason and duration. Snapshot separately exposes `batch_size`, `hourly_visit_limit` and window minutes. A 20-person job no longer inherits an undocumented 20/hour limiter. Existing wait/review history is NOT deleted and ambiguous relationship clicks are never retried.
- **Tests:** `tests/test_action_visit_pacing.py` covers the reported 2,670-second false rest, exact 60-second batch rest, 8-second spacing, independent hourly protection, zero ledger mutation, initialized configuration and both callsites; wired into installed Windows Setup CI. All checks must be green before merging.
- **Unrelated work preserved:** #241 own-profile repeated navigation correction already merged. The verified real-account Unfollow/Cancel status remains unknown (#172/#164); don't declare success from offline Chromium and don't ship any RC/pre-release.

## 2026-10-26 — GRANADA: repeated owner-profile navigation during Unfollow

- **Owner observation:** between intended target Unfollow visits the robot repeatedly opens the signed-in owner's own `/@owner/` page. Root cause in `tools/profile_actions.py::_verified_action_owner`: when Instagram hides its sidebar identity on targets, each independent preflight/GraphQL/final-state call created a fresh Chrome tab, loaded the owner's profile and closed it; a single target could trigger several navigations even though the same authenticated Chrome session remained active. Previous five-poll regression reduced checks inside a settling loop but not repeated checks across stages or targets.
- **Fix candidate:** retain a positive **rendered own-profile header + Edit profile** proof briefly within a single robot worker only, bound to the exact same Playwright browser context, expected handle and current authenticated numeric `ds_user_id` cookie. Every subsequent pre-click and final-state verification rereads the live cookie; no previously verified handle or own-profile URL alone can establish identity. A changed/absent/ambiguous cookie, expired 180-second proof, login/challenge, visible wrong owner, alternate context or changed session during proof invalidates reuse and forces new proof or blocks. The locally read cookie is never logged, uploaded, serialized, exposed in UI or written to the activity journal.
- **No relationship click policy changed:** same exact target URL+header guard, WAL before a single possible mutation, no replay after uncertainty, original protected lists/cohorts, ten-tab flows and pause/cancel preserved. The actual visible signed-in owner remains preferred evidence. Owner-navigation counter now records only actual fallback navigations, not every proof from an unchanged session.
- **Negative coverage:** new `test_action_owner_proof_reuse.py` checks multi-target reuse, pre/post-action proof, account switch, challenge, missing/ambiguous cookie, expiry, protocol/context mismatch and session switch DURING initial proof; old bound test retained and Windows installed CI explicitly runs both. Real Instagram signed-in account success remains **UNVERIFIED** and separate from local/CI evidence; no FINAL release until release gates, no beta/RC.

## 2026-10-24 — GRANADA: official FINAL stable v120.62 complete

- Merged [#239](https://github.com/michels-lab/IG-Cleaner-Pro/pull/239) (7/7 exact-head checks) with [#238](https://github.com/michels-lab/IG-Cleaner-Pro/pull/238)'s safe explicit saved-10 vs selected-40 batch decision, all old attempts/protections/WAL retained.
- Official stable [v120.62](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.62) published 2026-10-24T18:44:16Z, exact SHA `9ad3719aa49378ee38bfb035bc4587ec1af7e7d4`, [publisher 40121318686](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40121318686) **SUCCESS**, 12 SHA-256-verified assets and required installed Windows, signed Android co-install and screenshot-backed Desktop/Android QA.
- Pre-merge publication metadata bug fixed: manifest had v120.60 run/SHA/time despite advertising v120.61; new requested-release provenance negative regression in `tests/test_update_docs_contract.py` passed exact-head CI. See [release receipt](docs/GRANADA_V12062_FINAL_RECEIPT_2026-10-24.md).
- Postpublication governance sync consumes v120.62 request, advances current stable to v120.62 and reserves unauthorised v120.63; no second publication. Real owner-account Instagram Unfollow/Cancel success remains **UNVERIFIED** (#172/#164); do not infer from offline CI.

## 2026-10-24 — GRANADA: Saved cohort 10 vs selected 40 — safe explicit decision

- **Owner screenshot:** Windows Automation reports `ACTION BLOCKED · SAVED COHORT: 10 profiles; NEW SELECTED SIZE: 40`, 813 in queue, 5 previously attempted, current execution 0/0 and 4 historical read-only observations (not relationship changes). No Chrome action started. Old UI only said `Replan`; backend replan can choose at most existing ten, never create a forty-person fresh cohort. Suppressing the mismatch via `selected_batch_size=40` when active targets remain ten is misleading.
- **Fix in source candidate:** `Automation` displays an explicit, highlighted **saved vs selected** decision near batch controls. **Continue saved 10** changes selected size to exact ten, then separately asks normal Run approval; **Plan new 40** first validates exact account/task/saved batch, asks explicit consent, writes the original pending ten to archived history with `owner_new_batch_explicit` without marking Reviewed or touching the original WAL, then permits a new exact forty-person selection with fresh Run approval. No Chrome navigation/action occurs during planning. Old safe untouched users remain eligible in original order if in the imported source; uncertain, malformed, protected or previously changed users never auto-replay. Size mismatch cannot be bypassed by a previous `selected_batch_size` metadata field.
- **Backend:** `ActionRobot.set_aside_incomplete_batch`, owner-scoped `/api/actions/new-batch`, exact batch ID, desired size and confirmation token; worker lock/cross-account/drift checks, single atomic archive write, no journal writes. Old protected-batch deferral and shrink-only replan remain available; never silently delete stored profiles/attempts.
- **QA required:** Python crash/history/authorization (saved 10, five attempted, requested 40); JS no-implicit-click and fresh-40 verification; Windows installed build, Desktop rendered UI and existing policy suites. No real Instagram mutation verification claimed and no new stable release before official governed publisher.

## 2026-10-23 — GRANADA owner-profile fallback navigation P1 (source candidate)

- Owner observed read-only /realmichelduarte/ navigation repeatedly during unrelated target Unfollow/Cancel verification and 45-s login/navigation stalls. `/realmichelduarte/` is the verified session owner URL, NOT a hardcoded target profile; target handles remain scoped separately.
- **Code change:** `_verify_final_state` proves current Instagram owner once before waiting for hydration and requires an independent fresh owner proof immediately before any `ok` outcome; each intermediate read-only poll checks for login/CAPTCHA and newly visible wrong owner without navigating back to the owner's profile at every pass. A five-poll settling sequence now needs two successful owner probes rather than one per poll. Any failed final proof or switched account is **blocked**, never a confirmed mutation.
- **Diagnostics:** account-owner fallback navigations counted in `ActionRobot.snapshot().owner_profile_visits`, distinct from target visit count, no cookies/DOM/raw response. Counter resets for each new explicitly authorized action run. No count implies a real Unfollow or Cancel was performed.
- **Tests:** negative owner-switch, failed final proof, wrong owner, five-poll bound and redacted visit count in `test_action_owner_probe_bound.py`; required by Linux feature workflow, installed Windows preview and governed release publisher. Existing ten-tab staging, user reference action transport, saved original 40-profile cohort, WAL, protected lists, old journals and individual Profile Counts unchanged.
- **Acceptance limitation:** This reduces repeated *settling-loop* fallback visits, not all remaining pre-click/post-click owner proofs. A real installed Windows and signed-in Instagram session are still required for owner-probe count and physical action acceptance. Do not claim that real Unfollow/Cancel passed or publish automatically merely from offline CI.

## 2026-10-23 — GRANADA: Automation workspace UX, repeated owner navigation and optional live lists (v120.61 source)

- **Merged and CI-tested:** #232 (merge SHA `1d27548921f174a7f6e3d5f512af0de0f87b6d75`) consolidates the four task buttons with persistent selected highlight and a separate running Chrome badge, rearranges the existing batch timing, immediate Run/Pause/Cancel/Resume, advanced tools and profile search, and collapses redundant help/technical status. Single original controls and account scope retained. Exact-head six required checks green.
- **Merged and CI-tested:** #233 (merge SHA `b84c7904393ce3c4419adf003026d6f714bf1c97`) fixes repetitive `/owner/` navigation for each Followback Audit target. Consecutive targets reuse the same verified owner profile Followers search dialog. A failed initial owner page visit is bounded to 15 s and stops read-only batch without inventing negative results. Windows installed Setup QA and Chromium regression green.
- **Merged and CI-tested:** #234 (merge SHA `ecf460724d6f692b0b3f3de630f6e5dc8d6ae7e0`) adds an explicitly optional **live-list read-only** Followback Audit source based on the owner's supplied same-origin JS: reads full paginated owner Followers and Following in current verified Chrome, produces conclusions only when both lists complete, blocks on challenge, HTTP rate limiting, malformed/repeated cursors, missing account proof and cap/timeouts. 20-s per-page browser fetch bound. Mutating Unfollow/Cancel modes cannot select this mode. Standard DOM audit remains default. `tools/profile_counts_robot.py` and existing counts-of-each-profile workflow completely unchanged. Seven exact-head GitHub checks succeeded including Windows installed Setup/portable/Developer smoke, Android, Chrome fixture, Desktop UI and Linux tests.
- **Owner evidence:** screenshot of `@isaac_nahuat` audited while `/realmichelduarte/` (verified owner destination, NOT target) repeatedly timed out; two earlier users marked review for Followers link unavailable. The Audit worker never uses the action robots' ten-tab wave. User specifically requested clearer task selection, fewer duplicate panels, alternative real-time relationship lists and no edits to per-profile numerical counts.
- **Not published yet:** official end-user FINAL release remains v120.60; these changes are integrated in **v120.61 source**, not claimed installed on the owner's PC. No real Instagram credential, unfollow, pending-request cancellation or live friendship-list response was tested in the owner's signed-in account. #172/#164 owner acceptance stays open, and #230 still covers excessive owner-profile fallback checks in *mutating* action verification (distinct from fixed Audit loop). Do not infer real follows/unfollows, close security gates or ship v120.61 solely from mocks.
- **Follow-up:** real installed Windows session must verify once that Live Lists matches existing known Followback on chosen profiles, audit stops safely on challenges and all users remain individually identifiable, then test Unfollow and Cancel Pending with explicit owner consent and independent read-only persistence evidence. Preserve old saved 40-user cohort, WAL, protected list and history.

## 2026-10-23 — GRANADA #46: official FINAL stable v120.60 published, verified and request consumed

- **Published:** [v120.60](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.60) with 12 production assets; exact release source `457506c814c64f4ee31e5cbf0c7fbf6d472fa1f9`; official publisher [run #39983124380](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39983124380) **SUCCESS after one failed emulator system-image download on attempt 1**. Attempt 2 passed full unchanged signed Android + installed Windows + rendered UI + checksum/asset gates. No testing was bypassed.
- **User-facing shipped block:** PR #229 normal Windows true Cancel batch during wait/pause, release job after safe cleanup, clear active operation/countdown, exact saved action timestamps and owner post-batch popup with individual review links. Old 40-profile membership, unknown clicks, account scoping and protected history preserved.
- **Documentation/governance closeout:** consume the authorization, set stable v120.60, reserve next v120.61 (NOT published/authorized), align Desktop dev version, Android dev code/name, signed-artifact metadata and update docs. docs/GRANADA_46_V12060_STABLE_RECEIPT_2026-10-23.md.
- **Physical owner acceptance NOT verified:** actual Instagram relationship mutations remain open (#172/#164). Repeated own-profile read-only visits found in identity fallback; follow-up #230 must not weaken fail-closed guard. No user cookies, account data or journals handled in this closeout.

## 2026-10-23 — GRANADA P0 normal Windows robot cancellation, dates and batch-result review

- **Root cause:** normal Windows ActionRobot implemented Pause/Resume only. A pause restarts the saved cohort rather than releasing it, and switching Instagram identities is correctly blocked while the Chrome worker is active. Saved visit pacing (user-configured 5-minute rest and 2-second gap) may leave the user waiting without a separate Cancel control. Status mixed the actual active task with the selected queue tab.
- **Code fix (PR #229):** add authenticated exact owner/account/task/batch `cancel-batch` endpoint. Owner-approved cancellation sets the stop signal and forbids new write-ahead click intents. Chrome may finish the current in-flight operation before stopping; only AFTER worker cleanup is the unapproved selected cohort archived as `owner_cancelled`, NOT marked Reviewed. Action journal bytes, protected lists, old 40-profile history, uncertain clicks and untouched future eligibility remain intact. Read-only historical scans stop without archiving action cohorts.
- **UX:** add visible current robot state and wait, dedicated Cancel batch button with confirmation, timestamped full-scope Windows action-journal rows, distinguish verified outcome from generic 'Already attempted', and end-of-batch profile review dialog with owner approval, one-by-one open links and manual exception reopens (no relationship re-click).
- **Negative coverage:** paused cancellation, in-flight cooldown stop, exact-scope denial, original journal byte preservation, future different task start, desktop modal/browser compatibility, four-column queue, cross-task pause/cancel regression.
- **Scope & limitations:** all changes restricted to InstaCleaner; no real Instagram interaction, browser session, passwords, protected account data or other repos touched in CI. Do not call Unfollow successful on owner's account until v120.60 (or later official FINAL) is installed and checked with real Instagram. No beta/RC or release authorized merely by this PR.

## 2026-10-23 — GRANADA #45: official v120.59 release and no-overwrite publishing rule

- Independently verified GitHub FINAL v120.59 official 12 assets and governed publisher run #39955452062 SUCCESS at exact SHA `92d612377c2c8a6e56534465f86e3ddcfe86bc23`. Archived approval becomes `authorized=false,status=published`, with run, source SHA and release URL.
- Reconciled manifest/README/update/sync guidance; reserve v120.60 candidate metadata (not a published build). Added `docs/GRANADA_45_V12059_STABLE_RECEIPT_2026-10-23.md`.
- Prevent recurrence: former publisher used `gh release edit` + `gh release upload --clobber`, which could silently rewrite an already-published FINAL. Changed to create-only and reject existing tags, with deterministic negative regression in release contracts.
- All fixes scoped to InstaCleaner repository. No user Instagram actions, session, original saved 40-target cohort, Protected list, questionable-click WAL or account data changed. Real owner Unfollow/Cancel Pending remains OPEN (#172/#164); offline Chromium and installed Windows Setup alone cannot close it.

## 2026-10-23 — GRANADA P0 FINAL publisher gate for owner-supplied Unfollow

- Source-level release blocker found: the governed FINAL Windows release workflow ran the legacy DOM Chromium fixture but did **not** run the new owner-provided GraphQL Unfollow contract, real Chromium one-POST exact-ID/WAL fixture or supplied-JS verification. The preview CI exercised them, but an installed published EXE could have skipped the updated acceptance suite.
- Release workflow now runs all three owner-reference tests **before** PyInstaller/Setup, aborts on any failure, and preserves existing legacy action, Windows install, signed Android, visual and SHA-256 gates. Negative contract in tests/release-publisher-contract.py prevents silent removal.
- No user Instagram actions, original cohort/journal, credentials, protected accounts or other app repositories touched. Publication v120.59 only after exact-main and official full governed gates pass; real owner signed-in unfollow/cancel remains unconfirmed until user acceptance. No RC.

## 2026-10-23 — GRANADA user-supplied Unfollow transport candidate

- Follow owner-provided `Pasted text(3).txt` rather than treating Playwright Following selector clicks as success. New transport resolves exact target numeric ID via signed-in read-only following lookup, then makes at most one authenticated GraphQL `usePolarisUnfollowMutation` POST per owner-approved action after durable WAL. Fresh verified owner/target checks and independent read-only reload remain required to claim success.
- No network credentials, cookies, token values or POST bodies escape the Chrome process. Unverified target lookup/tokens/GraphQL response block or require review; unknown action results never automatically replay. Cancel Pending flow unchanged.
- Tests are offline fakes, **NOT actual Instagram success**. Preserve original 40-person batch, protected and uncertain histories; #172/#164 remain open. No new stable release until release gates and owner physical test.

## 2026-10-23 — GRANADA #41 P0 Windows saved action journal drift gate (source candidate)

- Independent P0 safety fix for normal Windows robots: refuse action-phase click WAL and final outcome overwrite when the actual account/task journal diverges from the last worker snapshot, or becomes corrupt. Preserve existing snapshots and exact original approved saved cohorts; never replay uncertain clicks.
- Added offline tests for external completed/uncertain target edits, unrelated modified entries, malformed JSON, second click phase, unchanged original bytes and final result guard. No owner's Instagram accessed; no real Unfollow/Cancel acceptance claimed.
- Candidate PR on `granada/p0-disk-journal-drift-gate-20261023` (see `docs/GRANADA_41_WINDOWS_JOURNAL_DRIFT_GATE_2026-10-23.md`). Await exact-head CI/merge; official v120.58 already published; live P0 #172/#164 remain OPEN.

## 2026-10-22 — GRANADA #33 normal robot: independent, durable action confirmation

- After #211 verified owner login across Chrome tabs, found a separate public action correctness bug: `perform_visible_action` allowed immediate Instagram SPA `Follow` to count as `ok` for Unfollow or Cancel Pending, **without checking persistence on a fresh page request**. This could misreport an optimistic UI transition as an accepted action.
- Fixed all real action-click success branches to use exactly one new read-only target profile navigation and independent signed-in owner/target `Follow` verification. A still-`Following`/`Requested`, login redirect or uncertain result is review/blocked and does not repeat clicks.
- Added offline real-Chromium fixtures for frontend optimism reversed on reload, proper server persistence, unchanged no-click guards, en/es, private and pending dialogs. Maintains unmodified write-ahead no-replay journal, saved target batches, protection and user approval.
- Detailed [GRANADA #33](docs/GRANADA_33_PUBLIC_PERSISTENT_RESULT_VERIFICATION_2026-10-22.md). Owner stopped Developer Edition work. No real Instagram mutation has been independently validated; #172/#164 remain P0. v120.55 stable remains published, no RC.

## 2026-10-22 — GRANADA #32 public action robot: verified login in second Chrome tab

- Root cause after merged #210: standard Windows `ActionRobot._run` polled `signed_in_handle` only on the original Login Page object. If Instagram authenticated in a second tab, the first stayed stale; the robot appeared inert and later timed out after 240 seconds without attempting an action.
- Added `_find_verified_owner_tab`: discover an independently proven exact owner inside the **same** persistent robot Chrome, HTTPS Instagram tabs only; reject conflicting account identities; never trust target/profile URLs alone. On matched owner, switch the worker reference to that tab. No cookies, credentials, automatic login, relationship changes or Developer-only flow involved.
- Added owner-tab/closed-tab/off-origin/HTTP/conflicting-identity mocked regressions and explicit Instagram HTTPS test URLs in the older public-login worker fixtures. Preserve saved action journals, original 40-target cohort, protected accounts, click intents and manual approvals.
- Evidence and limitations: [GRANADA #32](docs/GRANADA_32_PUBLIC_ROBOT_MULTITAB_LOGIN_2026-10-22.md); P0 #172/#164 remain open until real owner Unfollow and Cancel Pending are separately verified in the **normal** Windows application. Official stable remains v120.55 until governed FINAL publisher; no RC.

## 2026-10-22 — GRANADA #31 owner redirected all engineering to the public InstaCleaner robot

- Owner explicitly discontinued Developer Edition priority after unsuccessful real-account experience. No further Developer-only features, acceptance requests, tests or release justification are planned. Unmerged experimental Developer Chrome probe changes stay out of main; historic installations/data are untouched.
- Found regular `ActionRobot._run` waits indefinitely if Chrome never returns a signed-in Instagram handle; no click, but Run looks inert. Add a bounded 240-second sign-in phase with honest `blocked` status and preserved journals/saved batch; still never bypass challenges or blindly retry.
- Fix case-sensitive owner comparisons in the normal action worker/followback audit and one exact-HTTPS target URL check; protect against wrong-owner account mutation. Synthetic tests check zero action journal on timeout/owner mismatch; existing robot-Windows CI gates remain mandatory.
- Source and acceptance: [GRANADA #31](docs/GRANADA_31_PUBLIC_ROBOT_ONLY_2026-10-22.md), #172/#164. Stable v120.55 unchanged; future official FINAL v120.56 only through governed publisher, never an RC. Live Instagram Unfollow/Cancel is not yet verified.

## 2026-10-22 — GRANADA #30 robot P0: malformed journal must not re-enter smaller cohorts

- Found cross-workflow inconsistency after #208: `ActionRobot.replan_incomplete_batch` treated existing non-object, empty and statusless saved records as untouched/reusable, contrary to main action-start refusal. Fixed at source without touching owner journals, original 40-target cohort or protected entries; 40→10 uses only truly absent and proven pre-click eligible usernames.
- Fixed `batch_review` to render malformed records as uncertain instead of crashing; `approve_batch` refuses forged `ok` rows with malformed click intent. Synthetic owner/account scoped regression asserts correct carryover, no false Reviewed, and unchanged original journal bytes.
- Unfollow's missing-control path now re-verifies owner and performs at most one browser-local, exact-match **read-only** following lookup as a diagnostic. A positive following hit explains that the relationship still exists but the DOM action control is missing; 403/429 blocks, unknown never implies success. This is NOT a GraphQL Unfollow or real-account acceptance.
- Details and acceptance: [GRANADA #30](docs/GRANADA_30_REPLAN_JOURNAL_TRUST_2026-10-22.md), original unresolved live #172/#164. No release candidate, automatic uncertain-click replay or unrelated app changes.

## 2026-10-21 — GRANADA #28 Developer forensic audit: malformed saved record is never untouched

- Independent [root-cause and regression note](docs/GRANADA_28_DEVELOPER_AUDIT_RECORD_PRESENCE_2026-10-21.md): current source Developer read-only aggregate counters confused existing malformed/empty/statusless saved records with genuinely absent targets, and treated a present-null click intent like no intent, inconsistent with the main robot's already strict no-replay guard. The uploaded local Developer report cannot be tied to a precise installed source SHA (`unknown`).
- Corrected ONLY `tools/developer_audit.py` classification: saved malformed evidence remains **uncertain**, never untouched, safe pre-click, or falsely recorded terminal. Synthetic immutable-journal tests added to `tests/test_developer_audit.py`; no personal Instagram names/raw logs, sessions, relationship clicks, history migration or cloud writes. Keep uncertain-click WAL, original cohorts, protections, account scope, and real Instagram issue #172 unchanged.
- Merge only after exact-PR CI. The already-published official v120.55 FINAL release is unaffected and **no new release is being authorized** by this source-only work.

## 2026-10-21 — GRANADA #27 official v120.55 FINAL release published; canonical receipt reconciliation

- Official [v120.55 **stable**, not an RC or prerelease](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.55) independently verified on GitHub: 12 assets (public and Developer Windows/Android packages plus SHA256SUMS), `draft=false`, `prerelease=false`, published 2026-10-21 21:32:41 UTC; tag targets exact SHA `10f1e4cb9b3990ea47045ff37aa674ce27c2cebb`.
- Governed [publisher run #39678605509](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39678605509) **SUCCESS**: all five jobs green including release-request gate, installed Android Developer Account/notes/JSON, screenshot-backed Android and Desktop QA, installed Windows public+Developer Setup, real production-signed Android public+Developer co-install and foreground, official release verification. PR #204 signed-Android launch gate and KVM configuration merged and passed exact-source QA.
- Post-release receipt reconciled **without new release**: consume `.michelslab/release-request.json` authorization (`authorized:false,status:published` with run/SHA/date/URL); update `release/distribution-manifest.json` to `currentStableRelease=v120.55`, `nextRelease=v120.56` (reserved, NOT published), and match README/update docs/notes. Runtime Windows updater already reads GitHub `releases/latest`, so it independently sees the published stable; updating the manifest corrects repository governance, not the official release itself.
- Real owner signed-in Instagram Unfollow and Cancel Pending still **UNVERIFIED** (issues #172/#164): no live account interaction, original 40-profile cohort, protected entries, Chrome session, uncertain-click WAL, passwords, tokens or owner database state changed by these release-receipt documentation edits.
- Evidence: [CI/publisher](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39678605509) and public GitHub release tag. New receipt contract prevents an already-published stable from remaining authorized. Future reserved v120.56 source builds require separate explicit staging/signing and validation, with NO automatic release triggered by this reconciliation.

## 2026-10-21 — GRANADA README release claims and CI path enforcement (PR #202)

- Source-of-truth regression detected: README's top declared official v120.54, but a second Run/develop sentence still called v120.53 published and v120.54 reserved. Corrected that lower sentence to currentStableRelease v120.54 / nextRelease v120.55, preserving the separate product-specific plugin audit link merged in PR #201.
- Added manifest-backed `tests/test_update_docs_contract.py` coverage for BOTH actual owner-facing release claims, canonical stable URL, candidate-not-published language and honest real-owner Instagram acceptance limitation. Added lightweight `.github/workflows/release-docs-contract.yml` with README, guide, manifest and regression-test path triggers; future documentation-only changes run the five-minute-budget unittest without starting expensive app, Android or RLS CI. Generic `.github/workflows/ci.yml` remains unchanged at final branch state.
- Independent branch `granada/readme-release-source-of-truth-20261021`, [PR #202](https://github.com/michels-lab/IG-Cleaner-Pro/pull/202); exact-head CI pending at time of this log. No release/version signing change, Instagram account mutation, robot source change, data migration or alteration of the approved original 40-person cohort.
- Official v120.55 six-attempt release request committed separately at `de6343fecf6986f8f3287757e309f7d8f5c886f8`; do NOT infer publication from this branch or claim any GitHub release until independent final stable tag/assets/signatures/checksums verification. Issue #172 live Instagram acceptance remains open.
## 2026-10-21 — GRANADA #25 release-shell fix MERGED; governed v120.55 final publish reattempt 5

- [PR #198](https://github.com/michels-lab/IG-Cleaner-Pro/pull/198) merged at `49f418919df796f7fc0b5b7e09a922906c3682f8`. 4/4 relevant exact-PR CI SUCCESS: Android Developer installed Account/notes/JSON device test and disposable matching-key signature build, Android rendered screenshots, Desktop rendered Chromium, generic application/cloud checks. The real publisher's signed coexistence emulator now launches **Bash explicitly** to run strict real APK installation and both Android package-launch verification. Never skip signing/coexistence.
- Main also includes PR #197 Windows uncertain-click current-wave hard stop (5/5 relevant CI success), preserving original action WAL and no-action reuse logic.
- FINAL stable v120.55 publication **attempt 5** triggered by request commit `a30df2197c915ae914401b01a0b00e00ab8b3f3d`: [run #39659943579](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39659943579). **IN PROGRESS**, do not mark published or update currentStableRelease until exact-release SHA, asset set and SHA256 are independently validated. Last actual official GitHub stable is v120.54 at handoff. Previous attempt #4 failure was `/usr/bin/sh set: Illegal option -o pipefail` before any APK install, not Android signature mismatch.
- Physical owner account Instagram Unfollow, Cancel Pending and saved 40-to-10 progression remain unverified: issue #172 OPEN. No RC/pre-release, no real Instagram action or account secret accessed during GitHub CI.

## 2026-10-21 — GRANADA #24 Windows possible-click fail-closed MERGED; #25 release-shell defect isolated

**Product finding and delivered source:** [PR #197](https://github.com/michels-lab/IG-Cleaner-Pro/pull/197) merged at `12ea8a4815f8601f5b967e35b0506ceabb498282`. A familiar `missing_profile_info`, `profile_load_timeout`, `pending_not_requested`, etc. label could previously let the current ten-tab Windows ActionRobot continue to the next target even after it recorded a durable potential relationship click for the current target. New guard requires a well-formed no-intent journal to continue benign pre-click anomalies; possible-click stops the wave, retains original user/account journal for read-only review. A present null `click_intent` is malformed/uncertain, not safely untouched. Fake-Chromium *real worker* regression ensures no second user clicked. **All five exact-head PR CI SUCCESS**, including installed Windows/Developer Setup, action WAL/batch history, Profile Counts, Android About, Desktop screenshots, broad contracts. No live Instagram modification, no existing 40-cohort archive, no journal reset. User acceptance #172 still open.

**Official publisher result:** final-only v120.55 [attempt #4 / run 39655352708](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39655352708) FAILED CLOSED. Android Developer app's real Account/annotations/native export, Windows public/Developer integrated installation, rendered visual screenshot jobs and production Android key/package metadata all passed. Signed APK coexistence emulator booted but its inline YAML script used Bash `set -euo pipefail` under action's `/usr/bin/sh`, producing `set: Illegal option -o pipefail` **before any adb install**. v120.55 no assets/no tag; official v120.54 remains last stable.

**Isolated solution PENDING exact-PR QA:** [PR #198](https://github.com/michels-lab/IG-Cleaner-Pro/pull/198) invokes separate strict `bash tools/verify_production_android_coinstall.sh`, keeps real signed public+Developer install/launch/postlaunch coexistence and extends publisher static contracts. No RC, signer change, Chrome session, user data, or release request edit. Merge only when all exact-head CI gates pass, then re-request same FINAL stable v120.55 on new main SHA and fully verify published checksum assets before claim. See docs GRANADA_24 and GRANADA_25 and CURRENT_HANDOFF.

## 2026-10-21 — GRANADA #23: Android Developer real WebView bootstrap gate validated and merged; stable v120.55 attempt 4 initiated

**Verified failure:** governed v120.55 release attempt 3 [run 39651351295](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39651351295) passed rendered screenshots and Windows public/Developer Setup, but failed installed Android Developer `realDeveloperBuildSupportsAccountNotesAndRestart` due to `MISSING_BUTTON` for `igcDevAccount`. No tag/assets were published, so v120.54 remains last official stable.

**Root-cause candidate and remedy:** native `MainActivity.bootstrapWorkspace()` intentionally triggers an initial WebView reload after writing session state; test incorrectly accepted visible Developer panel on a transient first document. PR [#196](https://github.com/michels-lab/IG-Cleaner-Pro/pull/196) requires the actual completed post-reload native host, mounted button, sync page, Developer bridge and live click. It retains restart-persistent annotations/native JSON checks and fail-closed diagnostics; no product HTML, robots, owner data, WAL, signer or saved 40-profile batch changed. Squash merged `c446e32f3f55ab9e65c98c18633ba56308bda417`.

**Validation PASS:** exact PR source run [39654637579](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39654637579) Android Developer installed WebView and matching-key disposable CI signer; [39654637640](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39654637640) Android Home/About; [39654637560](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39654637560) generic app/Android/cloud contract CI. Physical owner live Instagram Unfollow/Cancel remains **unverified** (#172).

**Release action:** owner standing final-only authorization used to trigger exact-request-SHA governed v120.55 [attempt 4, run 39655352708](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39655352708), request commit `c9534b739aaac65cb9069daf07937088ddee0c4a`. At writing: **IN PROGRESS; do NOT claim published**. Mandatory independent production-signed Android public+Developer APK coexistence, Desktop/Android UI evidence, installed Windows installers, checksums/asset presence/feed, no-replay and Developer acceptance must all pass. Prior run 39629335827 had independent emulator-boot timeout, not an APK rejection. If blocked, log failure rather than bypassing gates. No RC/prerelease.

Detailed handoff: `docs/GRANADA_23_NATIVE_DEVELOPER_WEBVIEW_BOOTSTRAP_GATE_2026-10-21.md` and `docs/CURRENT_HANDOFF.md`.

## 2026-10-21 — GRANADA: v120.55 final stable authorized for gated publication (release still pending)

- Owner's standing 2026-10-21 GRANADA order permits the FINAL stable release for InstaCleaner once mandatory checks succeed, no RC/pre-release. The publication request remains distinct from the source integration and MUST be checked by GitHub Actions before any `published` claim.
- PR #186 merged `eef3f534402a8fb3666e55d7892407ef32941317`: the official publisher now requires an installed Android Developer APK emulator Account/notes/export suite; failing/skipped never publishes.
- PR #184 merged `75b8a137c3eb73a328ecb5e561b32bf521ed86a5` after 6/6 exact-head checks: Windows persistent Analysis/Action lanes, source-backed robot status, active 40-cohort vs next 10 preference, collapsible original Issues; no extra Chrome navigation concurrency.
- PR #189 merged `3423242b9b1d89ee373a45869f617a5fe6bce89c` after 6/6 exact-head checks: Desktop/Android `v120.55` version alignment, preserved production signing identity, truthful release notes. This was VERSION PREPARATION ONLY.
- PR #188 merged `bc6bd68b5823f1ffe5c6444f76c5ceadc0bc684c` after 5/5 exact-head CI: malformed persisted relationship-click intents now fail closed before a new action; snapshot reports uncertain evidence rather than false terminal success. Original journals, saved approval cohorts, protected history and account scope untouched. Checks include installed Windows public+Developer Setup and simulated Chromium, not real signed-in Instagram.
- Release policy: latest official **v120.54** until `v120.55` is verifiably published. A governed v120.55 authorization can now initiate exact-SHA stable publisher. Official release must pass rendered Desktop/Android QA, independent installed Windows + Android Developer tests, original production Android signer/cert, SHA256SUMS, all required assets and official feed verification. User tests real Instagram Unfollow/Cancel on final published version; issue #172/#164 remain OPEN and no uncertain click may be replayed.
- Next state: `source integrated/green`; `publication request pending`; `release not yet published`; `real owner Instagram acceptance not established`.

## 2026-10-21 — Owner correction: perspective roles are ChatGPT tools, not Copilot

- New Perspective Council/Contrarian/User Advocate/Intelligence Architect contracts are now provider-neutral `.michelslab/agents/*.md` readable by the ChatGPT assistant. The four perspective-specific GitHub Copilot profiles introduced in error were removed while preexisting GitHub workflows/agents were preserved.
- The master `tools/perspective_council.py` can prepare local prompts but does not execute models. No parallel AI execution, account mutation, robot operation, app build or release is claimed by this correction.

## 2026-10-21 — GRANADA #17 Windows two-lane Automation Center (isolated source candidate)

- Issue [#176](https://github.com/michels-lab/IG-Cleaner-Pro/issues/176), branch `granada/p0-windows-automation-center-lanes-20261021`: refactored the real Automations landing structure into **permanent Analysis / Action lanes** with explicit status mirroring from the current Profile Counts and action robot, scoped responsive card layout, saved-cohort versus preferred next batch information, visible browser-admission warning, and a keyboard-accessible collapsible **Issue Review** containing the ORIGINAL issue filters and results (not a new journal or second action runner).
- Eliminated former duplicate navigation-only Overview card. Existing action controller, owner guards, exact batch replan, saved histories, protection and Chrome session code are unchanged. Fallback UI accurately says browser robots cannot navigate in parallel without separate proven contexts; local saved results remain available.
- New **real Chromium 390/1280px rendered acceptance** `tests/automation-center-browser.test.cjs`, plus Desktop rendered workflow and packaged Windows Setup CI gates. Screenshots written during CI to `artifacts/automation-center/`.
- **Source not merged/published;** screenshots/tests added but exact-head conclusions must be inspected before declaring PASS. No actual owner's Instagram action, machine install or independent concurrent browser session established by source changes. v120.54 stays last official stable; v120.55 unauthorized. Detailed handoff: `docs/GRANADA_17_WINDOWS_AUTOMATION_CENTER_2026-10-21.md`. Separate Developer PR #183 and English PR #143 untouched.
- The complete issue #176 remains open for remaining information-architecture consolidation and proven safe analysis/action concurrency; issue #172 live action reliability remains open.

## 2026-10-21 — GRANADA P0 Developer read-only pending-cohort diagnostics (isolated source candidate)

- Branch `granada/p0-developer-cohort-forensics-20261021`, scoped to `tools/developer_audit.py`, `tests/test_developer_audit.py`, documentation. Original Windows Unfollow/Cancel executor, Chrome sessions, persisted account journals, private identifiers and releases were **not** modified.
- Fixed Developer audit false positives: a deferred cohort is no longer counted as pending approval; an error row with any saved click-intent cannot be labeled `RETRYABLE_ZERO_CLICK` even if its message resembles a pre-click failure. Malformed click-intent and unrelated/unreadable journals fail closed.
- Aggregate matching-scope saved batch diagnostics now distinguish untouched, proven pre-click, uncertain, recorded terminal, unreadable/missing journal, and read-only recheck evidence; all identifiers remain local and absent from AI exports. Cases with attempts but zero recorded terminals produce an explicit, non-actionable diagnostic warning rather than suggested repeated Run.
- Added regression tests for historical 40-like pending cohorts, deferred records, journal scoping/missing journal, malformed or duplicated targets, click-intent masking and redaction; see `docs/GRANADA_16_DEVELOPER_COHORT_FORENSICS_2026-10-21.md`.
- **Validation:** tests committed but same-SHA CI still to be checked; no claim of local Python/Windows execution, live Instagram action, merge, stable binary, or v120.55 release. P0 issue #172 owner live actions and #176 dual-lane UI stay open; v120.54 is latest authorized stable.

## 2026-10-21 — GRANADA P0 durable pre-click no-replay WAL MERGED; v120.54 still stable

- [PR #182](https://github.com/michels-lab/IG-Cleaner-Pro/pull/182) **MERGED into main** at `1a7a9301c5fefaa630c48205c70fdb620d621f90` (tested source SHA `6f32854881fb5b1b21857fe2d1bf2177e94d6d26`).
- First target relationship-control click, Unfollow menu, optional private confirmation, and Cancel Request confirmation now each require `_persist_action_click_intent` to atomically fsync and replace a canonical journal entry **before** Playwright sends the click. This preserves owner/account/task/batch, exact phase history and uncertain interruption state. On failed write, do not click. On crash after write, startup excludes that target from automatic replay; do not count it as success. After a saved final result the intent is marked `outcome_recorded=true`.
- The desktop Issue Review has an **Interrupted / possible click** filter, fixed last armed phase and read-only recovery instructions. Developer local-only aggregate audit reports outstanding click intents by bounded phase code to ChatGPT, excluding account names, usernames, batch IDs and secrets.
- Added **8 process-interruption/write-denial/duplicate-phase/worker integration tests**, Developer aggregate privacy test and Issue Review regression test. All relevant **five exact-head PR CI workflows passed**: Profile Counts on Linux, Desktop rendered UI, Android About, Android Developer runtime+CI disposable-key APK signing and **Windows integrated installed public/Developer setups with Chromium flows**. Generic broad CI skipped (not failed).
- This is **not** a real Instagram action acceptance test and simulated crashes do not establish real hardware power-loss durability. No production Instagram relationships were modified by this work; source merged, **v120.55 not authorized/not published**; official latest remains **v120.54**. Existing real-owner Unfollow/Cancel acceptance issues #172 and #173 stay open, old protected 40-target journal preserved.

## 2026-10-21 — GRANADA P0 source: interrupted-click write-ahead safety (PR #182, release NOT authorized)

- [PR #182](https://github.com/michels-lab/IG-Cleaner-Pro/pull/182) implements a **fsynced, atomic write-ahead record BEFORE any Instagram relationship-control click**: first Following/Requested control, Unfollow menu, private confirmation and Cancel Request confirmation. Each stage is bound to owner/account/task, exact approved batch ID and target, with explicit phase history; failures to save the barrier prevent the action click.
- An unexpected exit after preparing/sending a click but before the verified result leaves `status=review`, `issue=interrupted_action_uncertain`, `click_intent.phase` in the canonical journal. On startup, this target is **not** a proven no-click, is excluded from auto-replay and instead available for manual/read-only inspection; no automatic success is counted.
- Final confirmed result retains the intent/phase trail and sets `outcome_recorded=true`. Owner's Issue Review gains a dedicated "Interrupted / possible click" filter, last armed click phase and recovery explanation. Developer's original shared canonical journal and cross-process lock remain authoritative.
- New offline regression suite `tests/test_action_click_wal.py` covers process loss before first click and after Unfollow menu click, actual ActionRobot worker wiring, both task stages, duplicate phase, disk write denial, true no-click and prior-history retention. Linux Profile Counts, installed Windows preview and official manual publisher all require this suite; separate JS Issue Review filtering assertion added.
- **Validation status:** PR checks requested/running; this note records source candidate rather than falsely asserting green before finished. Latest official download is **v120.54**; no v120.55 authorization, asset upload or live Instagram owner action. Power-failure/hardware-storage behavior cannot be proven by simulated CI: claims limited to write ordering and crash restart semantics.

## 2026-10-20 — GRANADA P0: public/Developer cross-process Instagram action interlock MERGED (no release)

- [PR #181](https://github.com/michels-lab/IG-Cleaner-Pro/pull/181) **MERGED main** at `4f8b4b9f17e26c71b32203c301ae404ec655a071`, source head `ec00a2cc302d83ebf8992ade741ac9730a86033b`.
- Public and Developer Windows actions share the **canonical** journal root, so they now acquire the same crash-recoverable operating-system file lock BEFORE creating/reusing a batch and hold the lock until the full action worker and manual uncertain-tab review finish. Windows `msvcrt.locking` and Linux `flock` fail closed on contention and release on actual process termination; a second edition receives HTTP 409 `cross_process_action_busy`, `safe_no_click=true`, and never binds a new owner/batch or changes the relationship. An interrupted batch's journal, protections and old 40-profile evidence remain preserved.
- Closing the native Developer app also requests stop and joins the **Developer real action worker** and **read-only Chrome probe** before bridge shutdown. Prior cleanup only awaited public actions + Profile Counts.
- Added `tests/test_robot_interlock.py`: real second-process lock denial, crashed-process recovery, worker-held admission and rejected-task cleanup. Added Developer authenticated HTTP 409 and Developer app safe-shutdown tests. Protected exact-head checks: **5/5 relevant workflows PASS** (Linux Profile Counts, installed Windows main+Developer installers and offline Chromium, Android Developer emulator after rerun, Android About, Desktop rendering). Android Developer first emulator attempt failed intermittently at Account navigation; targeted retry PASS on same SHA. Generic CI skipped. No owner Instagram was accessed in automated tests.
- Official last-published remains **v120.54**. No v120.55 authorization/publication was made. Still open: owner-installed real Unfollow/Cancel verification; developer action diagnoses based on user's live Chrome state; true two-lane automations UX (#176) and crash-window action-write-ahead protection should be assessed independently before promising no-replay across sudden shutdowns.


## 2026-10-20 — GRANADA Developer distribution ready in main (NOT A RELEASE)

- [PR #180](https://github.com/michels-lab/IG-Cleaner-Pro/pull/180) **MERGED**, main merge `73e91a1d917a70b578d9d2ade4ed39c78627bbd1`. Android Developer signed APK and separate Windows Developer Setup are now **mandatory artifacts in the governed release workflow**, including manifest/checksum/published-assets gates. Official Android publisher verifies the same persistent production signer + distinct `.developer` package and installs/launches both production APKs together before publication. Windows Setup tests independent AppId, data-safe install/startup/uninstall.
- Source-head `2eedad32546f6fa9f8b8127cedc90c7349cfda15` passed five relevant PR workflows (Windows integrated setup, Developer signing-path with disposable CI key, Android Developer emulator, Android About, Desktop UI); generic broad CI skipped. Disposable CI key is not the real prod cert; official approved release must verify production certificate again.
- Official v120.55 **NOT authorized, NOT published**. Latest GitHub release still v120.54; `.michelslab/release-request.json` remains authorized=false. A future authorized v120.55 build needs Gradle/signing/UI versions synchronized, exact-commit release hard gates and real-owner testing. Owner's live Unfollow/Cancel remains unverified. Keep issue #173 and #172 open until actual official installed/live acceptance.


## 2026-10-20 — Additional GRANADA official APK device gate

- Authorized publisher now installs BOTH production-signed Android APKs on the SAME API-35 emulator, launches stable and Developer entry points and verifies both package paths still exist. This is a release hard gate after production certificate/package checks, before publishing. The PR's normal emulator test remains a separate debug/debug Developer coexistence check, not equivalent to production signing.
- Release request remains unauthorized and unchanged; source publication PR #180 is separate from the eventual v120.55 release operation. The owner's real Chrome/Instagram Unfollow and Cancel Pending acceptance remains outstanding.

## 2026-10-20 — GRANADA: governed Developer twins in official release (source, not published)

- Added `androidDeveloper` and `windowsDeveloper` assets to `release/distribution-manifest.json`. Official publisher must build **both** independent Developer outputs, inspect them, include them in SHA256SUMS, upload them and confirm them after publication. Stable original outputs remain mandatory.
- Android `:app:assembleDeveloper`: local emulator checks may continue with debug key. Official release requires `IGC_ANDROID_SIGNED_DEVELOPER_REQUIRED=true` and the same persistent production signing configuration/certificate as the normal `:app:assembleRelease`; signed Developer becomes nondebuggable. Package `com.michelslab.igcleaner.developer`, separate app storage and display identity. Fail if unsigned, wrong package, wrong version or certificate mismatch.
- Windows source builds and smoke-tests its independent Developer Setup in the **official publisher job** (not only its development PR): separate Inno AppId, installation path and forced `--developer` entry point; installed healthcheck/launch/uninstall and production-data sentinel. Official publish job checks both Windows installers' .sha256 hashes and sizes.
- Android Developer emulator also installs public **debug** (.beta) and Developer side by side and checks both package IDs after installation. Signed production APKs are validated separately in guarded publication; emulator debug tests alone are *not* signing proof.
- Added `tests/developer-release-contract.py` and Android Developer CI trigger for manifest, release policy and these gates. Release remains **manual authorization only**. No publication command or release request update made. Original `v120.54` remains last stable and owner real Instagram Unfollow/Cancel verification stays unperformed.
- On authorized v120.55 release only, normal version/build metadata will need synchronized bump and exact-commit visual+Windows+Android gates; no user's real account is used during CI and no future approval is presumed.

## 2026-10-20 — GRANADA P0 Developer mainline MERGED, exact-head CI green (no v120.55 release)

- PR [#179](https://github.com/michels-lab/IG-Cleaner-Pro/pull/179) **MERGED**, merge commit `614071e11c66e6258c88b790ab63bcf186056578`; preserves merged ten-tab-wave PR #177 and batch 40→10 / Cancel Pending source fixes #174/#175. Conflicting older Developer draft #178 CLOSED as superseded.
- Exact source head `526a0481b8606cdfea03216cb4aec8f10e0f34fe` had **5/5 relevant CI SUCCESS** (integrated Windows Setup + independent Developer Windows installer install/smoke/uninstall, Profile Counts, Desktop rendered, Android Developer runtime, Android About). Generic CI SKIPPED. Developer CI initially failed two brittle test assumptions (fixed in final exact-head run).
- Developer has a scoped local diagnostic chat with owner annotations and a manual Copy for ChatGPT handoff. Separate Windows-only opt-in 1–10 exact-target real Unfollow/Cancel Pending test uses explicit consent, existing action robot, canonical journal and isolated Developer Chrome. **No actual owner Instagram relationship was changed/tested by us.** Free-text chat alone cannot execute mutation.
- **Still OPEN:** signed independently downloadable Android `.developer` APK in governed release; official publisher and checksum manifest inclusion of both Developer assets; owner live Instagram installed acceptance of actions; explicit owner v120.55 publication authorization. Windows Developer Setup exists as green CI-built preview but **not** an officially published release asset. Official latest stable remains **v120.54**.

## 2026-10-20 — GRANADA merged ten-tab robot waves + candidate Developer real-action QA

- Source verified merged PR #177 as `0de1ac78d9d09bff3a7c79136ccc498d3ad2ac43`: full 10-tab waves (open all targets, focus first, execute + verify, close confirmed, then next full wave), including 40-profile/four-wave fake-Chrome regression, protected/uncertain/no-replay rules and Windows installed CI. This is **source merged**, NOT officially published v120.55 or live owner Instagram tested.
- Developer mainline candidate PR #179 adds a **simple local diagnostic chat** and manual Copy for ChatGPT privacy-reviewed handoff; separately owner-authorized Windows Developer LIVE ACTION TEST can really Unfollow/Cancel Pending 1–10 exact profiles using mainline action robot and canonical scoped journal. Free-text chat cannot mutate an account. Independent Developer Windows Setup candidate/CI remains subject to exact-head tests and owner installed real account acceptance.
- Official stable v120.54 unchanged. v120.55 reserved and release still requires explicit owner command. Production/live actions cannot be claimed repaired without owner testing. See docs/GRANADA_DEVELOPER_CHAT_REAL_ACTION_TEST_2026-10-20.md and docs/GRANADA_P0_TEN_TAB_WAVES_2026-10-20.md.

## 2026-10-20 — GRANADA ten-tab sequential action waves (CANDIDATE, no release)

- Owner's exact behavior implemented in `tools/profile_actions.py`: stage ten visible target profiles **before clicking any**, sequentially activate/focus and verify each, close confirmed outcomes, then open the *next group of ten* (not rolling next-user prefetch). Saved pacing/rest, protected exclusions and uncertainty no-replay remain mandatory. Tested contract added in `tests/test_action_tab_waves.py` and installed Windows/Profile Counts pipelines; details: `docs/GRANADA_P0_TEN_TAB_WAVES_2026-10-20.md`.
- Scope is source development for Windows production action robot. Developer Edition real-action test is implemented on isolated candidate PR #179 with explicit approval, but is not integrated/released and remains unverified on an owner's installed real Instagram session. No actual Instagram account actions were performed by the developer/CI; v120.54 remains official stable; v120.55 reserved, **no permission to publish**.
- Do not equate offline Chromium proof with the owner's live Unfollow/Cancel results. Keep issue #172 open until official-installed real-account acceptance.

## 2026-10-20 — GRANADA P0 Windows robots: PR #174 and #175 MERGED; exact-head CI validated, live Instagram QA OPEN

- **Integrated source:** PR [#174](https://github.com/michels-lab/IG-Cleaner-Pro/pull/174) merge `3bbb4e22de29dbd5e632b96a4b58429eb813d3a1` and PR [#175](https://github.com/michels-lab/IG-Cleaner-Pro/pull/175) merge `a0518a9af4129dffe2f204f820ef73f888fa73f4` on `main`.
- **Safe cohort replan (#174):** owner-explicit 40→10 in-place preservation of original list/batch ID/uncertain click journal; unacted users reusable later without archive, fake Reviewed or repeated uncertain clicks; read-only live robot status cannot be swallowed silently by queue render.
- **Positive Cancel no-request evidence (#175):** target-specific stable Follow/Follow Back, verified actual Instagram owner, positive delay and additional control rechecks before returning durable terminal `already_not_requested`; no Cancel click or success falsely claimed, excluded on restart/reimports, preserved account/task boundary. Requested and Following, suggestion-only Follow, wrong owner and challenges retain fail-closed behavior. Controller distinguishes actual clicked cancellations vs verified absence of request, presents authoritative state and disables Run during active/challenged jobs; read-only recheck observations separate.
- **Exact PR #175 head QA:** `9ccbe1a5f7a050221cb1336e4cfc51eeebfe1112`: five workflows marked **SUCCESS**: Profile Counts feature tests #39405976882, Desktop rendered #39405976828, installed Windows/real offline Chromium action fixtures #39405976915, Android Developer Edition runtime #39405976981, Android About #39405976748. Generic IG Cleaner Pro CI #39405976683 **SKIPPED**, not passed. PR #174 exact head `54f45ead44157cc9579bc0395f35bff56b9be667` likewise had 5 successful relevant checks.
- **Open limitations:** source + offline Chromium do NOT prove owner's signed-in actual Instagram Unfollow click (official v120.54 owner reports zero confirmations), actual Cancel UI or Chrome session on his Windows machine. Keep [live regression #172](https://github.com/michels-lab/IG-Cleaner-Pro/issues/172) and [robots epic #164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164) OPEN. Developer independent packaged twin [#173](https://github.com/michels-lab/IG-Cleaner-Pro/issues/173) remains separate. New [Automation Center architecture #176](https://github.com/michels-lab/IG-Cleaner-Pro/issues/176) specifies nonduplicated Analysis/Action lanes and safe concurrency but is NOT implemented.
- **Distribution:** official published stable remains **v120.54**, next **v120.55 reserved**, **no new release authorization** from this turn. No public Instagram account, cookies or cloud data modified by these CI tests.

## 2026-10-20 — GRANADA P0 Cancel Pending positive evidence (source candidate)

- **Issue:** #172 and #164. Isolated branch `granada/p0-cancel-positive-evidence-20261020`, based on post-#174 main merge `3bbb4e22`.
- **Root issue:** Cancel Pending treated a positively verified exact-target Follow/Follow Back (no Requested) as `review / pending_not_requested`. The profile could be reopened after reimport or restart despite no relationship click.
- **Behavior:** visible Chrome requires the signed-in owner, exact target username, three positive non-requested observations and at least five seconds of hydration delay; an additional three checks exclude delayed Requested before returning terminal `already_not_requested`. No Cancel was clicked or claimed. If Requested appears, only the normal validated cancellation path may run. Owner mismatch, sidebar suggestion, Following, missing controls or challenge never count as positive no-request evidence.
- **Persistence:** owner+Instagram workspace+task-scoped journal/replay and per-cohort approval now recognize the terminal non-click state. Existing historic `ok`, uncertain click, protect/favorites and original saved batches are unchanged. No automatic Reviewed promotion.
- **Controller:** Windows metrics distinguish actual `Cancellations confirmed` from `Already no pending request`; read-only old failures have separate `observed_not_requested` count.
- **Offline tests:** FakePage unit tests and real Chromium DOM fixtures cover English/Spanish, public/private, delayed Requested, sidebar-only Follow, owner mismatch and restart/scope/counter integrity. URL interception prevents real Instagram use.
- **Status:** candidate only; GitHub exact-HEAD CI and installed physical Windows / user Instagram acceptance are separate gates. No version bump or v120.55 release authorized; stable remains v120.54.

## 2026-10-20 — OWNER-AUTHORIZED GRANADA RELEASE v120.54 — officially PUBLISHED and verified

- **Permission:** explicit owner command “OPERACION GRANADA Y DALE RELEASE” (2026-10-20) covers the official stable publication. [Release PR #171](https://github.com/michels-lab/IG-Cleaner-Pro/pull/171) merged after **five active PR-head success** checks (Profile Counts, integrated Windows Setup/Chromium, Desktop rendered, Android About, Android Developer). The Android Developer emulator had one intermittent Account-navigation failure and passed the subsequent same-HEAD rerun; no test was disabled.
- **Published facts:** [v120.54 official stable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.54), **2026-10-20 08:40:59 UTC**, latest, not draft/prerelease; target release source merge `4d8962743b83bcad178c3e8cde9c057483361300`. [Governed release workflow run #39394417960](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39394417960) completed **SUCCESS** for authorization gate, same-SHA Desktop+Android visual evidence, Windows Setup install/startup/uninstall, stable production-keystore Android signing+certificate check, release-bundle checksums and final published asset existence.
- **9 uploaded release assets verified:** `IG-Cleaner-Pro-Windows-Setup-v120.54.exe` (50,726,622 bytes; SHA256 `fc416f4afad53deef42b128b86810452943d63dd1979e9082836189f3767aba9`), signed `IG-Cleaner-Pro-Android-v120.54.apk` (7,924,315 bytes), integrated Windows robot ZIP, self-contained Desktop HTML, Desktop ZIP, Windows Setup SHA256 sidecar, image, privacy document, and `SHA256SUMS.txt`. Installer and Android/HTML are user-downloadable official stable artifacts, not CI previews.
- **Functional Granada content:** shipped post-v120.53 owner/account durable Protect/Unprotect, preflight stale protected batch rejection without silently changing authorized targets, safe explicit archive of older blocked review cohorts without Reviewed, original action journal + uncertain-click preservation, cold-start history and owner-scoped on-screen archived summary (PRs #166/#168/#170). Includes other previously merged windows/Developer/read-only diagnostics since v120.53.
- **Governance closed:** `.michelslab/release-request.json` marked `authorized:false, status:published` with run/SHA/url to prevent re-publishing on later changes; `release/distribution-manifest.json` records current stable **v120.54**, next candidate **v120.55 reserved only**, not authorized. No production user data, saved import, robot Chrome cookies or previously viewed relationship actions were modified by ChatGPT.
- **CRITICAL OPEN owner acceptance:** [Windows robots epic #164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164) and #83/#114/#107/#110 remain open for *real owner's installed official Windows Setup* with signed-in Instagram: actual Following→Unfollow, Requested→Cancel, 3+ cohorts after overlapping reimport, correct 10-tab/pause/cold-start, protected exclusions and no ambiguous click replay. CI validates offline and cannot prove live Instagram relationship success; stop on CAPTCHA/security challenge and use manual fallback. Lower-priority English PR #143 remains separate.
- **Next Granada:** prioritize the first reproducible owner v120.54 real-world blockers in P0 Windows robots, or the next large independent non-conflicting code/QA block; continue ambition standard 3–6 substantial workstreams when safe and meaningful. Do not publish v120.55 without fresh owner approval.

## 2026-10-20 — GRANADA #17 P0 ambitious five-deliverable protected-cohort recovery: merged and CI verified

- **Integrated:** [PR #170](https://github.com/michels-lab/IG-Cleaner-Pro/pull/170), merge `7a2fba8d8b483553bbf0920d8c7d9845cc993a8c`, issue [#169](https://github.com/michels-lab/IG-Cleaner-Pro/issues/169). Exact PR-head commit `ecfdf89ff2618da1df943128b3ce3c867f826e0d`; **5/5 active checks SUCCESS**: integrated Windows installer build/install/launch/uninstall + offline Chromium fake Instagram, Python action/Profile Counts tests, Desktop rendered UI, Android About emulator, Android Developer runtime. Generic IG Cleaner Pro CI was **SKIPPED**, not counted as passed.
- **Root cause fixed:** when a currently saved unapproved Unfollow/Cancel cohort acquires a protected profile AFTER batch creation, the #16 preflight refuses starting it (correct), while its untouched targets prevent approval (correct); without recovery the pending cohort permanently blocks newer eligible batches.
- **End-to-end changes:** exact ID and explicit owner confirmation to **defer a protected cohort** only for a real disk-saved protected-target collision, while robots idle and task/account match; `_pending_review` ignores deferred entries but saves original targets, date, reason, original observed/untouched counts and preserved uncertain action journal. No Reviewed promotions, no automatic replay, no Chrome opening, no favorite unprotection. The local loopback adds defer and owner-account-task scoped read-only archived history endpoints. Automations displays a warning, a guarded archive button, fresh server check before consent, and a persistent archived-history status; a subsequent **new Run** still requires new exact-owner approval.
- **Regression coverage:** 30/40 cohorts, successful/uncertain old action history, fake worker and active Profile Counts guard, wrong task/owner/account/batch ID, duplicate approval/defer rejection, no collision rejection, persisted journal/guard byte preservation, correct next cohort, cold process restart and scoped read-only archive summaries. No live Instagram account was accessed or modified during CI.
- **Acceptance and release explicitly OPEN:** [#164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), #83, #114, #107 and #110 still require owner **real installed official stable** test, complete Chrome identity, 3+ batches/reimport and true relationship action verification. Official GitHub stable **v120.53** remains published; **v120.54 is reserved, not authorized/published**. No source CI = owner real Chrome acceptance, no manual Actions artifact acceptance, no release publication.
- **New cross-app owner directive 2026-10-20:** Granada now targets 3–6 ambitious, meaningful linked deliverables/packages where safely independent. Source of truth [master standard](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/OPERACION_GRANADA_STANDARD.md); local `.michelslab/GRANADA.md` and product log updated. Continue next unrelated P0 Windows robot backlog block, excluding active English PR #143 and protected cohort now merged.

## 2026-10-20 — GRANADA ambiciosa: macro-bloques multi-entregable (regla adoptada)

**Orden del propietario:** evitar correcciones mínimas encadenadas; elegir campañas de desarrollo con aproximadamente **3–6 paquetes sustanciales relacionados y no interferentes**, cuando el backlog lo permita. Cada paquete debe entregar código/experiencia tangible, recuperar estados y bordes, añadir pruebas de regresión y documentar las verificaciones reales. El tamaño no justifica pisar ramas/claims, mezclar cuentas, omitir QA ni dar por concluida una aceptación física pendiente. Si algún paquete está bloqueado por login, hardware, CI o release, aparcarlo con issue/PR/SHA y continuar con otro trabajo seguro. El objetivo es hacer más, **no aparentarlo**. [Estándar maestro](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/OPERACION_GRANADA_STANDARD.md).

**Objetivo de producto para próximas Granadas:** Priority P0 Windows robots: Unfollow, Cancel Pending, Chrome identity/session, batch persistence/deferred histories, protected/uncertain profiles, Developer Twin diagnostics and exact-head installed Windows QA.

**Estado de esta entrada:** adopción del protocolo únicamente; no afirma nueva funcionalidad, tests completados, integración de código ni publicación. Todo release/producción exige autorización expresa. Conservar los PRs y pendientes previamente registrados.

## 2026-10-20 — GRANADA #16 P0 Windows action batch protection collision: merged and exact-head CI green

- **Integrated source:** [PR #168](https://github.com/michels-lab/IG-Cleaner-Pro/pull/168), merge commit `c9edb195562b1a98a6f4a865635b548a0f08b940`; [issue #167](https://github.com/michels-lab/IG-Cleaner-Pro/issues/167) closed. Source commit `893a27ce648ec60d57dd66651e51012e97fcb578` achieved **five SUCCESS** PR workflow checks: Windows integrated Setup installer and installed-app smoke; real Chromium offline action fixture; Desktop rendered UI; Profile Counts features; Android About rendered; Android Developer runtime. The generic `IG Cleaner Pro CI` run was **SKIPPED**, not counted as a pass. No live Instagram owner acceptance or physical Windows/Android device test occurred.
- **Behavior now in `main`:** Owner/account-scoped `ActionRobot.start` rejects the exact candidate cohort before persisting any new review batch or opening Chrome whenever its members intersect durable Windows favorites OR UI-staged favorites. A structured local HTTP 409 conflict reports canonical usernames/count. Automations updates positive local protection for both action modes, shows the conflicting profiles, and requires a new owner-approved batch. On collision: no relationship click, new worker, changed owner identity, changed journal/cohort or automatic reapproval. Prior unapproved cohorts and multi-account boundaries retained.
- **Still blocked by real owner validation:** [P0 roadmap #164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), [live actions #83](https://github.com/michels-lab/IG-Cleaner-Pro/issues/83), [multi-batch/reimport #114](https://github.com/michels-lab/IG-Cleaner-Pro/issues/114), [Chrome/Developer acceptance #133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133). Prove genuine Following → Unfollow, Requested → Cancel Request, 3+ advancing batches, correct persistent Chrome session and never retry uncertain clicks on the owner's officially published Windows version. The backend cannot safely simulate live Instagram or CAPTCHA. Lower priority English PR #143 and Android full parity remain separate, not automatically merged.
- **Publication unchanged:** official stable **v120.53**; v120.54 reserved only. No version bump, GitHub Release, installer publication or owner request to test a CI artifact. Next Granada prioritizes independent P0 Windows robot work and owner-accepted public-release path; do not close #164 on offline success alone.

## 2026-10-20 — GRANADA #16 P0: reject stale protected Windows action batches (PR #168, draft)

- **Scope:** Canonical P0 [#164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), concrete [#167](https://github.com/michels-lab/IG-Cleaner-Pro/issues/167); branch `granada/windows-robots-reject-stale-protected-20261020`, [draft PR #168](https://github.com/michels-lab/IG-Cleaner-Pro/pull/168). No stable release/version bump.
- **Reproduced source risk:** Desktop could approve 30/40 usernames including two favorites saved **only** in the Windows account-scoped guard. An unapproved review batch was written first, while `_run` skipped those protected users. The owner could then be left with permanently untouched review targets. Scope is Unfollow / Cancel Pending Windows robots, not Android or Instagram scraping.
- **Source fix:** With both browser admission and owner/action lock held, `ActionRobot.start` now compares the original exact approved target list to the union of disk-persisted owner/account protections and UI-staged protections **before** assigning worker identity, writing a review cohort, touching an action journal or launching Chrome. Any collision fails atomically with `ProtectedBatchCollision`, normalized usernames and count; never removes a protected profile or silently trims/reapproves the list. Existing unapproved cohorts survive rejection without replacement, and resume semantics remain unchanged.
- **Desktop behavior:** Loopback replies HTTP 409 with an explicit safe `stale_protected_batch` code and collision list; Automations mirrors **positive** persisted protection into both local Unfollow/Cancel views for the still-selected Instagram workspace, displays exactly which profiles made the selection stale, and requires the owner to choose **Run** and approve a newly proposed batch. Wrong-workspace responses cannot mutate the visible account. No automatic retry or Instagram click.
- **Regression coverage added:** 30- and 40-person cohorts with 2 disk-only protected profiles, correction advancing into untouched queue, UI-only stale protection, account isolation, an existing pending cohort remaining unchanged, no worker/Chrome/session/journal/cohort write on rejection, HTTP and Desktop source contract. Offline simulated worker; no user Instagram or physical installed Windows validation.
- **Validation status at creation:** GitHub PR CI launched for exact branch head; outcomes pending. Do not claim source merged/green until observed. Owner tests only an authorized **official stable release**: published v120.53 unchanged, v120.54 merely reserved.
- **Following work:** Check PR CI Windows Setup, Desktop real Chromium, profile-actions Python, Android/device regressions and Supabase RLS. Resolve failures on this branch. Keep #167 open until exact-head results and integration; real-account Chrome/Instagram acceptance #83/#114/#164 remains separate.

## 2026-10-19 — P0 Windows Desktop robots: GRANADA #15 permanently protected targets FIXED IN MAIN

- **GRANADA #15 implemented, verified, integrated:** [PR #166](https://github.com/michels-lab/IG-Cleaner-Pro/pull/166), merge `da18aa1767eeb5b52baeec66807f9fded99d8478`, [issue #165](https://github.com/michels-lab/IG-Cleaner-Pro/issues/165) closed. Candidate HEAD `5cf121acae8dfab53a557e2bd525a5f6f1037ced` had **8/8 SUCCESS** checks: Windows Setup build/install/installed app launch/uninstall, offline real Chromium action/Automations contracts, Desktop rendered/local app, Android build, Android About installed visual, isolated Android Developer WebView notes, Supabase RLS.
- **Two real P0 source failures fixed:** `ActionRobot.start` on NEW authorized cohorts previously replaced owner/account durable `action-protected-<hash>.json` with a possibly stale/incomplete UI list, silently removing protected accounts. It now merges previously saved favorites on both new start and resume; the historical SHA256 filename (NUL-delimited owner/account) is preserved. Desktop `igcAutoProtect` previously sent a **protect** command even on an **unprotect** click, while optimistically flipping local state. It now sends explicit `unprotected:[u]` with matching owner confirmation and commits UI only after the backend accepts it; failures leave the safety guard displayed. Unprotect while active or from foreign/unbound owner is refused; an unbound Windows browser may only stage positive favorites locally until a new owner-approved batch is authorized. No relationship click, cookie transfer or live Instagram user change performed.
- **CI failures resolved without weakening identity:** intermediate exact SHA detected historical file hash fixture accidentally using literal backslash-zero, corrected to original NUL. Existing Windows contract rejected arbitrary scope updates with no bound owner; the controller identity guard remained strict, and a staged-local UI flow was added instead. The old offline planner expected standalone HTML to revoke durable robot protections; changed to assert it must not fake such a revocation. Later exact-HEAD all checks truly passed.
- **Next independent P0 for desktop robots:** [issue #167](https://github.com/michels-lab/IG-Cleaner-Pro/issues/167): if the UI's selected cohort includes a username protected **only** in the durable Windows file, the worker safely skips it but an untouched target could strand a pending review batch. Validate disk-protection collisions **before writing a new batch**, reject/replan rather than silently changing the approved cohort. Existing P0 live-Instagram requirements in [#164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), #83, #114, #133 remain open: verified real Following→Unfollow→Follow; third+ Pending batches and overlapping reimport; persistent robot Chrome session, 10-tab recovery, no ambiguous double-click or CAPTCHA bypass.
- **Translation/Developer separate:** English Windows PR #143 remains open with Developer Account navigation failure on its exact old head; #135 still needs physical/provider acceptance. #15 source change is a surgical Protect-control hunk, not full app localization.
- **Release status strictly separate:** official published GitHub stable **v120.53**; reserved v120.54 **not authorized/published**, owner only tests officially released Windows Setup/ZIP/APK. CI source green ≠ owner-installed live Instagram acceptance.

## 2026-10-19 — P0 WINDOWS ROBOTS: GRANADA #15 permanent Protect/Unprotect correction in exact-head CI

- **Owner-prioritized robot block:** [P0 roadmap #164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), [issue #165](https://github.com/michels-lab/IG-Cleaner-Pro/issues/165), [PR #166](https://github.com/michels-lab/IG-Cleaner-Pro/pull/166), branch `granada/windows-robots-protected-persistence-20261019`, exact active commit `5cf121acae8dfab53a557e2bd525a5f6f1037ced` (source/CI still in progress at writing, **not merged/published**).
- **Reproduced P0 source defects:** new `ActionRobot.start` replaced the permanent `action-protected-<owner-account>.json` data with potentially incomplete UI favorites, unprotecting historical saved profiles by omission. Desktop's Protect toggle sent `protected:[u]` even when the user toggled OFF and changed its UI before a durable response, so visible and backend protections could diverge. Both impact live Unfollow and Cancel Pending safety.
- **Implementation:** always merge persisted guard with UI additions at authorized job start, retaining the precise old NUL-delimited hash path; explicit one-profile `unprotected:[u]` requires matching owner confirmation, bound owner/account scope and an idle worker. Reject cross-owner or unbound arbitrary protection mutations, following existing Windows security tests. The app may stage new favorites locally **before** binding a robot owner, but must say they will be committed only on the next explicitly approved batch. No offline HTML unprotect claim without the installed robot. UI updates after server success and does not display false success after a rejected unprotect.
- **Tests:** new Python fake-worker/disk migration and original file naming tests; existing Windows owner-scope contract preserved; updated offline Automations planner asserts standalone cannot silently remove a Windows robot protection. Earlier red runs exposed two test/assertion mismatches (backslash-zero vs NUL filename; stale standalone/unbound scope assumptions), corrected without deleting original guards. Exact-head offline action/Automations suite, Desktop rendered and Desktop contract **passed so far**; integrated Windows Setup and remaining Android/RLS/Developer checks still running at this handoff. Do not merge until full same-SHA green.
- **Still P0:** real owner Instagram `Following`→Unfollow→`Follow` confirmation, 3+ Pending cohorts after reimport, persistent Chrome login/10 tabs and unread/ambiguous actions need installed **published release** acceptance (#83/#114/#133). English PR #143 and Android Developer #135 remain parked independently. **Public stable v120.53**, reserved v120.54 unpublished/not authorized. Source CI is not a release or live account proof.

## 2026-10-19 — OWNER PRIORITY OVERRIDE: P0 Windows Desktop Robots (not Android Developer)

**Owner instruction:** "dale prioridad a la version de los robots de escritorio, que le falta". Canonical open acceptance epic [#164 — Windows Desktop robots P0](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164); existing #83, #114, #107, #77, #133, #110 cross-linked in comments. This governs subsequent **Operación Granada** block selection and overrides earlier choices to prioritize Android Developer tests/English UI/cosmetics ahead of unfinished Windows robot operation.

**P0-A Unfollow:** Source implemented, published versions v120.49–v120.53 contain several fixes, but owner v120.48/v120.49 screenshots established `missing_profile_info` even with a visible Following button, and v120.52 showed 2/40 processed, 0 confirmed with 38 untouched. v120.53 now separates action Run from optional read-only recheck and recognizes `already_not_following`; **no verified owner-live Instagram Following→Unfollow→Follow transition exists**. Continue controlled instrumentation of actual DOM/control identity and no-click vs uncertain-click safety without bypassing challenges.

**P0-B Cancel Pending:** Sequential 3+ batches after overlapping Instagram imports, exact next eligible cohort, correct batch-size 20/30/40 preference/active separation, persistent journal, no replay after ambiguous click, no falsely Reviewed completion. Code shipped v120.48+, BR recovery source merged after v120.53; owner-live test of batches/reimports still **pending**.

**P0-C Chrome session/action recovery:** Separate persistent robot Chrome may show `/auth_platform/recaptcha` loop where ordinary Chrome works. Must not bypass CAPTCHA/copy cookies/retry aggressively. Issue Review Open Profile must share robot's Chrome session; ten eligible tabs and proven pre-click continuation/restart/cooldowns/protected states need installed owner acceptance. BR-01..BR-07 [issue #133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133) integrated into `main` **after public v120.53** and require an independently authorized release before owner can validate new behavior.

**P1 Profile Counts:** Read-only Instagram Followers/Following numeric collection, stored timestamp/precision, oldest-first cycle, pacing and full queue have offline/installed CI, but real signed-in Chrome and correct counts + restart remain unaccepted (#77/#107). PC→Android automatic history sync is not implemented and is not a P0 Windows requirement.

**P1 installed release/updater:** official latest GitHub stable **v120.53** (Windows Setup `IG-Cleaner-Pro-Windows-Setup-v120.53.exe` and checksums). v120.54 is a **reserved target, not published or authorized**; source merges do not update the installed robot. Setup install/upgrade preserves data in CI, but owner real in-place update, Authenticode signing (not configured) and physical-session QA remain open (#110).

**Lower priority, parked not erased:** [English PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) blocked by real installed Android Developer Account navigation test on that PR; [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) requires genuine provider/device sign-in. Neither is now the next default GRANADA task, except for unavoidable security/dependency blockers. Never claim offline fixtures verified Instagram real actions or ask Michel to test Actions artifact previews.

**Next implementation sequence:** P0-A exact owner-scope action result/real-control instrumentation and safe browser-session response → P0-B durable batch/reimport advancement → P0-C Chrome session/recovery → P1 read-only counts + installed Windows/backup acceptance, each in independent small-risk branches with exact-HEAD Windows integration/Chromium/safety tests. Any blocked owner-real-session step remains open; pursue another non-colliding Windows robot source task without claiming background work or publication.

## 2026-10-19 — GRANADA #14 Developer audit sandbox and AI prompt redaction integrated

- **GRANADA #14 integrated:** [PR #163](https://github.com/michels-lab/IG-Cleaner-Pro/pull/163), merge SHA `c949d5dc5147728739a174bbc54f63dfd8c41c1d`; [issue #162](https://github.com/michels-lab/IG-Cleaner-Pro/issues/162) closed. Exact PR head `d0a61094e02952c90a580823b675160237f6e1cd` passed **6/6 SUCCESS**: installed Windows Setup, Desktop contracts, Desktop rendered, normal Android compile + installed About UI, Supabase RLS. The local Developer auditor now rejects a symlink root, skips linked action/batch/historical journals without reading outside the intended workspace, and exports only canonical fixed diagnostic codes, descriptions and bounded counts rather than trusting arbitrary text in AI repair-prompt input. Added regression tests for real symlink privacy escape, preserving external owner bytes and filtering synthetic injected paths/usernames/tokens.
- The previous [GRANADA #13 PR #161](https://github.com/michels-lab/IG-Cleaner-Pro/pull/161) was merged with 7/7 checks as `ee961dc2fa7e73b973006d7fb955fe4be93dbbfa`; duplicate/corrupt results CSV no longer silently drops historical data on Profile Counts resume. Both #13 and #14 are **integrated source only**, not new published releases.
- **Still parked, never waived:** Windows English PR [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) failed Android Developer Account navigation test on that exact PR; parent physical/provider acceptance [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) and live Instagram robot acceptance [#133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133) remain open. Developer audit security QA does not itself validate owner login or app runtime action outcomes.
- **Published stable** remains `v120.53`; reserved `v120.54` has **not** been published or authorized. Owner tests only official published assets, never branch/Actions previews. No live Instagram user actions, production data changes or new release were performed.

## 2026-10-19 — GRANADA #13 merged; #14 Developer audit privacy candidate in CI

- **GRANADA #13 source integrated:** [PR #161](https://github.com/michels-lab/IG-Cleaner-Pro/pull/161) merged to `main` as `ee961dc2fa7e73b973006d7fb955fe4be93dbbfa`, [issue #160](https://github.com/michels-lab/IG-Cleaner-Pro/issues/160) closed. Exact PR head `a6f101d4cf6e605175a49135715a165c48a0d557` passed **7/7** CI check families (Profile Counts offline, integrated installed Windows Setup, Desktop rendered/contracts, Android rendered About/build, Supabase RLS). Profile Counts results CSV loader now rejects duplicate normalized usernames, invalid/truncated/malformed rows or extra/unknown/duplicate headers before resuming and rewriting, preserving original bytes; existing BOM/optional legacy formats remain compatible. No Instagram actions performed.
- **GRANADA #14 independent Developer privacy QA pending:** [issue #162](https://github.com/michels-lab/IG-Cleaner-Pro/issues/162), [PR #163](https://github.com/michels-lab/IG-Cleaner-Pro/pull/163), exact candidate head `d0a61094e02952c90a580823b675160237f6e1cd`. The developer read-only audit formerly followed symlinks from `data_root` to unrelated local files and trusted free-form report strings when exporting an AI diagnosis. Fix rejects symlink root, skips linked action/batch/historical journals with aggregate finding codes, and sanitizes AI repair prompts to canonical allowlisted diagnostics, bounded counts, safe revision metadata and fixed limitations. Tests exercise symlink privacy and synthetic injected labels/tokens while preserving original journal files. Desktop contract CI passed; installed Windows and other exact-head checks in progress. This branch does not modify Android Developer provider login or account navigation.
- **Still open/parked:** English UI [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143), Android Developer real provider/device acceptance [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135), owner Instagram real action/Chrome acceptance [#133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133). Source regression coverage is not live owner acceptance.
- **Release boundary:** public stable stays **v120.53**; v120.54 reserved/unpublished, no owner approval to publish. User tests only official published GitHub release assets. No release or production cloud mutation from either block.

## 2026-10-19 — GRANADA #13 Profile Counts result-CSV lossless resume candidate

- New independent [issue #160](https://github.com/michels-lab/IG-Cleaner-Pro/issues/160), [PR #161](https://github.com/michels-lab/IG-Cleaner-Pro/pull/161), exact candidate head `a6f101d4cf6e605175a49135715a165c48a0d557`, branch `granada/profile-counts-safe-csv-recovery-20261019`. **NOT merged, not released** while exact-HEAD CI is ongoing.
- Source problem: Profile Counts `read_results()` previously silently collapsed duplicate rows into a dict, discarded invalid usernames and allowed unknown columns that its next `save_results()` would drop. This could destroy recoverable historic CSV evidence after an otherwise normal resume. The fix validates strict parseable CSV, required/unique/known headers, consistent row length and duplicate canonical usernames; refuses to start collector on corrupted owner history and **never rewrites the original CSV automatically**.
- New `tests/test_granada_csv_recovery.py` covers duplicated identical/case-aliased/conflicting usernames, missing/duplicate/unknown columns, truncated/surplus/malformed CSV, BOM and optional legacy metadata compatibility, and Windows Collector load-only failing without Chrome side effects. Explicit CI gates in Profile Counts Linux and Windows installed Setup workflows. Windows English [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143), Android Developer owner acceptance [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135), live Instagram [#133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133) remain separately blocked; this PR does not touch those.
- Published stable remains **v120.53**, v120.54 reserved/unpublished and no owner authorization to publish. User tests only official published releases, never PR artifacts. Source implementation ≠ merged ≠ published ≠ installed-owner acceptance.

## 2026-10-19 — GRANADA #12 private Android UI evidence merged (6/6 exact-HEAD)

- **GRANADA #12 integrated:** [PR #159](https://github.com/michels-lab/IG-Cleaner-Pro/pull/159), merge SHA `b86ce64ca03c08520405c1bca78043e4188b601d`, [issue #158](https://github.com/michels-lab/IG-Cleaner-Pro/issues/158) closed. Exact candidate head `9b3659fe8f331374d92186f29da276c337ed7602` achieved **6/6 SUCCESS**: installed Android Home/About compact/wide PNG capture and binary-hash evidence, installed Android Developer WebView test, normal Android build, Desktop local app contract, Desktop rendered and Supabase RLS.
- Replaced flaky scoped Android external `adb pull /sdcard/Android/data/...` (observed red after all 12 UI tests green in #11) with installed **debug APK private screenshot storage** using `getFilesDir()`, read via `adb exec-out run-as <debug app package> cat files/igc-ui-capture/<fixed filename>`. New collector refuses stale outputs, missing/invalid image headers and mismatched viewport, and stages **all eight** verified PNGs atomically before existing nonblank image and APK source-hash visual provenance gates. Added independent offline tests and Android visual workflow path triggers/gate; public app runtime not changed.
- Initial #12 CI exposed one implementation error in the fixed screenshot filename generator and a test-only wrong viewport parser reading the parent directory. Both corrected and exact-HEAD reruns verified green. No claims of Android Developer provider OTP/physical-Samsung owner acceptance: [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) remains open.
- **Remaining blocked:** Windows English UI [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) had installed Developer Account navigation failure and is not merged. Passing Developer test in #12 branch does not waive that original exact-HEAD red check or prove cross-platform English translation complete. Follow GRANADA noncolliding independent backlog.
- **Official release:** v120.53 remains published; v120.54 is reserved/unpublished and requires fresh owner publication consent. No actual Instagram login, follow/unfollow/cancel, cloud mutations or release publishing were performed by #12. Owner tests only official published GitHub installers/APK/HTML, never workflow artifacts.

## 2026-10-19 — GRANADA #11 merged; #12 private Android screenshot extraction under full emulator QA

- **GRANADA #11 integrated:** [PR #157](https://github.com/michels-lab/IG-Cleaner-Pro/pull/157) merged into `main` as `1730b1f5fe75c8e050ac01b7eef3969281a88d9a`; [issue #156](https://github.com/michels-lab/IG-Cleaner-Pro/issues/156) closed. Exact PR head `602b07b15be26cc2fb1a0e5aa646ebd0a255a1b7` passed **5/5 check families**, including a **same-commit rerun** of the Android installed About visual job that had originally failed to retrieve its screenshot folder after both sets of `OK (12 tests)`. This is fully integrated source documentation, **not** newly published software.
- **GRANADA #12 active independent fix:** [issue #158](https://github.com/michels-lab/IG-Cleaner-Pro/issues/158), [PR #159](https://github.com/michels-lab/IG-Cleaner-Pro/pull/159), branch `granada/android-private-visual-evidence-20261019` at current head `9b3659fe8f331374d92186f29da276c337ed7602`. Source root: intermittent `adb pull` from scoped external `/sdcard/Android/data` while real emulator UI screenshots were captured. The installed test now writes screenshots to app-private `getFilesDir()`; an explicit `adb exec-out run-as <debug-package> cat files/igc-ui-capture/<name>` helper validates 8 expected PNG signatures and viewport sizes and atomically stages all without allowing stale or partial evidence. Existing rendered-pixels+APK-hash manifest remains mandatory.
- The initial isolated test failed because the new collector's filename comprehension omitted `for section in sections`; corrected. The next test failed because a mock-adb fixture interpreted the slash-containing directory `igc-ui-capture` as a viewport; corrected without relaxing actual evidence checks. Exact head `9b3659fe8f331374d92186f29da276c337ed7602`: **offline transfer unit tests now passed**; installed emulator extraction / Android visual manifest still in progress at this handoff. PR not merged, no new release.
- **Open and separate:** Windows English [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) remains blocked by installed Android Developer Account navigation failing at the exact `#page-sync.active` readiness assertion; issue [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) remains open for genuine provider login/owner physical-device tests. #12 is a screenshot evidence reliability fix, **not** a Developer login/OTP fix.
- **Publication:** official GitHub stable remains **v120.53**; `releasePolicy.nextRelease` v120.54 reserved/unpublished. There is no owner authorization to publish a new release. User reviews/tests only official published GitHub packages, never workflow preview artifacts. No actual Instagram session, follow/cancel action, owner data or production cloud mutation by #12.

## 2026-10-19 — GRANADA #11 Android screenshot extraction gate (exact-head rerun)

- Profile Counts release-guide [PR #157](https://github.com/michels-lab/IG-Cleaner-Pro/pull/157), head `602b07b15be26cc2fb1a0e5aa646ebd0a255a1b7`: 4/5 exact-head CI check families SUCCESS (Desktop, Desktop rendered, Android compile, Supabase RLS). **Installed Android About screenshot evidence initially FAILED after compact and wide instrumentations each returned `OK (12 tests)`**: `adb pull /sdcard/Android/data/com.michelslab.igcleaner.beta/files/igc-ui-capture/` exited 1, so visual screenshot provenance is not established. Do not conflate test pass with screenshot acceptance.
- Re-ran only the failed Android visual job via GitHub Actions job rerun against the exact unchanged PR head; re-run is still in progress as recorded. Root cause may be runner/emulator storage path but is **unconfirmed**. The source documentation fix itself remains pending CI merge.
- Public stable still v120.53, v120.54 unpublished; no release authorized. Owner tests only official published releases.

## 2026-10-19 — GRANADA #9/#10 integrated, #11 release-guide QA underway; Developer #4 still parked

- **GRANADA #9 merged:** [PR #153](https://github.com/michels-lab/IG-Cleaner-Pro/pull/153) to `main` SHA `dc229e38fde26dbaac5bf8798aae36bc3f160ef5`, issue [#152](https://github.com/michels-lab/IG-Cleaner-Pro/issues/152) closed. Exact PR head `3d6abfdfde2b61e4fa11215ac1dbacc7611db69f` passed **7/7** CI check families, including Windows integrated Setup installed smoke, Desktop rendered/contracts, Android About/build, Profile Counts offline and Supabase RLS. Old CSV rows claiming `ok` without numeric/date evidence are no longer skipped or counted as verified; Windows API displays `invalid_evidence` without rewriting the source file. CLI opt-in failure retry behavior unchanged.
- **GRANADA #10 merged:** [PR #155](https://github.com/michels-lab/IG-Cleaner-Pro/pull/155) SHA `9159617e1ca716d9c15d650deee33b5956077e10`, issue [#154](https://github.com/michels-lab/IG-Cleaner-Pro/issues/154) closed. Exact PR head `57d084b7089fb9f7510dd2b05eda342804f8b22f` passed **6/6** CI check families, including installed Windows Setup, Android About/build, Desktop UI and RLS. Dated-history API now flags pre-validation invalid successful readings on read without deleting or rewriting archived CSV bytes or changing pagination. Verified numeric zero remains valid.
- **GRANADA #11 implementation/CI in progress:** [issue #156](https://github.com/michels-lab/IG-Cleaner-Pro/issues/156), [PR #157](https://github.com/michels-lab/IG-Cleaner-Pro/pull/157). The guide `docs/PROFILE_COUNTS_ROBOT.md` incorrectly claimed v120.47 was the current stable and v120.48 unpublished. It now directs readers to the distribution manifest's `releasePolicy.currentStableRelease` and actual official GitHub Releases; historical v120.47 remains identified as historical. New CI guard in `tests/test_update_docs_contract.py`. Initial check failed due test expecting unformatted `not` while guide emphasized the word in Markdown; repaired to plain `not` in PR head `602b07b15be26cc2fb1a0e5aa646ebd0a255a1b7`; latest exact-head CI underway, no merge claim until passed.
- **Still parked:** English Desktop [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) failed installed Android Developer Account navigation check despite passing 7/8 other check families; [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) remains open for real provider/device acceptance. Neither robot live Instagram reliability nor Developer installed owner login can be inferred from offline CI.
- **Release boundary:** Published stable remains **v120.53**, `releasePolicy.nextRelease` v120.54 is reserved/unpublished; no new publication authorization. User tests only official published GitHub installer/APK/HTML, not GitHub Actions/PR build artifacts. These GRANADA merges only change source, not installed owner software.

## 2026-10-19 — GRANADA #9/#10 parallel safeguards; #4 Developer acceptance still red

- **GRANADA #4 remains unmerged:** [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) head `6522f5e02d431ae8e87b8fe0021581fac736f65f` completed 7/8 exact-HEAD check families SUCCESS, including installed Windows Setup and real Chromium account switch; **installed Android Developer APK failed** at `DeveloperEditionTest.untilJsTrue`: *Developer Account navigation did not activate the real sign-in screen; last WebView result: false*. This failure persists even after separate source/test QA PR #151 was merged. Issue [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) and [#142](https://github.com/michels-lab/IG-Cleaner-Pro/issues/142) have exact failure notes. Do not mark Developer acceptance green, bypass the gate, or merge the translation PR based on partial CI evidence.
- **GRANADA #9 implemented but pending final check:** [issue #152](https://github.com/michels-lab/IG-Cleaner-Pro/issues/152), [PR #153](https://github.com/michels-lab/IG-Cleaner-Pro/pull/153) head `3d6abfdfde2b61e4fa11215ac1dbacc7611db69f`: standalone CLI and Windows Profile Counts now verify historical `ok` rows with central dated-evidence predicate rather than trusting raw status. Invalid legacy results are re-queued, excluded from progress and returned as read-only `invalid_evidence` warnings; original CSV bytes preserved. Existing opt-in error retry unchanged. Owner/IG account isolation and valid measured zeros covered. Dedicated Linux Profile Counts/normal Desktop/Android/RLS CI green so far, Windows frozen Setup still running at log time; do not claim merged.
- **GRANADA #10 implemented but pending final check:** [issue #154](https://github.com/michels-lab/IG-Cleaner-Pro/issues/154), [PR #155](https://github.com/michels-lab/IG-Cleaner-Pro/pull/155) head `57d084b7089fb9f7510dd2b05eda342804f8b22f`: paginated old dated Profile Counts history flags invalid success evidence only in **returned response**, without rewriting/removing any rows, changing offsets or marking valid zero as invalid. Tests in existing audit suite. Independent of PR #153; CI still running. No change to live Instagram actions.
- **Public stable remains v120.53**; v120.54 reserved, not authorized or published. User tests only official published GitHub installers/APK, never Actions/PR previews. Live Instagram/Profile Counts acceptance, physically installed signed APK/OTP, and Android Developer account behavior remain separate open gates.

## 2026-10-19 — GRANADA #8 installed Developer QA green, integrated; #4 revalidation requested

- **GRANADA #8 merged:** [PR #151](https://github.com/michels-lab/IG-Cleaner-Pro/pull/151) at `bed5e5eb2e54a690e261bd558a09075b24f64413`. Exact PR head `54a7738c7f099ddf6d533193c87d600bbd317a7e` passed **5/5 checks**, including installed Developer APK with real WebView section notes, reload and Downloads report, Android About visual, Android build, Desktop and RLS. [Issue #150](https://github.com/michels-lab/IG-Cleaner-Pro/issues/150) closed. This repairs the unstable compound developer instrumentation, **not** a claim that user/provider login has been validated on physical Android; parent #135 remains open.
- **GRANADA #4 resumed:** branch [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) head `407a948ff64a3f7de55496205a066f7dff72b77e` now requests new exact-head CI with updated Android Developer test merged into latest `main`. Previous 7/8 verdict is obsolete; **do not merge until new full CI is green**. Windows-only 115 high-traffic English UI occurrences plus five launcher messages remain source changes; full Web/Android embedded-English parity is a separate future block.
- **Public stable unchanged:** v120.53; v120.54 remains unpublished/unapproved. Owner tests official published installers only. Live Instagram action confirmation, genuine OTP/provider sign-in, signed phone install/upgrade and cross-device isolation are separate acceptance tasks.

## 2026-10-19 — GRANADA #7 integrated; #8 Developer installed QA pending

- **GRANADA #7 source integrated:** [PR #149](https://github.com/michels-lab/IG-Cleaner-Pro/pull/149) merged into `main` as `679a377b54465193bd841f73e74ce15974eb5397`; [issue #148](https://github.com/michels-lab/IG-Cleaner-Pro/issues/148) closed. Exact PR head `830f2dc747bfd7891f4e6a2dee25cdfc96d6cb80`: **6/6 SUCCESS**, including Desktop/Android/RLS, actual Windows integrated Setup install/uninstall and historical Profile Counts audit regression. Existing valid historical evidence remains byte-preserved. False successful rows with bad number/date/username no longer append to the dated journal or count as successfully measured when prioritizing next read-only re-audit.
- **GRANADA #8 remains separate:** [PR #151](https://github.com/michels-lab/IG-Cleaner-Pro/pull/151), [issue #150](https://github.com/michels-lab/IG-Cleaner-Pro/issues/150). Android Developer installed WebView test was split into observable readiness/navigation, precise section targeting, note persistence, actual reload and native Downloads export with bounded polling. Await the full exact-head emulator verdict; no inference of real OTP/physical Android acceptance. [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) remains parked with red Developer CI until actual independent evidence is reconciled.
- **Still:** published stable v120.53, reserved next v120.54 not published or authorized by GRANADA. Owner tests only official GitHub stable installers/releases. Live Instagram outcome/Owner Windows acceptance and Android Developer provider login still require post-release physical checks.

## 2026-10-19 — GRANADA #6 integrated; #7 evidence QA and #8 Android Developer instrumentation isolated

- **GRANADA #6 merged:** [PR #147](https://github.com/michels-lab/IG-Cleaner-Pro/pull/147) into `main` as `ff9ef4706f216d0ade2106520e1bca810988cd7a`. Exact candidate head `3d42c6c109474ebab07cef3f928d2b8d8c7e851f` had **7/7 SUCCESS** including Profile Counts offline, Windows frozen Setup installed smoke, Desktop render/contracts, Android About/build, and RLS. [Issue #146](https://github.com/michels-lab/IG-Cleaner-Pro/issues/146) closed as source-implemented. Persisted visit/rest JSON with malformed but parseable entries now fails closed without wiping original cooldown journal. Genuine expired visits still prune in memory. No CAPTCHA bypass or Instagram relationship actions.
- **GRANADA #7 pending merge:** [issue #148](https://github.com/michels-lab/IG-Cleaner-Pro/issues/148), [PR #149](https://github.com/michels-lab/IG-Cleaner-Pro/pull/149), head `830f2dc747bfd7891f4e6a2dee25cdfc96d6cb80`. Distinct `tools/profile_counts_audit.py` and `tests/test_profile_counts_audit.py` harden valid measurement evidence (ASCII integer pair, IG username, timezone-aware non-future timestamp) before append-only date migration and treating a row as successfully measured. Tests prevent false `ok`, preserve prior CSV bytes and support verified numeric zero. Desktop/Android/RLS and Profile Counts tests passed; Windows installed Setup exact-head completion pending. Earlier invalid historical rows are NOT destructively rewritten. No release authorized.
- **GRANADA #8 pending installed Android Developer QA:** [issue #150](https://github.com/michels-lab/IG-Cleaner-Pro/issues/150), [PR #151](https://github.com/michels-lab/IG-Cleaner-Pro/pull/151), head `54a7738c7f099ddf6d533193c87d600bbd317a7e`. Replaces ambiguous compound `evaluateJavascript` navigation/pick/save in real Android Developer instrumentation with explicit bounded state assertions; still tests original real WebView, account page, exact locator, saved note across reload, native Downloads export and no cloud mutation. Android Developer emulator full result pending. This does not establish actual provider OTP login or physical owner Samsung acceptance; parent #135 remains open.
- **GRANADA #4 still parked** [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143): 7/8 checks; Android Developer check red, not merged. Treat #8 as a separate diagnostic, never waive the failing check.
- **Release gate:** published stable remains **v120.53**; reserved v120.54 not authorized or published. Michel tests ONLY official published release assets, never GitHub Actions previews. Live Instagram and cross-device provider acceptance (#133/#135/#107/#77) remain distinct open gates.

## 2026-10-19 — GRANADA #5 merged; #4 parked for Android Developer instrumentation

- **GRANADA #5 complete source integration:** [PR #145](https://github.com/michels-lab/IG-Cleaner-Pro/pull/145) merged to `main` at `fe9a32bffa8909109c5d4ae6ecf29c7bdc6123ae`; [issue #144](https://github.com/michels-lab/IG-Cleaner-Pro/issues/144) closed. All five exact-head checks at `4c7adab872f4d00c039c9467cc32ff2348c4f1c7` **SUCCESS**: Desktop app contracts (including new release-agent guard), Supabase RLS, Android build, installed About screenshots and rendered Desktop. Removed stale v120.35/v120.36 as current/next from live release agents; all future publication requires manifest current/next, real GitHub Releases and fresh owner authorization.
- **GRANADA #4 still NOT merged:** [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143), head `bbc6456d92671e3765db6a71288961c64b2c9d98`: 7/8 exact-head checks **SUCCESS** (Desktop contract, Chromium/offline, Windows installed Setup, Android build, Android About, Supabase RLS, Desktop rendered); **Android Developer Edition installed WebView instrumentation FAILURE** (`DeveloperEditionTest.realDeveloperBuildSupportsAccountNotesAndRestart`, expected `true`, got `null`; existing issue [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135)). That failure is NOT proof the Windows English patch broke Developer Android: the English PR does not change Android source or embedded workspace. Nonetheless, do **not** treat 7/8 as all-green, do not merge or release the candidate until accepted under proper QA; log and return separately under #135. Windows-specific text and tests corrected historical Spanish assertion expectations without weakening account/instance guards. Other Web/Android full-English parity still remains pending.
- **Release status:** official public stable stays **v120.53**, v120.54 reserved/unpublished. The user validates only official published assets; no Instagram live action, real OTP/login on the owner's device or production upload was performed by these blocks. GRANADA resumes at next independent noncolliding task while #143/#135 remains parked.

## 2026-10-19 — GRANADA #3 integrated; #4/#5 independent branches (QA pending)

- **GRANADA #3 — finished:** [PR #141](https://github.com/michels-lab/IG-Cleaner-Pro/pull/141) merged as `6675122fa0d2d3396ff1ba40a15851babb646f8e` after all 5 exact-head CI check families passed. [Issue #140](https://github.com/michels-lab/IG-Cleaner-Pro/issues/140) closed. `docs/UPDATE_AND_STATE_MIGRATION.md` now correctly identifies the published stable v120.53 and reserved unpublished v120.54, with `tests/test_update_docs_contract.py` guarding against future mismatch.
- **GRANADA #4 — development candidate, NOT merged:** [issue #142](https://github.com/michels-lab/IG-Cleaner-Pro/issues/142), [PR #143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143). Scoped English runtime cleanup: 88 selected UI strings / 115 occurrences in Windows/Desktop, five Windows launcher startup/errors. Preserves serialized legacy `pendiente/vacío`, Instagram Spanish relation recognition, app auth and robot action logic. Added translated-label and persistence regression suite. Initial CI found outdated Spanish regex in `tests/multi-instagram-contract.test.cjs` and `tests/test_native_desktop.py`; those assertions were updated to validate the same safety boundaries against English copy. Exact-head recheck remains running, including Windows installed Setup and Android Developer. A prior Android Developer run hit a WebView-instrumentation `expected true, got null` failure in a separately owned area; do not mark accepted or modify Android as part of this English-only PR. **Public Web `index.html` and embedded Android workspace NOT translated in this pass; cross-platform English parity is a separate pending block.** Dedicated log in PR branch `docs/GRANADA_04_DESKTOP_ENGLISH_RUNTIME_2026-10-19.md`.
- **GRANADA #5 — development candidate, NOT merged:** [issue #144](https://github.com/michels-lab/IG-Cleaner-Pro/issues/144), [PR #145](https://github.com/michels-lab/IG-Cleaner-Pro/pull/145). Removed stale v120.35/v120.36 current-publication directives from active GitHub agent/Copilot instructions, binding release decisions to `releasePolicy.currentStableRelease`, `releasePolicy.nextRelease` and verified official GitHub Releases. New CI contract prohibits stale hard-coded agent claims; first candidate failed its new guard due missing explicit generic publisher path, repaired on the isolated branch. Exact-head recheck ongoing. Dedicated log in PR branch `docs/GRANADA_05_RELEASE_AGENT_GOVERNANCE_2026-10-19.md`.
- **Do not conflate:** current released stable remains **v120.53**; v120.54 **not** published or authorized by these blocks. Owner only tests official published assets, never Actions previews. #133 robot live Instagram and #135 Developer physical/provider acceptance remain open. No user data, Instagram actions, release assets or production secrets modified by these branches.

## 2026-10-19 — GRANADA #2 integrated; GRANADA #3 version-guidance PR in independent QA

- **GRANADA #2** [PR #139](https://github.com/michels-lab/IG-Cleaner-Pro/pull/139) merged into `main` as `490313a3b23712ff7e05fbe79a93ac82188bd274` after 6/6 exact-head checks SUCCESS: verified Windows updater offline tests, actual frozen executable, installed Windows Setup smoke, Desktop, Android rendering/build, Supabase RLS. ZIP pre-Setup snapshot includes per-file SHA-256 manifest, rejects missing/duplicate/unsafe/corrupt members, excludes linked files and re-verifies before launching Setup. **No new GitHub release** and no physical-owner Windows upgrade acceptance claimed (#110 stays open).
- **GRANADA #3** [issue #140](https://github.com/michels-lab/IG-Cleaner-Pro/issues/140), [PR #141](https://github.com/michels-lab/IG-Cleaner-Pro/pull/141) isolates stale update guidance (v120.44 mislabeled current despite public v120.53); updates text and adds automatic docs-vs-manifest version contract. CI pending; do not call merged/shipped until verified.
- GRANADA #1 Focus [#137](https://github.com/michels-lab/IG-Cleaner-Pro/pull/137) already integrated as `c44589d6855f0b8bacd07d336edcb8f0d8dbe3a9`. Live Instagram/Android Developer acceptance (#133/#135) remains distinct. Stable **v120.53**, reserved **v120.54**. Owner tests only official published release assets, not branch previews.

## 2026-10-19 — GRANADA #1 Focus priority pool integrated; #2 isolated updater QA in progress

- **GRANADA #1** Focus previews PR [#137](https://github.com/michels-lab/IG-Cleaner-Pro/pull/137) merged into `main` at `c44589d6855f0b8bacd07d336edcb8f0d8dbe3a9`. Exact PR head `ee453fabc11538a8d317e8621dbef317a811f04f` had 8 of 8 GitHub checks SUCCESS, including installed Windows Setup, Profile Counts offline, Desktop, Android About and Developer runtime. A 20/30/40 Focus batch now fills from all eligible priority categories rather than stopping at the first tier. This is **source-integrated, not a new release**; installed owner acceptance is separate.
- **GRANADA #2** independent updater safety task [#138](https://github.com/michels-lab/IG-Cleaner-Pro/issues/138), PR [#139](https://github.com/michels-lab/IG-Cleaner-Pro/pull/139) on `granada/windows-verified-restore-points-20261019`. Validated local robot/UI ZIP snapshots with checksums before launching Windows Setup; separate source and tests, no changes to Focus, Instagram robot or Developer. Exact-head CI **in progress**, do not mark merged or released. Dedicated log: `docs/GRANADA_02_WINDOWS_RESTORE_2026-10-19.md` (in PR branch).
- Stable remains **v120.53**; next v120.54 reserved. Owner tests installed official releases only, **not** Actions previews. Open #133, #135 and real-session issues remain unclosed until release/device acceptance. No GitHub release publication was requested by this GRANADA continuation.

## 2026-10-19 — GRANADA #1: Focus preview underfill, separate PR (#137)

- **Operación GRANADA:** se aparcan #133 (release y prueba Instagram real del robot ya integrado) y #135 (Android Developer autenticación/proveedor/dispositivo), y el issue #57 estaba ya implementado y publicado en v120.40 aunque la aceptación física seguía pendiente. No editar esos componentes ni reinterpretar CI como aceptación del usuario.
- Se eligió #136 en rama `granada/focus-priority-full-batches-20261019`, PR [#137](https://github.com/michels-lab/IG-Cleaner-Pro/pull/137). Falla fuente: el pool principal de Focus devolvía **solo la primera categoría no vacía**: uno o dos `changed` suprimían los demás elegibles en tandas 20/30/40. El editor v125 mantenía la misma selección parcial en otro algoritmo duplicado.
- Corrección candidata: priorizar `changed -> critical -> risk -> demás` dentro del **pool elegible** con deduplicación estable, orden por evidencia/prioridad, y una única fuente utilizada tanto por preview congelada como por el editor. Persistencia de usernames congelados, reimport stale y confirmación explícita conservados. No se toca robot ni Android.
- Prueba nueva `tests/focus-batch-priority.test.cjs` conectada a `.github/workflows/ci.yml`, cubre 1 cambiado + restantes, exactitud de conteo, candidatos filtrados, Pending independiente y reimport que obliga a confirmar.
- **Evidencia:** commit candidato `cf46361ca1e40875cd6d0251f868290b96ba294e`; Desktop contracts, Desktop visual, Profile Counts offline y RLS PASS. En el mismo candidato Developer Android falló por el SDK `unknown archive` al descargar una imagen del emulador, **antes de instalar la app**, sin conexión causal establecida con Focus. Un reintento de **solo ese job** quedó solicitado; no se modificó Android. Un merge/publicación sigue sujeto a CI pertinente y normas de release. Stable pública v120.53 permanece intacta.

## 2026-10-19 — BR-01–BR-07 implementation merged: PR #134, release not authorized

- **Merged product source**: PR [#134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134) into `main` at `8df8f3b27747b0ba1ccfd896664676223219f4ac`. This replaces the previous document-only candidate status for BR-01..BR-06; the original owner bug #133 is still open for actual release acceptance.
- **Robot**: persistent batch-size UI selection, same persistent robot Chrome session for manual Issue Review, safe no-click retry/advance, distinct terminal `already_not_following`, historical read-only re-audit and journal history retention, clearer counters. New backend guard refuses approval while targets remain *untouched* (but permits explicitly recorded uncertain targets to remain unresolved, never Reviewed).
- **Developer twin**: Windows launcher (`--developer`) with separately isolated workspace/session, same public login workflow, anchored persisted annotations and sanitized JSON/AI prompt audit export; Android separate `.developer` package, installed real WebView/UI tests, annotations and native Downloads export. Production cloud writes are blocked at relevant Developer native/browser boundaries. Source code does **not** prove real OTP provider login or installed physical-device acceptance.
- **Exact PR head CI** `8f725d109170862afc2aefaa8ac42039a6a465ee` all eight checks **SUCCESS**: Desktop local-app, Supabase RLS, Android build, Android About installed emulator, Android Developer installed emulator, Windows integrated Setup install/runtime, Desktop visual, Profile Counts offline contract. During QA corrected two obsolete Android contract assertions and added a backend regression refusing premature batch approval. New `main` merge SHA is separately verified; record post-merge CI separately when available.
- **Still NOT released**: current public stable remains **v120.53**. v120.54 neither authorized nor published. Michel uses official stable releases for testing, not branch builds or Actions artifacts. Live Instagram following/unfollowing, original user session reliability, real OTP/account switching on physical Windows/Android, Samsung acceptance and signed public Developer APK distribution remain external/product release acceptance work. No bypass of Instagram challenges or uncertain clicks.
- **Documents**: detailed [BR-01–BR-07](docs/PENDING_BLOCK_ROBOT_RECOVERY_DEVELOPER_TWIN_2026-10-19.md) remains historical acceptance spec. Issues #133 and #135 remain open until real installed-release and provider acceptance.

## 2026-10-19 — Gran bloque de recuperación y Developer twin (especificación registrada)

- Nuevo contrato de ingeniería: `docs/PENDING_BLOCK_ROBOT_RECOVERY_DEVELOPER_TWIN_2026-10-19.md` (BR-01–BR-07). Cubre batch size, prefetched huérfanos, sesión única, reauditoría segura de tandas históricas, contadores, gemelo Developer con anotaciones ubicadas y exportación IA, y QA de instaladores.
- **Evidencia:** documento comprometido en `c9ca61063fb73be40e7986ef8cf9cc03e084a551`. Es trabajo documental y diseño de pruebas: **todavía no se reparó el ejecutable, no se corrieron pruebas y no hay nuevo release**.
- Próximo paso de implementación: máquina de estados y contratos de persistencia, después Chrome-context compartido; conservar v120.53 como estable hasta autorización explícita de publicar versión nueva.


## 2026-10-19 — Developer real-login preservation: OTP, device registration and production write barriers

Found a **real user login regression** caused by trying to perform production writes from an otherwise read-only Developer Edition. A valid native Android password or OTP login was followed by `touchDevice()` (Supabase device upsert) and thus could appear failed despite authentication. Both normal-user auth and production safety are now separate:
- Android `MainActivity.touchDevice()` intentionally returns without production upsert only in the standalone `.developer` package. Public app registration remains unchanged.
- Android `SyncApi.verifyOtpAndSetPassword()` still verifies a real OTP and keeps the developer session, but skips the production Auth password update in Developer; ordinary public app still updates the password as before. Visible native success copy explicitly says the password was not modified.
- Desktop/Android shared Web `verifyOtpAndSetPassword()` likewise authenticates with a real OTP but bypasses Auth password PUT in Developer only, and reports that accurately. Read-only cloud RPC boundary restrictions remain intact. An added Node regression test verifies *Developer OTP does not PUT Auth user* while *public OTP does*.
- The first installed Android Developer emulator run reached and **passed native guard tests**, then exposed a test race at line 101 while `location.reload()` was replacing the WebView document (a JavaScript evaluation returned `null`). The UI test now requires actual new-document context and restored notes, instead of treating the outgoing page as ready. **Final Android Developer installed test on the updated head is still pending**; do not claim Android Developer accepted/released.
- Previously verified: Windows installed Setup + Desktop visual + Profile Counts + ordinary Android About tests passed for earlier candidate revision; live owner Instagram, OTP provider physical-device delivery and real UI sign-in remain acceptance gaps.

Implementation remains in draft [PR #134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134), release not published, issue [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) open. No owner-created release request issued this block.

## 2026-10-19 — Historical no-click re-audit scale + Developer Android native guard (large-block continuation)

**Scope:** draft PR [#134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134), not merged/released. Windows user tests must use official stable release only; v120.53 remains the public version, and v120.54 is still a candidate.

- Re-audit historical failures: `recheck_action_readonly(..., allow_unacted_observation=True)` now allows **previously proven pre-click failures** to be inspected, explicitly describing a *current visible relationship state* without claiming an Unfollow/Cancel action succeeded. No relationship-changing button is clicked; original action journal remains intact.
- Scalability: `recheck_history` prioritizes profiles never previously re-audited and rotates older unresolved observations rather than endlessly reopening the first 1,000 records. Already observed not-following profiles are omitted from redundant later historical scans. A new action is never inferred from a later read-only observation. Python fixtures test multi-page rotation, protected users, original-byte preservation, no-click classification and the AI report's redaction.
- Android Developer security: `SyncApi` now enforces production cloud-write denial at the **native HTTP request boundary**, not just JavaScript buttons. Auth password/OTP/session login and read-only queries remain available. Emulator test validates this pre-network guard, plus WebView note retention and downloaded combined JSON report.
- CI evidence: exact branch revision `15f1f7b7` passed Profile Counts, Desktop UI, Android About and installed Windows Setup. Next revision corrected the Android Gradle `testBuildType` selection; source tests then reached an installed Developer APK, and **native cloud-write guard test passed**. The sole Android Developer WebView test failure at `da59613b` was `null` during a page reload race; the instrumentation now explicitly waits for a fresh document before testing note restoration (`44df132d`). Await exact-commit validation; do **not** mark Android Developer ready until full instrumentation passes.
- Developer QA/limitations: real Supabase sign-in provider on physical devices, Chrome account mutation verification, uninstall/update preservation on user's PC, actual Android device and original Instagram pending/follow state remain owner acceptance items. Android audit scans UI only, not Windows journals.

**Open:** issue [#133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133), Android Developer [#135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135), broader physical/sync issues #24/#73/#77/#83/#107/#110/#114; no new stable release authorization.

## 2026-10-19 — Historical robot failures: automatic READ-ONLY re-audit (candidate)

- **Source:** draft PR [#134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134). New **Re-audit old failures (read-only)** control in Automations operates on the selected owner + Instagram workspace + task, selecting historical `review/error/blocked` action records automatically. It confirms the operation **once for the whole set**, opens the verified persistent Chrome session, and runs only `recheck_action_readonly` without another relationship click. The original action journal is unchanged. Protected profiles are excluded.
- **No phantom Reviewed or success:** historical observations are saved separately under `instagram-actions-<scope>-historical-rechecks.json`, never as new Unfollow successes or reviewed approvals. An observed `Follow / Follow Back` state records `observed_not_following` at inspection time, NOT proof that a prior Unfollow was clicked. Unverifiable results remain `still_unresolved`. All outcomes keep bounded per-profile timestamps; the summary API returns only counts and the UI clearly labels historical read-only progress separately from the normal action batch.
- **No 10-tab deadlock in read-only:** all genuinely read-only inspection tabs now close safely whether or not an earlier action is ambiguous. Tabs with ambiguous *new* relationship-changing results still remain protected against replay. No CAPTCHA bypass.
- Developer audit excludes historical observation ledgers from action journal counts and reports aggregated historical observations without names or raw account data. New `tests/test_historical_recheck.py` and Automations execution assertions cover owner confirmation, original journal immutability, protection, distinct observation labels, JSON/AI redaction, and no per-profile action approval.
- **Validation pending:** source changes are not an official stable release; offline fixtures and exact-head CI have not yet established live Instagram acceptance. Last stable remains **v120.53**; v120.54 is reserved/unpublished. Keep #133 open until real installed release + owner acceptance.

## 2026-10-19 — Large pending-block continuation: Windows robot + two Developer twins (candidate, no release)

**Authoritative worktree:** draft [PR #134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134), branch `fix/owner-qa-133-automation`. Latest published stable **v120.53**, v120.54 reserved, not authorized for publication. Owner tests only official published stable releases, never PR/Actions artifacts.

**Owner acceptance contract now applies to both Windows and Android Developer Editions:** same actual app UI/engine and ordinary real user login/account switching; independent installed local storage/session; select specific visible UI sections *including controls without IDs* and attach exact user-authored notes (edit, delete, locate, persistent scoped history); export automatic findings plus owner comments and exact section locator in TXT AI-repair prompt or JSON. Explicitly distinguish user-reported observations from automated evidence, and prompt before exporting potentially private comment wording. Cross-app requirement is permanent in `michels-lab/Michel-Software-Standards/standards/DEVELOPER_TWIN_AUDIT_STANDARD.md`.

**Windows changes in this PR:** batch-size edit no longer reset by polling; metrics wrapped; safe no-click retry journals original attempt history; an unvisited prefetched tab is not a completed review or an ambiguous clicked action; manual issue-opening uses the persistent robot Chrome profile after app restart; the Developer shortcut runs `--developer` with separate app-data/browser workspace and read-only diagnostic endpoints. Existing public Account OTP/password flow retained; production cloud mutations blocked while developer audit is active. Regression tests for no-click classification, annotated section persistence/export, read-only cloud gate and installer startup added. **Real Instagram account outcomes and owner Windows live session acceptance are unverified.**

**Android Developer implementation added in this block:** new Gradle `developer` build type with **`com.michelslab.igcleaner.developer`** identifier, separate name and package-local WebView/native session cache; native startup enters the same complete Workspace UI and exposes `AndroidBridge.isDeveloperMode()` only on that distinct APK. Original public native Account/OTP/password UI remains available; shared WebView Developer console activates without requiring a Windows robot capability; local read-only UI/DOM/runtime audit and TXT/JSON exports use the existing Android `AndroidBridge.saveBase64` + MediaStore Downloads. Developer web sync rejects production table writes; native bootstrap auto-sync is disabled in Developer and header Sync is guarded. A separate Android emulator CI workflow is added, with instrumentation to verify real Developer UI, native Account route, section note and restart persistence and actual exported JSON. **Do not describe this as live-device/production-provider verified until exact-SHA instrumentation passes.** Android normal app package, signing and release identities remain unchanged.

**Source regression caveat and repair:** modified section selector initially broke an offline mock expecting a panel ID; updated the mock for the actual selector. The selector now stores a precise CSS structural path for id-less controls under a stable ancestor, instead of silently reducing a comment to the entire page. Missing targets are flagged unresolved after an update. Android public About screenshot suite retains its native UI gate (new Developer-only test is skipped in ordinary debug flavor, test count adjusted).

**Open acceptance work:** exact-head Windows Setup/installed runtime, Desktop visual, Profile Counts, Android About and Android Developer emulator CI, real user account login on both platforms, real Instagram relation changes, production cloud sync isolation, and historical account-scoped batch reconciliation. [Issue #133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133) and [Android Developer #135](https://github.com/michels-lab/IG-Cleaner-Pro/issues/135) remain open. No source test or simulated browser fixture proves live Instagram Unfollow success. No release publication authorized.

## 2026-10-19 — Developer Edition annotations + normal sign-in (owner requirement; development candidate)

**Request:** all Michel's Lab Developer Editions must include the **same real end-user sign-in/switch-account flow** as the public app, plus an interactive tool to point to **specific screens/sections/controls** and save the owner's exact description. The section/locator and observation must survive restart and be included alongside automatic errors in JSON and AI-ready text exports. This is now a permanent cross-project rule in `michels-lab/Michel-Software-Standards/standards/DEVELOPER_TWIN_AUDIT_STANDARD.md`, reflected in global rules, master log, new-app checklist, and cross-project memory.

**Source implementation:** branch `fix/owner-qa-133-automation`; draft PR [#134](https://github.com/michels-lab/IG-Cleaner-Pro/pull/134). The installed Windows app adds an optional Start Menu **Developer Edition** shortcut (`--developer`) using the same app UI engine but separate Chrome workspace/HTML origin, process mutex and local audit scratch. Its **Sign in / Account** control opens the actual existing `page-sync` auth flow (no fake login or automatic cookie transfer). Owner's local annotations store a screen → section → control locator, comment, creation/update timestamps, scope by app login/Instagram workspace and edit/delete/locate functions. Audit includes local action-journal state and client DOM/runtime counts; TXT AI prompt and JSON export include the verbatim owner notes as **user-reported observations**. The developer loopback API blocks Instagram action and updater mutation endpoints; the source-only audit does not claim actual live Instagram outcomes. **Important:** the existing Supabase Account flow authenticates to the real service; it is not a fake sandbox. Production cloud-sync effects require explicit provider testing and further isolation review.

**Other issue #133 candidate changes:** a single scoped timing hydration replaces constant polling overwrites; normalized counters wrap; a proven pre-click error can advance to next target without erasing previous journal entries; issue/profile opening requests the action robot's persistent Chrome user-data-dir rather than the system default; UI distinguishes safe no-click technical recoveries from genuinely uncertain manual cases. Ambiguous potentially clicked actions are never automatically replayed.

**Validation:** tests added `tests/developer-annotations-contract.test.cjs` and `tests/test_developer_audit.py` and wired into CI/Windows workflow. Full exact-head runs, installed Windows developer launcher, real account login, Android developer parity and live Instagram actions are **NOT YET VERIFIED** as of this development log entry; don't claim a release until gates complete. Last published stable remains [v120.53](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.53), current candidate target reserved v120.54. User tests **only official published stable releases**; never request branch/PR/Actions previews.

**Next gates:** inspect exact-head tests and fix failures; verify original normal login/Android unchanged; runtime QA for actual Developer UI/notes/export and isolated user profiles; reconcile old issue #133 unresolved historical runs, stale session/counters, cloud state safety. Do not mark issue #133 closed or create release from this entry.

## 2026-10-19 — PENDIENTES ABIERTOS: QA real de InstaCleaner (sin cambios de código)

**Registro:** [GitHub Issue #133](https://github.com/michels-lab/IG-Cleaner-Pro/issues/133). El propietario pidió expresamente **"guarda todo en bitácoras de pendientes y limón"**: archivar los pendientes y **DETENER el desarrollo/release por ahora**. Esta entrada es de seguimiento, NO indica que los errores estén resueltos ni autoriza v120.54. Las capturas fueron suministradas en el chat, no se han publicado ni añadido datos personales/sesiones a GitHub.

**Evidencia reportada tras la publicación de v120.53 (la captura no muestra el número de versión instalado):**
1. **P1 — Batch size**: cambiar el tamaño termina regresando automáticamente a `40` en la UI; investigar persistencia y refrescos de estado, sin modificar en silencio una tanda activa.
2. **P1 — Bloqueo del robot**: estado `review` porque la sesión Instagram no pudo verificarse **antes de hacer clic**; quedan **8/10 pestañas `prefetched`** y el proceso no avanza a los siguientes perfiles. El robot debe registrar y reintentar lo seguro, continuar con otros perfiles elegibles cuando haya certeza de cero clics; suspender únicamente ante challenge, identidad contradictoria o acción de resultado ambiguo. La falla de la verificación automática no debe trasladar trabajo perfil por perfil al usuario.
3. **P1 — Chrome manual ≠ Chrome automático**: `Issue Review → Open profile` abre un navegador sin el login activo de Instagram. Debe enfocar/abrir usando **la misma sesión persistente autenticada** del robot, evitando reingreso y sin compartir secretos.
4. **P1 — Reauditoría automática de fallos anteriores**: en tandas previas aparecen cuentas como `Already attempted · inspect journal` y también estados `Already not following`. El usuario pide **que los fallos técnicos se vuelvan a comprobar automáticamente**, no una revisión manual uno por uno. `Attempted`, `opened`, `prefetched` y `robot error` **no equivalen a `Reviewed` ni a Unfollow confirmado**. Reintentar acciones solo donde el journal pruebe **que jamás hubo clic**; si un clic pudo efectuarse, permitir únicamente revalidación read-only para evitar duplicación. Conservar historial, decisiones, fechas y scope.
5. **P1 — Conteos/paneles inconsistentes o confusos**: `Queue 813, Ready 811, Already attempted 2`; `40 in batch, 0 verified, 2 issues, 38 untouched`; `Issue Review 1 pending reviews · 2 issues` mientras progreso muestra `Processed 0/0`. Distinguir claramente tanda actual vs historial vs aún no intentados; no inflar Reviewed o Confirmed.
6. **P2 — Legibilidad**: counters concatenados sin espacios (`Queue 813Ready 811Protected...`, `Processed 0/0Unfollows confirmed...`). Ajustar separación/responsividad sin rediseñar.

**Reglas que no cambian:** cuando se comprueba `Follow / Seguir / Follow Back / Seguir también` para el perfil exacto, registrar `already_not_following` (SIN clic) y avanzar; no repetir jamás Unfollow/Cancel inciertos; conservar protecciones, historial y exportaciones; la aprobación de `Reviewed` es del usuario y solo sobre evidencias verificadas. Michel **prueba únicamente instaladores del release oficial publicado**, jamás previews de GitHub Actions. **Estado:** pendientes registrados, no implementados, no probados, no publicados. Continuar solo después de nueva instrucción del usuario.

## 2026-10-19 — Verified official stable v120.53 published

- Michel tests only official published releases; no previews. After owner screenshot v120.52 (2/40, 0 confirmed), PR #130 corrected Run inadvertently switching to read-only recheck for unfinished batches. PR #131 aligned v120.53 version artifacts and release notes, while PR #132 adds **verified already-not-following automatic advance**: require exact target visible identity, Follow/Seguir or Follow Back/Seguir también, no Unfollow click, close safe tab, advance, distinct terminal journal status and separate progress count. Ambiguous actions are not retried.
- Every PR head passed five families: Windows integrated Setup/real offline Chromium fixtures, Android About rendered emulator UI, Desktop rendered Chromium UI, Profile Counts and general CI. Final governed release run [39299032190](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39299032190) SUCCESS from exact SHA `5dba9f140298a14194baa4f1d031bbb1b3935f7c`, including Windows native installer startup/upgrade/uninstall, signed original-production-identity APK, same-commit render proofs, SHA256SUMS and asset checks.
- **Official published stable** [v120.53](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.53), published 2026-10-19T18:09:22Z with `draft=false,prerelease=false` and nine verified assets, including `IG-Cleaner-Pro-Windows-Setup-v120.53.exe`, `IG-Cleaner-Pro-Android-v120.53.apk` and Desktop standalone HTML.
- Post-publication authorization consumed (`authorized=false,status=published`) and distribution policy updated to stable v120.53 with v120.54 reserved, not auto-authorized. Existing local journal/imported data must be preserved on Setup upgrade. **Actual live Instagram behavior and relationship changes still require Michel's post-release owner testing**; CI's offline Chromium fixtures do not prove actual Instagram Unfollow success. No CAPTCHA bypass or unsafe replay.

## 2026-10-19 — Owner requirement: auto-advance when profile is already not followed

- When the exact Instagram target profile is verifiably showing `Follow / Seguir` or `Follow Back / Seguir también`, it is **already not followed** by the selected signed-in owner. InstaCleaner must **make no Unfollow click, close that successfully classified tab and automatically continue to the next eligible account**. This includes former mutuals whose banner says "Follows you" while the actual relationship control shows Follow Back.
- Do not interpret sidebar recommendations, follower-count links, a blank/loading header, a wrong-account session or mismatched target URL as a known non-follow state. The exact-profile, signed-in-owner and uniquely scoped action control checks still apply. Require repeated visible readings during Instagram hydration; if ambiguous, retain existing fail-closed logic.
- Store distinct terminal outcome `already_not_following` instead of reporting an actual successful Unfollow. Count completed/no-action profiles separately from real Unfollow confirmations, exclude both terminal outcomes from next-batch replay, allow whole-batch explicit owner approval of verified non-follows and do not count them as Issue Review errors. Optional read-only recheck preserves no-click semantics.
- Chromium offline fixtures now cover English and Spanish initial Follow / Follow Back, delayed rendering, unrelated sidebar Follow decoys and the "Follows you" case. Python account-scoped history and Desktop approval-panel contracts validate that these profiles are terminal and their tabs are released without clicks.
- Work is additive to merged v120.53 candidate; **do not claim the successor public stable is published until the official release pipeline has passed and GitHub assets are verified**. Michel tests installed official stable releases only, never previews.

## 2026-10-19 — Prepare official stable v120.53 after post-release v120.52 action-mode regression

- Merged fix [PR #130](https://github.com/michels-lab/IG-Cleaner-Pro/pull/130) at `bc2fa492747c4029525b9cf3dd592eaf6a110779` after **five passing** exact-head workflow families: Windows Setup install/Chromium, Desktop, Android, Profile Counts and general CI.
- Functional source root: Run directed incomplete owner-unapproved batch to the read-only recheck API. Real owner screenshot: 2/40 processed, 0 verified, 2 issues, 38 untouched. Corrected to continue exact persisted batch in action mode for untouched and proven-zero-click targets, with explicit user approval before fresh account changes. Never retry ambiguous/clicked actions, and keep read-only verification opt-in. Source tests cover behavior.
- Candidate release metadata v120.53, original production Android identity, Desktop UI v120.53 and release notes. User tests only **official published GitHub stable release**, not previews or ZIPs. CI alone does not demonstrate Instagram unfollow success; owner will validate on official installer.
- Current official release remains v120.52 until governed v120.53 publishing completes and the full nine public assets/checksums are verified; do not claim premature publication. Distribution manifest nextRelease authority is v120.53.
- The owner's earlier instruction to finish and release, and not require preview testing again, is treated as a standing request for the immediate v120.52-regression hotfix; an independent guarded publication commit still requires exact candidate CI before activating it.

## 2026-10-19 — Owner live v120.52: opened Chrome profiles, zero verified actions (post-release defect)

- Screenshot from official installed v120.52: `Processed 2 / 40`, `Confirmed 0`, `Errors/review 2`, `Remaining 38`, pending **Is this batch OK?**. Owner reported profiles opened with no Unfollow. This screenshot alone does not prove which particular DOM selector failed or whether a relationship click happened; inspect full Issue Review messages for that distinction.
- **Source-confirmed functional bug:** Desktop `igcAutoStart()` treated ANY unapproved batch as a mandatory `igcAutoRecheckBatch()`, which calls `/api/actions/recheck-batch` with `review_only=True`. `recheck_action_readonly()` never clicks Unfollow or Cancel Request, including for the 38 never-attempted targets. This is why pressing Run could repeatedly open profiles without carrying out the remaining actions. The previous PR #128 intentionally enabled safe recheck but incorrectly made it the Run default.
- **Fix candidate:** `Run` uses the same persisted cohort and batch ID, requires an explicit owner action confirmation, and calls the normal relationship-changing action endpoint only for targets with NO earlier attempt. Every already attempted record (including proven no-click issues within this cohort) is kept and skipped during continuation; uncertain post-click records are never replayed. New read-only verification remains opt-in and visibly labeled **Verify previous actions (read-only)**.
- The robot can continue past a **proven no-click** `profile_load_timeout`: close only that safely unclicked tab, persist its issue, and advance to other untouched targets without requiring owner-by-owner profile opening. Ambiguous click tabs remain open and stop the job; challenge, identity mismatch and account safety gates remain fail-closed.
- **UI:** show whether running actual actions vs read-only checking, distinguish never-attempted from issues; disable approval while untouched targets remain; **Open only issue profiles** no longer opens 38 not-yet-checked profiles.
- **Owner acceptance contract:** Michel tests only the subsequently published official release, not an Action preview. Real Instagram relationship changes are NOT proven by synthetic Chromium tests. Do not publish until exact-source Windows Setup/Chromium, Desktop, Android and general CI pass and the owner authorizes the next governed stable release. Keep current stable v120.52 intact until then.

## 2026-10-19 — v120.52 stable officially published and verified

- Owner's explicit release-first acceptance rule remains binding: Michel tests the actual stable release only, never temporary Actions previews. Do not request a preview installation for acceptance.
- Candidate release PR #129 merged from exact head `a641b78f190f9cec47053aeab0d52f518a167dc3`; all five workflow families SUCCESS (Windows installed Setup/Chromium, general CI, Profile Counts, Desktop visual, Android emulator visual).
- Authorized via isolated main commit `4db21aaf634d43062e191ae6b9408d86c690f05e`. Governed publication run [39254170073](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39254170073) SUCCESS: rendered UI evidence, Windows Setup install/launch/uninstall, original stable signing Android APK, integrated package and SHA-256 checksums.
- Official GitHub stable [v120.52](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.52), published `2026-10-19T12:48:35Z`, `draft=false`, `prerelease=false`, **nine real assets**, including `IG-Cleaner-Pro-Windows-Setup-v120.52.exe`, `IG-Cleaner-Pro-Android-v120.52.apk`, Desktop HTML/ZIP, optional portable robot ZIP and SHA256SUMS. Release identity verified from GitHub API.
- Public release includes PR #127 ten actually prepared tabs and safer Following verification, PR #128 explicit owner-approved automatic batch Reviewed state and read-only reruns of unapproved cohorts, with only exception profiles opened as needed. Never replay uncertain relationship-changing clicks or erase old journals.
- Release-request authorization consumed (`authorized=false,status=published`); distribution manifest reconciled to current stable v120.52 and next reserved v120.53. No next release is authorized.
- **Still pending owner testing against live Instagram on official installed v120.52.** Offline Chromium does not prove real-world successful Unfollow/Cancel Request. Keep open owner-reported account/session differences as potential follow-up; stop on challenges. No Authenticode certificate was used for Windows Setup.

## 2026-10-19 — v120.52 release preparation and owner testing contract

- **Permanent owner-acceptance rule:** Michel tests the actual official published stable release, never temporary GitHub Actions previews, candidate ZIPs or unmerged artifacts. Complete automated safety, installed Windows, real offline Chromium, Android/desktop UI, signing and asset-integrity checks before publication, then provide the official stable release. Do not use owner manual preview validation as a release gate or claim real Instagram acceptance before post-release feedback.
- Owner explicitly requested completing current InstaCleaner changes and publishing v120.52. PR #127 (ten prepared Chrome tabs, safe Following detection, read-only refresh) and #128 (persistent whole-batch Reviewed approval, automatic read-only recheck when unapproved, exceptions-only tabs) are already merged on main.
- Retain no-repeat safeguards for potentially clicked actions, exact Instagram workspace scope, protected accounts, original local journal and imported data. Stable v120.51 remains published until v120.52 is verified as a normal stable release with all nine assets.
- Official release requires separately authorized release-request commit, exact-source CI, Windows Setup install/upgrade, signed original-production Android, Desktop/Android visuals and checksums; the owner tests *after* that release.

## 2026-10-18 — Owner requested explicit automatic-batch Reviewed confirmation

- Owner clarified: automatic Unfollow/Cancel/Followback audits must **not** count as manually `Reviewed` merely because Chrome visited a profile or the action returned `ok`. Unlike manual Focus, the automatic robot should do all ordinary work itself and then ask **"Is this batch OK?"** once for the whole batch. Only unusual/uncertain profiles can be opened together for targeted inspection. If not approved, the same batch remains pending and may be rechecked automatically, not one-by-one by the owner.
- Candidate `feat/automation-batch-approval-20261018`: additive owner/account/task-scoped on-disk batch review ledger (separate from immutable action attempts), pending across app restarts, exact-batch ID and explicit approval, rejection of fresh action batches while earlier batch is awaiting approval. The approval confirms only rows backed by successful `ok` evidence; ambiguous/not-loaded profiles remain in Issue Review, never silently marked reviewed.
- Safe `recheck-batch`: same saved cohort loaded in visible Chrome and checked read-only. Does not issue any Unfollow/Cancel Request clicks (even if a previous result was ambiguous) or rewrite the authoritative action journal. The owner can initiate another automatic checking pass; the app can open **only exception accounts**, max 10, if human attention is required. Action-session security and pacing remain.
- UI marks reviewed data for verified results only *after* the backend persists owner approval. Windows bridge endpoints require the existing local session token. Pending approval and confirmed click histories must not be conflated. Existing journals are preserved; historical batches with no saved batch identifier are not retroactively assigned to an invented cohort.
- No version bump/release authorized; stable remains v120.51 pending exact-head CI and real Instagram acceptance.

## 2026-10-18 — Owner live v120.51 failure: three tabs, control missed, ambiguous post-click result

- Screenshot of v120.51 Issue Review: @jdrd.avid has `Final state is ambiguous`, **possibly clicked** and therefore must not be automatically repeated. @isaac_nahuat has `profile_load_timeout` with `main=yes, exact username=yes, named interactive controls=0, eligible controls=0`, **no click**. A third issue row is visible. This is actual owner live evidence, not a mock success.
- Root cause of "10 tabs": v120.51 only kept up to ten *slots* but typically prepared **one** next page. On a review/timeout stop, only 2-3 pages were visited. Corrective branch `fix/ig-robot-ten-prefill-following-20261018` now allocates up to ten real target tabs and navigates each with durable visit journaling and owner-configured pacing **before** attempting relationship changes. Explicit approved batch size, exclusions, existing protected/attempted journal and security checks still apply. Fewer than ten eligible selected targets or security stops can still mean fewer than ten loaded pages.
- Enhanced read-only exact-target Following detection for uniquely located visual `cursor:pointer` controls with exact visible text and target username, excluding Following count links, suggested/sidebar controls and ambiguous duplicates. Never guess a click target without exact evidence.
- On a potentially clicked Unfollow still showing ambiguous relationship state, perform **one read-only target refresh** then verify Follow/Follow Back; never re-click, never infer success without verified final state. Keep uncertain tabs and journals.
- Added offline real-Chromium regression fixtures for cursor-pointer control, counter-link exclusion, ambiguous duplicates and delayed post-click UI refresh. Real owner acceptance still pending.
- This is development work. Official stable remains v120.51. **Do not publish v120.52 without a new explicit owner release instruction** and exact-commit QA.

## 2026-10-18 — Official v120.51 stable release published (real Instagram acceptance still pending)

- User explicitly requested `TERMINA TODO Y DALE RELEASE` in the InstaCleaner continuation. PR [#126](https://github.com/michels-lab/IG-Cleaner-Pro/pull/126) merged after all five exact-head QA families passed. The `main` merge commit `1b566b76dd16e34375bbb265531ee7c4f3fe49f3` also passed Desktop, Android, general CI and the installed Windows/Chromium integration tests.
- Authorizing request SHA `f4218e33cc5562c49227b45da23dca9715582a87`; guarded official workflow [39114910174](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39114910174) **SUCCESS**: automated installed Windows Setup launch/upgrade/uninstall evidence, offline real Chromium action tests, same-SHA Desktop/Android rendered evidence, stable original-production-signer Android APK, checksums and public asset verification.
- Normal GitHub stable [v120.51](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.51) published **2026-10-18T09:25:11Z**, `prerelease=false`; nine assets checked including `IG-Cleaner-Pro-Windows-Setup-v120.51.exe`, `IG-Cleaner-Pro-Android-v120.51.apk`, Desktop standalone HTML/ZIP and `SHA256SUMS.txt`.
- Scope: ten-tab visible Chrome workflow, bounded and live-reported wait for Following/Requested controls, owner-verified sequential Unfollow/Cancel actions with no uncertain replays, and one read-only next-profile warmup *only when visit pacing permits*. A stale same-URL profile is reloaded unless specifically confirmed as preloaded; outcome journal is persisted before closing confirmed tabs.
- Post-release safeguard: release authorization reset to `authorized=false,status=published`; distribution manifest reconciled to stable v120.51 and next reserved v120.52, no automatic follow-up publication.
- **Not physically accepted on owner's machine/Instagram:** no real unfollow, pending cancellation or challenge outcome confirmed by CI. User must install official v120.51 Windows Setup, keep local data intact, run a small explicitly approved test batch and inspect final Follow/Follow Back plus Issue Review. Do not say owner has installed the release. Android Play Store publication and third-party email template configuration remain separate provider tasks.

## 2026-10-18 — Prepare v120.51: paced read-only prefetch with ten-tab workflow

- User explicitly ordered finishing InstaCleaner and publishing the next release. Version source follows distribution manifest `nextRelease=v120.51`; Android versionCode 12051/versionName 120.51 and Desktop UI v120.51 are synchronized, retaining original package and production signing certificate.
- Action robot can **preload one next eligible target in a second Chrome tab while the current target is waiting for its relationship control/menu**, provided the owner-configured visit window/delay and mandatory batch rest permit the read-only navigation. Existing ten-tab cap is preserved. Changing an Instagram relationship still occurs **strictly one at a time**, with separate ownership proof, protected list and post-click Follow verification; no silent skips or replay of uncertain clicks.
- A speculative visit is written to the persistent pacing ledger *before* navigation; finalization can target the correct visit timestamp when another tab was opened concurrently. Preloaded profile is reused, never fetched twice before its turn; any preload/navigation failure is left for normal visible readiness review, not treated as a successful action.
- Added Chromium and Python tests for a preloaded exact profile, ten-tab no-eviction, and indexed visit completions. This is read-only overlapping **where cooldown allows**, not ten simultaneous Instagram page requests. The current visit intervals remain in effect.
- Acceptance still pending: real signed-in owner Chrome test that Following is found and a real Unfollow/Cancel Request has changed to Follow/Follow Back. Automated fixture QA can validate safety but not live Instagram.
- Release publication must use the governed v120.51 workflow and pass exact-head Desktop/Android visuals, installed Windows Setup, original Android signing certificate, hash/assets and release verification. Do not claim installation on owner's PC.

## 2026-10-18 — Development: 10 Chrome tabs and visible Instagram readiness confirmation

- Owner superseded previous 5-tab preference: use **10 Chrome tabs** for Instagram action review, preserving one sequential relationship-changing click at a time and keeping unresolved tabs available for inspection. Updates MAX_ACTION_TABS, UI visible 0/10, and ten-tab safety tests.
- Owner observed that a missing Following button can be a loading race, not proof of absence. The action worker now reports loading_profile or waiting_relationship_control with profile handle plus elapsed/max seconds to the live Automations UI, and waits up to 20 s for visible target layout and the Following/Requested control. Following menu also waits read-only up to 20 s; no repeated clicks.
- After a pre-click rendering/control timeout, mark a distinct profile_load_timeout issue, **stop instead of skipping silently**, keep the tab open and journal that no click occurred. Known no-click timeouts may be reconsidered only in a newly approved batch; potentially clicked outcomes are never auto-retried. No change to user data or export privacy.
- Chromium regressions cover a delayed profile header, a never-loading profile, a never-rendered Following button, wait-stage updates and ten-tab slot protections. Exact-head CI and physical owner Chrome acceptance required. Stable release remains v120.50; no release authorization was granted.

## 2026-10-18 — Development: safe Instagram action readiness and five-tab workflow

- User screenshot of the installed v120.50 robot reports both a post-click owner-session verification failure and a missing Following control (no action clicked). Cause may involve delayed DOM hydration, but a timing problem has not been proven from the screenshot.
- Development branch `fix/instagram-action-readiness-20261018` implements bounded read-only waits for the target relationship control and open menu, and retries *verification reads* after post-click transient owner-state failure. No second relationship-changing click is issued.
- Per user's revised preference, Windows action robot supports up to **five distinct visible target tabs** within the same session, sequential owner-approved relationship actions, per-tab outcome tracking, and closes only confirmed `ok` actions or explicit pre-click skips. Unknown/possibly-clicked records retain a visible tab for manual inspection rather than being reused or auto-retried. When all five tabs are unresolved, stop and prompt review.
- Journal writes happen before closing verified tabs, preserving crash/no-replay semantics. Automations displays open review tabs and warns that Pause closes Chrome. No CAPTCHA bypass, no private Instagram API, no raw export upload, no release/version bump.
- Status: candidate only, exact-head GitHub validation and real Windows/Instagram physical acceptance still required; stable stays v120.50.

## 2026-10-18 — Verified stable v120.50 published (real Instagram acceptance pending)

- Normal public GitHub [v120.50](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.50) published 2026-10-18T07:08:16Z, built from exact SHA `e0a95a8c192642c175a1b080212c7ddd5a4f0655`; governed run [39106161831](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39106161831) **success**. Nine assets confirmed, including Windows Setup, Android production APK, Desktop HTML/ZIP and SHA256SUMS.txt.
- Independent exact-commit release checks passed: token-guarded owner approval, installed Windows Setup validation, real offline Chromium action selector safety, Desktop/Android screenshots, original Android production signing certificate, all asset names and hashes. The real user's Instagram account was **not** touched by CI.
- Scope: bounded non-semantic visible handle + unique Following/Siguiendo control detection in profile main, layout category diagnostics when no click is possible, safe new-batch retry of known zero-click issues, improved wrapping of Issue Review details.
- Post-release administrative safeguard: release request returned to `authorized=false,status=published`; distribution manifest now records stable v120.50, next v120.51; README and handoff updated. No automatic future release authorization.
- Still open: real owner Windows/Chrome test that the correct Following menu opens and account reliably changes to Follow/Follow Back; if it fails the new diagnostic counts must be captured for deeper DOM-specific remediation. No blind clicks, no challenge bypass and no journal reset.

## 2026-10-18 — Prepare v120.50: second physical Following failure and read-only DOM diagnostics

- Screenshots after v120.49 still showed visible Instagram Following controls yet `missing_profile_info` and no clicks. PR #122 implemented a bounded real-Chrome read-only layout probe requiring exact visible target username (including span/div) and one nearby interactive control (button, role=button, tabindex=0), with blockers for suggestions/links/duplicates.
- Issue Review now displays safe control-count diagnostics for future investigation and wraps long messages within the viewport. Known no-click journal entries remain retryable in a new explicitly approved batch; no riskier prior click is replayed.
- PR #122 merged as `62ba64a47954` after **five exact-head passing workflows**, including real offline Chromium locator simulations, Windows Setup installation, Desktop/Android UI and profile-count tests.
- This branch prepares v120.50 (Android versionCode 12050, versionName 120.50, displayed Desktop UI v120.50), retaining the original signing certificate and package identity. No new release may publish until separate owner-authorized governed exact-commit QA passes. Real owner's Instagram unfollow success remains an open acceptance criterion.

## 2026-10-18 — v120.50 dev: actual Following visible, v120.49 still misses Instagram control

- New real owner screenshots from installed v120.49: multiple `missing_profile_info` / "Instagram control not found; no action clicked" after visiting actual profiles which visibly display the Following dropdown. This invalidates the assumption that v120.49's heading-based fallback resolved the real-world UI. No account-changing clicks are confirmed.
- Source root cause: `_profile_relationship_control()` only searches a semantic `<header>` or a `<main>` with a visible exact `h1/h2/h3` username. Instagram can show the exact handle in `span/div`; its relationship action may be a `tabindex=0` clickable div instead of a semantic role/button, or show icons alongside its caption. Those variants are not covered by the v120.49 fixture.
- Added a bounded, **read-only** profile-hero survey on the target page: require exact URL, visible target username in the top profile area (including span/div), one nearby visible clickable `button`/`role=button`/`tabindex=0` matching Following/Siguiendo, and no competing same-name candidates. Never click mere text, a following counter/link, suggestions, hidden/other profile controls or ambiguous duplicates. Owner-identity verification, protected set and actual post-click Follow verification remain in force.
- When no unique safe control exists, Issue Review now includes **non-sensitive category counters** (`main` present, exact username found, named interactive control count). No usernames from nearby suggestions, profile content, cookies, DOM dumps, tokens or screenshots are retained by this diagnostic. The message still states nothing was clicked.
- The explicit `missing_profile_info` journal results with appended safe layout diagnostics remain retryable in a **new owner-approved batch**. Ambiguous post-click outcomes are never automatically repeated; no journal reset.
- Regression tests use real local Chromium for span username / role button / tabindex div / Spanish following / unrelated aside / false links / ambiguous duplicates / non-click diagnosis, and Python journal history compatibility.
- **Development only:** v120.49 remains the published version until required CI and a separately authorized v120.50 stable release. CI mocks cannot confirm Instagram's live DOM and owner acceptance is still required.

## 2026-10-17 — v120.49 published: Unfollow Following detector (no-click retry hotfix)

- GitHub stable [v120.49](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.49) published at 2026-10-18T01:25:15Z (October 17, Saltillo local time), source SHA `a6d4583df3cc75ae814b0619c291eac29ed18bff` and owner-authorized governed workflow [39086045263](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39086045263) **success**. Nine expected assets confirmed: Windows Setup, ZIP, Android production-signed APK, standalone HTML and ZIP, SHA256SUMS and metadata/logo.
- Release gates passed: Android source/signed certificate, rendered actual Android/Desktop screenshots, Windows installed Setup and isolated Chrome DOM safety tests, package checksums and published asset verification. Live Instagram unfollow on the owner's profile **not yet physically accepted**. Do not claim the user's screenshot target was unfollowed.
- Post-publication safeguard: release authorization deactivated (`authorized=false`, `status=published`), stable manifest advanced to `v120.49` and next `v120.50` reserved; no automatic publishing of v120.50 is authorized.
- Owner should install Windows Setup v120.49 using Updates or the official Setup (no prior uninstall or journal reset), then start a **small newly approved Not Following Back batch**. Exact legacy `missing_profile_info` pre-click records are eligible again. Inspect final profile state and Issue Review. Still ambiguous post-click entries remain excluded from automatic repetition.
- Remaining follow-up: actual owner's Chrome/Instagram acceptance, confirm follow menu selector and post-click Follow/Follow Back, observe challenge stop and owner-identity checks, verify update preservation and cross-device data where relevant.

## 2026-10-17 — v120.49 candidate for reported Unfollow bug

- Owner supplied a real v120.48 screenshot where three Not Following Back records incorrectly show `Insufficient profile evidence; nothing clicked`, followed by a browser screenshot of the target profile with **Following** visible. This is an active post-release defect, not a successful unfollow.
- Root-cause and fix developed in PR #120: conservative profile-scoped Following/Siguiendo detection including role=button and dropdown caret, no-click-only legacy journal retry, fresh backend history precedence, and explanatory Issue Review. Preserves no-repeat protections for potentially clicked actions.
- PR #120 exact-head CI: Profile Counts, Desktop rendered UI, Android emulator, general CI and integrated Windows app preview/Setup passed before merge into main `5c12723d`; offline Chromium tests do not prove live Instagram.
- This separate preparation branch advances production Android Gradle metadata, signed version manifest and Desktop visible version from v120.48 to v120.49 without altering the certificate. **Stable remains v120.48 until independent governed publication verifies exact commit QA, Windows installed Setup, signed Android APK and SHA-256.**
- User's earlier continuation instruction included publishing the next working installer; actual owner device and Instagram relationship-changing acceptance remains pending and must be reported separately, never invented.

## 2026-10-17 — v120.49 development: live-owner Unfollow misses visible Instagram Following controls

- User's **actual Windows v120.48 Issue Review screenshot** shows three "Not Following Back" profiles with `missing_profile_info`, message "The profile does not show the state required for this action." and zero relationship-changing clicks. User separately showed the Instagram profile itself visibly has **Following**. This establishes a detection failure, not proof the person was unfollowed or that the Instagram session failed.
- Root-cause source audit: `perform_visible_action()` searched only a semantic `<header>` for an exact accessible `button`; Instagram layouts can put its Following/Siguiendo action as `div[role=button]` in a top-level profile main area or add a decorative caret to its accessible name. New locator first checks the verified target header, then only checks `main` when the exact target username appears as a visible heading. No bare Following text, Following counts/links, foreign profile URLs, or ambiguous duplicate controls are acted on.
- The known `missing_profile_info` result was stored permanently as attempted despite being a proven **pre-click** result. Added `_preclick_no_action()` allowing exact known pre-click journal records from v120.48 (and the new explicit message) to be retried **only in a new owner-approved batch**. Unknown review/error and ambiguous post-click outcomes remain excluded and cannot be replayed; owner/account/task journal separation and no duplicate clicks preserved.
- Desktop `igcAutoStart()` now plans from a mandatory fresh scoped Windows disk-journal history rather than unioning stale browser `actionState` / localStorage entries; Issue Review explains that only no-click outcomes are retryable after an update.
- Offline regression coverage: new role=button Following/Siguiendo caret in main without semantic header, successful confirmed post-click Follow state, count/link and incorrect heading no-click, duplicate controls refuse click, v120.48 legacy journal recovery vs uncertain-action quarantine and stale localStorage exclusion. **These simulate Instagram DOM; owner live Chrome acceptance still required.**
- **Status:** development branch, no new stable release published. Stable GitHub v120.48 remains unchanged; v120.49 candidate will require owner authorization, complete exact-head QA and independent release checks.

## 2026-10-17 — v120.48 officially released and authorization deactivated

- Owner-authorized normal stable [v120.48](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.48) published at 2026-10-18 00:27:53 UTC, 2026-10-17 in Saltillo. GitHub governed run [39082472684](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39082472684) **SUCCESS**; exact publication source SHA `19680119c0e0a1c5d5bdfb954793c355849f0bdb`.
- Full official assets verified: Windows native Setup.exe + checksum, optional integrated Windows robot ZIP, standalone Desktop HTML and ZIP, original logo/privacy files, SHA256SUMS.txt and production-signed Android APK with the original app signing identity.
- Independent release gates passed: authenticated authorization, eight real Desktop screenshot surfaces, installed Android Home/About screenshots, Windows Setup wizard/build/install/start/upgrade/uninstall and release asset/integrity tests. The user's **real Instagram sign-in and action outcomes, actual local Windows update and Samsung cross-account state** remain unverified.
- Release request marked `authorized=false,status=published` with immutable publication run, SHA and timestamp. Distribution manifest now records stable `v120.48` and reserves `v120.49`; no later release authorized.
- Functional changes: sequential Pending/ZIP reimport and cold-start action-journal safety, one read-only pending-cancel verification without duplicate click, recoverable manual Focus previews and targeted English UI strings. Remaining dynamic Spanish text and real-session acceptance are tracked separately.

## 2026-10-17 — Preparing governed v120.48 stable release, explicit owner instruction

- Owner instructed: continue InstaCleaner pending development tasks and **publish a release when the work is finished**. Scope of this candidate: PR #113 (read-only Cancel Pending recheck), sequential Pending/Focus import recovery commit `5c7aed9`, PR #117 cold-start action-journal safety and PR #118 static English UI labels. Do not claim all outstanding physical/browser acceptance issues are complete.
- PR #118 was merged to main as `5e7cedcd` after its five exact-head CI families completed successfully. PR #117 is already merged as `c9ac3ff7`.
- Pre-release branch increments Android Gradle release versionCode/name and `release/android-signing.json` from 12047 to 12048 without changing the certificate fingerprint or keystore location. Desktop-visible UI and <title> now show v120.48, and release notes document fixes and known real-device limitations.
- Governed Windows publishing workflow now explicitly runs the cold-start history guard in addition to Pending second/third batch, reimport and no-repeated-click checks.
- Next: merge only after required CI tests; create a separate **authorized v120.48 stable request** on main and let `.github/workflows/release.yml` independently validate exact-commit screenshots, Windows Setup build/install/start/upgrade/uninstall, production Android signature and published SHA256 checksums. After verified GitHub Release, deactivate authorization and advance manifest stable/next versions. No Instagram CAPTCHA bypass or credentials handled.

## 2026-10-15 — English UI follow-up: Pending, Mutuals and non-mutual Followers static labels (v120.48 development)

- Found owner-visible mixed-language labels in Pending Lab, Mutuals and Followers: paused/expired pause filters, age/risk options, action headers, import prompts, detected approvals, counts, navigation and refresh buttons.
- Replaced 42 static visible labels with English text while preserving their exact `value` codes, JS state names, DOM hooks, imported Instagram data and the accepted layout/assets. No Follow, Unfollow or Cancel behavior changed.
- Extended the existing English UI source contract with assertions for the new labels and a scoped regression list of obsolete static Spanish labels. Broader dynamically generated JS and real native Android UI still require separate acceptance under #86.
- **Status:** development only; exact-head CI/Chromium/Android/Windows gates required before merge. Published v120.47 binaries remain unchanged; no release authorization was requested.

## 2026-10-15 — v120.48 development: cold-start Pending history integrity before next action batch

- Follow-up source audit found a remaining starvation/safety case after the sequential-batch fix: Desktop `igcAutoStart()` called `igcAutoPoll()` first, but that poll can silently skip while busy or catch and swallow a Windows connection error. Also, after a fresh Windows process launch, `ActionRobot.snapshot()` has no current task until an action is started, so it cannot expose persisted attempts for an idle task. Selecting the first N based on this stale/empty state can repeat earlier targets or get rejected only once the backend starts.
- Added `ActionRobot.attempted_history(owner,account,task)`: read-only retrieval of the durable journal for the exact selected account/task even before a worker starts. Unknown or potentially clicked states remain blocked from automatic replay; provable pre-click identity failures remain eligible. No Instagram access or relationship-changing actions occur during the history check.
- Added token-protected local `/api/actions/history` and changed `igcAutoStart()` to **require** a successful scoped history read before selecting or confirming the next action batch. Connection failure, malformed history, wrong owner or task changes stop without sending an action start request; no stale in-memory fallback.
- Regression coverage: cold restart with 60 prior attempts and no local client cache, backend owner/task isolation, no-click retry, malformed/scope-mismatched history and history read failure. CI now includes `tests/automations-cold-start.test.cjs` alongside existing later-batch and offline Python tests.
- Documentation: README and Profile Counts guidance now correctly identify published stable v120.47, native Windows Setup, and unpublished v120.48 changes. No version tags or release authorization changed.
- **Status:** development branch, exact-head CI and owner real Chrome acceptance must be verified separately before merging or publishing. Do not claim live Instagram success from fixtures.

## 2026-10-15 — v120.48 development: Pending Requests second/third batch recovery and unverified cancellation checks

- Owner observed that Pending Requests in Automations stopped opening profiles after the second batch, particularly after importing newer Instagram exports, and Instagram cancellations were recorded as unconfirmed although the profile action appeared to occur.
- Root causes in source: Automations selected the *first* N imported usernames every time, excluding only temporary skips/protections but **not any prior ActionRobot journal**; the backend previously skipped already-processed targets, so later batches could be repeatedly empty. The Automations rows UI rendered only the first 300 profiles without pagination. Separately, frozen Focus previews became stale on new imports and refused to open until manually regenerated. Chrome may also block repeated bulk popup openings without detectable confirmation.
- Backend: ActionRobot snapshot exposes per-owner/account/task *all persisted attempted usernames* (not just most recent batch), preserves replay exceptions for provable no-click identity failures, and rejects entirely previously attempted batches with a clear message. Suspect/ambiguous post-click actions are never automatically retried.
- Frontend: Automations now excludes all previously attempted usernames from subsequent action batches, persists scoped historical exclusions, refreshes the local robot journal before selecting the next batch, adds pagination over the entire imported action queue (100 rows/page, no overall import size cap), provides explicit **Open next Pending review batch** (read-only Focus) and clarifies **Clear skips** does not clear historical records.
- Pending Focus: when a previously frozen preview is stale because an export changed, regenerate an *explicit reviewable preview* from current data instead of trapping the user; user must click **Open these profiles** separately before new usernames open. Added **Recover current batch** in Pending Lab. Focus review modal displays a direct **Open** link for every member in case Chrome blocks automatic tabs, and no longer claims all tabs actually opened or marks rows reviewed based on popup requests.
- Pending cancellation: after an uncertain click, a one-time **read-only profile reload** may verify a visible Follow button. A continued Requested/Following state, account verification interruption or navigation mismatch is explicitly recorded for manual review, never replayed. New anomaly code `pending_cancel_unverified` has clear owner-facing explanation.
- Tests: Chromium mocked DOM checks for delayed confirmation and no duplicate clicks; offline Node VM third-batch, fresh-import and Focus stale preview tests; Python journal tests; the governed Windows Setup release pipeline and normal CI now explicitly gate all new regressions.
- This is unreleased **v120.48 development**. Published stable **v120.47** remains intact; physical owner's Instagram session and browser popup permissions not exercised. Do not publish without separate owner instruction.

## 2026-10-15 — Pending Requests cancellation: delayed Instagram UI verification (v120.48 development)

- User reported Cancel Pending Requests executed the request withdrawal but Insta Cleaner could not confirm it. The existing implementation checked the target header only in the same possibly stale browser page. A `review` result was journaled and already prevented unsafe automatic replay; however it did not use a fresh read-only profile view to resolve delayed UI state.
- Fixed `tools/profile_actions.py`: after a previously clicked Cancel Request yields inconclusive header state, navigate once to the **same exact target profile** using the current verified Chrome session, recheck owner and visible Follow/Follow Back state, and only then record `ok` when explicitly proven. A redirect, Requested/Following button, challenge, wrong owner, missing button or network failure never counts as success and never issues a second relationship-changing click. Stop the batch for owner review if uncertain; preserve journal and retry restrictions.
- Added distinct issue code `pending_cancel_unverified` and an English-only **Cancellation not confirmed** filter in Automations review table, with clear instruction to open the profile and avoid re-running cancellation automatically.
- Added offline real Chromium regression tests: stale Requested changing to Follow after read-only refresh, still Requested, Following not being falsely treated as cancel, redirect to login, and no duplicate action click. No live Instagram session acceptance claimed.
- **Post-v120.47 release CI fix:** Windows PR preview source still carries the current published Android/EXE version `120.47` while the manifest reserves `nextRelease=v120.48`. The preview now opts in to `-AllowCurrentStablePreview` so an unreleased PR can install/test its actual current-version QA binary. The official governed release workflow has **no such switch** and continues to require a strictly authorized `nextRelease`. A source contract enforces that distinction; no version/tag was changed.
- No existing v120.47 release files, Android package, account data or unrelated robots modified. This is source-only v120.48 development, requiring its own explicit future release authorization.

## 2026-10-15 — Stable v120.47 published and release authority deactivated

- **Published:** [Instagram Cleaner Pro v120.47](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.47) at 2026-10-15 22:01:27 UTC, governed Actions run `38813431832`, exact published source commit `9d252f70c40145602bb7ad44ef74ffbf26bc5181`. GitHub confirmed stable release (`draft=false`, `prerelease=false`) with 9 assets including SHA256SUMS.txt.
- **Normal Windows artifact:** `IG-Cleaner-Pro-Windows-Setup-v120.47.exe` (50,664,616 bytes), installer with integrated Desktop/robots, verified native updater, optional shortcuts and complete license; optional legacy portable integrated ZIP retained.
- **Other assets:** standalone `IG-Cleaner-Pro-Desktop-v120.47.html`, companion Desktop ZIP, production-signed `IG-Cleaner-Pro-Android-v120.47.apk`, Setup-specific and general SHA-256 checksums, official logo and privacy notice.
- **Release gates:** exact commit real Android Home/About emulator evidence and Desktop Home/About/Automations screenshots passed, and same-commit Windows Setup build/install/start/upgrade/uninstall passed. Signed Android release keystore continuity and uploaded assets/checksums verified by publishing job. Earlier attempt `38812640714` correctly blocked on stale visual verifier expecting six screenshots; corrected verifier to require all **eight** genuine screenshot surfaces and reran official release with full gates. No safety gate was bypassed.
- **Post-publish safety:** `.michelslab/release-request.json` reset to `authorized=false,status=published` with immutable run/commit evidence; manifest stable advanced to `v120.47`, next candidate reserved `v120.48`. The current developer source Android version remains v120.47 until next-feature work intentionally bumps it. Future releases still need a new explicit owner authorization.
- **Pending acceptance:** owner physical Windows app, updater walkthrough, actual Instagram signed-in behavior, and Android installation/device data checks remain unverified. Authenticode signing is not configured; do not claim Windows certified publisher identity or real live Instagram success.

## 2026-10-15 — Native Windows updater and verified manual Setup candidate (v120.47 development; no release)

- Implemented a Windows-only update manager for installed Insta Cleaner Pro with anonymous stable GitHub Releases metadata and SHA256SUMS verification. Checks availability automatically in the native app and on explicit **Updates → Check for updates**. Download and Setup launch are separately user-approved; no token embedded, no manual cookie transfer, no Instagram automation touched.
- UI: added an Updates action beside the persistent **About** button in fixed Desktop header, shown **only** with the native authenticated local bridge; standalone `file://` HTML and Android never show the Windows feature. Real dialogs show current/latest, availability, progress, release notes as safe text, cancellation and Run Setup confirmation. No auto-install success claim or visual redesign.
- Backend: `tools/windows_updater.py` validates stable version/official URLs, enforces asset size and exact SHA-256, streams with cancellation to a temporary file, atomically commits verified Setup, rehashes before launch and backs up existing app HTML + robot result journals as a local ZIP. Browser profiles and cookies are retained in place, never copied into the restore point; installer continues to preserve data. Publisher Authenticode remains unconfigured, and this channel is explicitly SHA-256 verification, not code signing.
- Runtime: Windows PyInstaller executable bundles its actual `release/android-signing.json` version to avoid release/current drift; native startup checks feed asynchronously without contacting Instagram, and token-protected loopback exposes status, check, download, cancel and explicit confirmed install.
- Validation requirements: `tests/test_windows_updater.py` (offline stable feed/certificate limitations, bad redirect and digest, opt-in check/download, cancellation, backup and auth token), `tests/windows-updater-ui.test.cjs` (buttons, actual JS, no auto-installs and standalone isolation). New gates in Windows preview/CI/governed publisher. Exact candidate Windows install/launch and rendered Desktop/Android remain subject to CI; owner's physical Windows/real update remains pending.
- Do not bump versions or publish v120.47 on a merge; the official stable remains v120.46 until separately authorized. No fixed follower analysis limit, no robots relocated from Automations.

## 2026-10-15 — Windows Profile Counts second audit and durable historical sync (v120.47, development)

- Main already had dated per-profile history, timeline comparisons and CSV exports under Automations; do **not** blindly merge old conflicting PR #106. This change fills the remaining Windows robot gap (#107) instead.
- Added `tools/profile_counts_audit.py`: bounded-per-request but unbounded total workspace queue, never-successful first and oldest successful thereafter, owner/account-scoped persistent `.reaudit.json` cycle with frozen order and attempt-completion journal. A paused or app-restarted unfinished cycle resumes by explicit owner start/resume action; a completed cycle generates a new oldest-first order. Challenge/login blocks stop rather than auto-proceed.
- Windows backend creates an append-only `.dated.csv` per account, seeds pre-upgrade latest measurements idempotently, records every new verified successful count and **never replaces a prior successful latest value with a later unavailable/error**. Each successful observation is fsynced before the cycle completion journal is written. A local capability-token-protected, 2,000-row-max-per-request paginated history endpoint supplies dated rows without imposing an overall analysis threshold.
- In the existing **Automations → Profile Counts** section added explicit **Start oldest-first re-audit** and **Sync Windows dated history**, retaining the installed Chrome Companion's own re-audit history, existing results and optional imports. UI shows per-cycle percentage, not misleading cumulative first-pass completion, checks active owner+Instagram workspace during paginated sync and preserves last valid counts against newer failed imported/robot results. No robot moved into Insights, no Instagram relationship-changing actions added.
- Added offline Python tests for real Collector start/resume/restart, history migration/deduplication, account isolation and pagination, and Node Desktop harness assertions for buttons, status, import/sync. Wired relevant tests into normal CI, Windows Setup preview and governed release CI; exact PR/current main CI results must be verified before integration.
- Owner's regular Chrome may still require explicit user-operated Chrome Companion; separate Playwright Chrome CAPTCHA loops are **not** bypassed. No official v120.47 release requested or published.

## 2026-10-15 — Reconcile new Windows installer against master governance audit

- Exact merged installable Windows Setup candidate passed all four main-commit UI/Windows/Android/CI workflows; the separate Michel's Lab governance run failed its cross-app installer source check.
- Root cause in IG Cleaner: master validator requires canonical product name within full legal license and bilingual taskbar guide, and a `{autodesktop}` shortcut scoped by `Tasks: desktopicon`; the branch's installer used `{userdesktop}` while its manifest registered a longer Windows-specific product alias. Corrected the taskbar guide legal name, Inno icon constant, and local contract. The master registry requires the exact canonical license name `IG Cleaner Pro` (separate PR).
- Unrelated FoamLens taskbar-guide contract also failed in the same audit and remains outside this IG Cleaner change. Verify new merged main and master governance run before closing.

## 2026-10-15 — Real native installer wizard/EULA visual gate added

- Extended the Windows Setup CI with `tools/test_windows_installer_wizard.ps1`: launches the actual interactive Inno wizard in English, navigates to the shipped LICENSE.txt page, requires the **accept / decline** radio controls, captures the real wizard screenshot, proves Next is disabled until acceptance, enabled on accept, disabled on decline, then closes without installing. Screenshot is retained in Windows validation artifacts (separate from published release files).
- Silent INSTALL/installed LAUNCH/in-place UPGRADE/UNINSTALL evidence is a separate test, not a substitute for wizard testing. Whether the latest exact-head CI passed is determined only by its completed GitHub Actions run; on the owner's device, visual acceptance and live Instagram behavior remain separate.

## 2026-10-15 — Native Windows installer for integrated Insta Cleaner robot (v120.47 candidate; NO release)

- Owner asked to replace extracting/running the Windows robot EXE with a normal Windows installer aligned to Michel's Lab bitácora and master standards. Added Inno Setup source at `packaging/windows-installer/InstaCleanerPro.iss` using the **existing official app ICO and full proprietary LICENSE.txt**; native welcome, required acceptance, bilingual installer language, unchecked desktop shortcut, installed Start menu shortcut, optional taskbar pin guide and proper Windows uninstall.
- Primary governed Windows artifact becomes `IG-Cleaner-Pro-Windows-Setup-v{version}.exe`, with portable ZIP retained as secondary compatibility; standalone Desktop HTML and production-signed Android distribution unchanged. Product AppId and per-user installation path remain stable for future manual in-place upgrades; local workspace/browser and legacy robot data live outside install folder and are never listed for removal.
- Installer packages the previously embedded PyInstaller runtime and `chrome-extension` folder without automatically installing/extending Chrome, bypassing Instagram security or enabling robot actions. Added deterministic `--smoke-startup` to test installed UI origin, installed Chrome detection and local loopback controller without logging in to Instagram.
- Windows preview and governed release jobs now compile native Setup with Inno Setup 6, verify payload/checksums, perform silent INSTALL → installed healthcheck + startup → UNINSTALL with a persistence sentinel, and upload/verify the installer in the eventual unified release. Appends static license/identity/payload/release contract tests; no release request or signing secrets modified.
- **Validation:** source modifications only until exact-head Windows CI and real installer wizard/owner Windows acceptance are observed. Silent CI is not a proof of rendered interactive EULA, Chrome login or account-changing actions. Windows Authenticode signing and automatic background updater remain unconfigured; never imply them.
- **Governance:** promote the newly installable Windows channel to Michel-Software-Standards installer and distribution registries, while retaining the separate standalone HTML exemption.

## 2026-10-15 — Persist longitudinal Profile Counts history inside Insta Cleaner (development v120.47)

- After PR #104 introduced the Chrome Companion's first-pass unmeasured priority, explicit oldest-first second audit, and append-only local Chrome history, an integration gap remained: Insta Cleaner Desktop imported only the **single newest** row per username, silently discarding older dated snapshots from the Chrome Companion's full-history CSV. The user needs repeated audits and reliable comparisons over time.
- Implemented per-Instagram-account **append-only IndexedDB measurement history** in Desktop Automations, using a separate `ig_cleaner_profile_counts_history_v1` database with scoped `measurements` and `profile` indexes. Existing `ig_cleaner_profile_counts_v2` latest-record database and previous v120.45/46 localStorage keys remain unchanged. In environments lacking IndexedDB, a separately scoped, explicit-quota-error localStorage fallback is used; no arbitrary record count cutoff and no destructive migrations.
- `igcCountsImportFile` accepts chronological history CSVs containing multiple dates for the same username, archives **every valid successful reading** (even older than current), and updates current latest only for genuinely newer observations. Imported foreign accounts/invalid rows never enter history. Browser robot polling also archives a previous successful observation before updating latest, and awaits storage success.
- Added **Export complete measurement history** and **View dated measurements** in Automations → Profile Counts, displaying the latest ten measurements and change in Followers/Following from preceding displayed reading. Historical profiles that are no longer in Following remain exportable within the *same owner/account* scope. Stored results are not evidence of current followback.
- Expanded `tests/profile-counts-ui.test.cjs` with historical CSV, timeline, older/foreign-account isolation, and browser-robot preservation checks. Expanded real-Chromium IndexedDB acceptance `tests/profile-counts-indexeddb-browser.cjs` with three dated snapshots and reload, historical v120.45 migration, rejected foreign usernames, and per-profile UI comparison. No live Instagram or owner's private Chrome/browser data were accessed.
- Security and release: Read-only Chrome Companion still requires explicit user clicks. Cancel Pending/Unfollow still require verified account identity and separately authorized batch; no CAPTCHA bypass. Official release remains **v120.46**, development target **v120.47** without release permission. No claim of real-owner Chrome acceptance.

## 2026-10-15 — Priority and longitudinal re-audits for Chrome Companion (v120.47 development)

- Owner clarified that Profile Counts must keep prior counts for each profile, **prioritize never-measured**, and then allow a **second audit prioritized by oldest previous review/measurement**.
- Updated Chrome Companion to store each successful Followers and Following snapshot with checked_at, source and precision per username, preserving history even after a queue refresh. The popup first-pass queue sorts never-measured before incomplete and skips complete measurements; a user-initiated oldest-first re-audit snapshots a bounded per-cycle ordered target list and records completed profiles without repeats. Re-audits re-sort by the last saved timestamp on every newly started cycle.
- Exports latest valid Profile Counts rows for existing Automations import and a separate dated CSV of all historical snapshots; displays both numerical deltas after a repeated measurement. Migrates prior single-snapshot extension records into historical timelines without deletion.
- Extended automated VM tests to cover ordering, both re-audit modes, per-cycle persistence, change deltas, and preserving older snapshots. Verification must be judged from the exact GitHub PR head; no real Instagram counts collected and no release authorized.

## 2026-10-15 — Regular Chrome Companion for Profile Counts (v120.47 development, no release)

- Owner explicitly instructed to **build**, not just propose, a way for Insta Cleaner to work with Instagram in their regular Chrome. Prior owner evidence: Instagram already works in regular Chrome and the official mobile app, while the separate Playwright-driven robot Chrome loops through /auth_platform/recaptcha. PRs #102/#103 previously integrated safe challenge detection and manual CSV fallback; neither made the separate automated browser trusted.
- Implemented installable Chrome MV3 extension in `packaging/chrome-extension/` (manifest, independent read-only visible-profile parser, popup, setup/readme). Uses user-initiated `activeTab` injection on currently visible Instagram profile only; opens next selected Following profile **on explicit click**, never background scraping; no cookies, password collection, broad host permissions, network scraping, native messaging, devtools debugging, CAPTCHA circumvention or relationship-changing actions.
- Loads and deduplicates exported Following CSV; owner-supplied local workspace label scopes `chrome.storage.local` (no assumption of verified account ownership). Captures only visible Followers/Following counters when both are readable, flags K/M as approximate, preserves old records on queue replacement, and exports the exact seven columns accepted by **Automations → Profile Counts → Import CSV results**. Capturing a different profile than the current queue or an Instagram auth page fails safely.
- Added a Chrome Companion panel entirely in **Automations**, and `tests/chrome-companion.test.cjs` for count parsing, CSV compatibility, scope, explicit navigation/capture, errors and extension privileges. Plumbed test into Profile Counts and general CI. Windows preview and governed release workflows now bundle and verify the extracted `chrome-extension` folder in the official Windows ZIP, with guidance in both READMEs. Release manifest documents new read-only capability without changing stable/next version numbers.
- Critical scope boundary: This is a **real, manually operated read-only Profile Counts companion**, not a new autonomous Cancel Pending, Unfollow, or bulk counting robot. All Instagram account-changing robots remain on their own separate implementation and require verified identity plus fresh explicit batch approval. Regular Chrome signed-in behavior can be verified only on the owner's device. No extension was installed on their machine or tested against real Instagram during development. No version v120.47 GitHub Release authorized. Official stable remains v120.46.
- Validation **pending until exact PR head GitHub checks are observed**. Do not claim Chrome Web Store listing or a ZIP download until officially published and confirmed.

## 2026-10-15 — Windows CAPTCHA-safe manual fallback (v120.47 development only)

- Owner confirmed Instagram login works in regular desktop Chrome and mobile Instagram but loops on reCAPTCHA only in the separate Playwright-controlled Chrome profile opened by Insta Cleaner. PR #102 fixed safe waiting/navigation and was merged to main with 7/7 exact-head QA; live Instagram login in the robot remains **unverified**, and Instagram determines whether to accept that browser session.
- Found a separate functional regression: the connected Windows UI unconditionally hid `#igcCountsManualCSV` and `#igcCountsManualHelp` merely because a robot token existed. That deprived the owner of CSV import/export and an offline/manual continuation path precisely during login failures.
- On `fix/windows-captcha-manual-fallback-20261015`, restored manual Profile Counts queue/results CSV controls even when the local Windows backend is connected. Added explicit, English-only `needs_verification` / `needs_attention` guidance with buttons for **Pending manual review**, **Following manual review**, and **Pause robot**. The action robot blocked on CAPTCHA now shows the same human-only review paths and disables blind Resume (other paused/error recovery stays available).
- Renamed the Profile Counts launch control **Start Profile Counts in separate Chrome**, correcting its former misleading `Connect Instagram / Open Chrome` wording, and translated manually surfaced CSV errors.
- Expanded offline JS VM tests for local-backend visibility and CAPTCHA/manual workflow transitions in `tests/profile-counts-ui.test.cjs` and `tests/automations-execution.test.cjs`; maintained RLS/workspace isolation and action batch confirmation. The manual routes call existing `showPage('pendingRequests')`/`showPage('list')` only: they NEVER silently mark reviewed, unfollow, cancel, or bypass Instagram verification.
- Windows package guidance updated. Official latest released artifact remains **v120.46**, and this is unreleased v120.47 development. Real Chrome/Instagram account acceptance and physical device testing remain open. No new release was requested.

**Follow-up root cause found during implementation (2026-10-15):** both Profile Counts and ActionRobot called `page.goto("https://www.instagram.com/")` unconditionally when opening persistent Chrome. This could overwrite a restored `/auth_platform/recaptcha` or Login page BEFORE challenge detection. Added `preserve_instagram_auth_page` and prioritize an existing authentication tab so launch never navigates it away; offline tests cover restored CAPTCHA/Login tabs and ordinary profile pages. This does not authenticate the user or bypass Instagram's security controls. Release remains unauthorised.

## 2026-10-15 — Live Instagram reCAPTCHA login loop; v120.47 safety and login UX fix (unreleased)

- Owner's **real Windows Chrome screenshot** shows Instagram's `/auth_platform/recaptcha` with an “I'm not a robot” checkbox. Owner reports completing the CAPTCHA returns to Login. This is evidence of a real **authentication/security challenge**, NOT proof that Instagram accepted the session, and NOT a successful robot action.
- Confirmed source defect: `challenge_detected` recognized `/challenge/` and `/checkpoint/` but NOT `/auth_platform/recaptcha`. Profile Counts could wait without recognizing the challenge and, after 15 seconds, attempt an optional own-profile navigation while a person was trying to sign in.
- Fixed challenge recognition by route and visible security copy. A new `safe_to_probe_owner_from_home` guard only permits the one-time read-only own-profile identity probe from actual Instagram Home with no login/password/challenge screen.
- Profile Counts now reports `needs_verification`, holds navigation while Chrome remains open for **human-only CAPTCHA handling**, and resumes ordinary identity checks only after challenge disappearance. If Instagram loops back to Login, no collection or account action is allowed without positive account identity verification. User may Pause; saved queues/history are not destroyed.
- Cancel Pending/Unfollow actions now fail closed on a challenge in any browser tab during login, rather than trying to proceed or automatically solving it. No change to action-confirmation gates, rate limiting, protected accounts, journal integrity or session isolation.
- New offline URL/body/security and login-page probe regression: `tests/test_profile_counts_recaptcha.py`, triggered by Profile Counts CI and Windows EXE workflow. Updated Automations status and `docs/PROFILE_COUNTS_ROBOT.md` recovery advice, including normal-vs-robot Chrome profile distinction and no cookie upload, CAPTCHA bypass or storage deletion.
- No real login was attempted by development. Whether Instagram will accept the separate Playwright/Chrome session remains outside the app's control and must be tested only by the owner. Official stable remains **v120.46**, next v120.47 has **no release authorization**.

## 2026-10-15 — v120.47 Automations Windows English + documentation regression gates (development only)

- Continued from official stable v120.46 and merged PR #99 (v120.47 source). Verified that the source already includes the Python Profile Counts `http`-prefix username fix, independent read-only owner identity proof for account actions, and per-profile results in Automations. These remain **unreleased** and unaccepted on a real Instagram session.
- Updated `tools/profile_actions.py`, `tools/profile_counts_bridge.py`, and `tools/profile_counts_robot.py` so new robot status, CLI and validation errors are in English. Preserved the Spanish labels/phrases used to recognize Instagram's localized DOM and to classify existing journal records.
- Updated integrated Windows package `packaging/profile-counts/README.txt`: all robot controls **and individual Profile Counts results** remain under Automations, Insights is aggregate-only, browser robots cannot navigate Chrome simultaneously, and local IndexedDB migration is implemented (no longer an open #96 task).
- New `tests/windows-automations-owner-contract.py` covers Windows package owner instructions and English error paths; the test is required by general CI and governed release QA. Updated developer `AGENTS.md`, current `README.md` and handoff to prevent old v120.44/v120.45 release guidance from overriding the authoritative manifest.
- Branch: `fix/v12047-english-automation-packaging-20261015`. CI and PR exact-head checks **pending at time of entry**. No release authorized. Physical Windows Chrome/Instagram and actual cancellation acceptance remain explicitly open.

## 2026-10-14 — PR #99 merged after reported Windows v120.46 failures

- Main squash `298bf52e7230fba22501a1ac24852023ec4aafda`; exact PR head `9e8ee7e511e0c7e5f07dbed2a0965add95d806f2`. 5/5 CI passed (counts, Windows integrated executable, Desktop rendered UI, Android emulator, general CI).
- Fixed imported Profile Counts list rejection for `http`-prefix usernames; fixed failing owner session verification on target profiles without Profile nav using a strict separate owner proof tab; moved the whole Profile Counts results experience to Automations.
- Confirmed no pending request was canceled in the owner's reported 1/40 screenshot. Existing safe no-click errors may be retried only in separately authorized future batches; unknown post-click states are not repeated.
- v120.47 remains unreleased. Current official stable v120.46 still has the user-reported bugs. Live Instagram session acceptance is an outstanding physical test.

## 2026-10-14 — v120.47 corrective development after real v120.46 Windows feedback

- Owner screenshots exposed two real failures on Windows stable v120.46: **Cancel Sent Requests** processed 1/40 and blocked because owner identity disappeared on a target profile (no request was canceled); **Profile Counts** failed before launch with “Import contains invalid profile usernames.” Owner again clarified *all of Profile Counts*, including its collected per-person results, belongs in **Automations**, not Insights.
- Fixed Profile Counts username validator mistakenly treating any handle beginning with `http` (e.g. `http.cat`, `httpshop`) as a URL. Only explicit `http://` and `https://` URLs are parsed now. Added end-to-end staged import regression covering `http` handles so a single such profile cannot reject a large queue.
- Cancel/Unfollow action preflight now verifies the expected Instagram account safely in a **separate, read-only tab** of the same persistent Chrome context when the target profile hides the signed-in user's Profile navigation. It requires own-profile username heading and visible Edit profile control, refuses incorrect/ambiguous accounts and does not modify the target page to verify. Rechecks identity before sensitive clicks and after action.
- Previously saved `blocked` results are eligible for retry **only if they explicitly documented zero clicks**. All ambiguous, changed-account, after-click or uncertain results remain protected from automatic retries.
- Relocated all Profile Counts result tables, search, filters, exports and robot controls to **Automations**. Insights now only has aggregate account-level analytical panels. Updated the explicit DOM contract tests accordingly.
- Added offline Chromium tests of Cancel Pending with collapsed navigation, correct owner vs mismatched owner, and no-click recovery. None of these tests claim a real Instagram cancellation succeeded.
- This is v120.47 development. The installed v120.46 is still stable/public, with these bugs. Do not release without exact-head Windows/Android/Desktop/Profile Counts CI and an explicit owner release request. Live account acceptance remains pending.

## 2026-10-14 — v120.46 officially published

- Owner-authorized stable v120.46 published, normal GitHub Release: https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.46 .
- Exact publication source `4550635e7435002915b47472452c4c74aba1bc04`, governed workflow #38658477664 **success** with all four jobs green and all seven assets verified. Signed Android APK, integrated Windows EXE ZIP, Desktop HTML/ZIP, logo, privacy and checksums.
- PR #98 merged as `7939dafc61fa2b578e7b2ae2d433dbb2dae7d500`; issue #96 closed. Updated source baseline to unsigned/unreleased v120.47 with `authorized=false`.
- Remaining external acceptance: user's physical Windows/Instagram session and Android installation; quota depends on available device storage rather than arbitrary application-level follower counts.

## 2026-10-14 — v120.46 development: large historical Profile Counts + cross-device audit migration

- Owner explicitly authorized completion and release of v120.46. Publication is **gated by exact-head CI, Android production signing, Windows EXE and Desktop artifacts**; authorization is not proof that a release succeeded.
- PR #98 implements owner/account-scoped IndexedDB records in the Desktop Profile Counts UI, transactional 500-record chunk writes, idempotent legacy localStorage migration and non-destructive backup retention. Storage/quota errors are shown; data is not silently dropped. Successful imports and robot results now await durable writes.
- CSV results export uses streaming file writes when available, or bounded-content segments before Blob fallback.
- Cross-device audit reconciles legacy fallback events into IndexedDB and removes the 12,000-event cutoff. Explicit errors replace silent fallback quota failures.
- New browser tests cover v120.45 legacy count migration, IndexedDB persistence/reload, account isolation, 50k/100k/250k aggregate/pagination correctness and 12,031 historical audit events. Unit/visual/Windows/Android checks remain required before merge.
- PR #97 already delivered unified Automations, large chunked imported queues and shared Chrome locks. Real Instagram acceptance, physical hardware validation and actual device storage constraints remain separate.
- Latest normal published release remains v120.45 until the governed v120.46 publication is confirmed.

## 2026-10-14 — v120.46 unified Automations implementation merged into main

- **MERGED:** PR #97 (superseding PR #95), squash merge `16c78ba84e6d110c7ef7ba8d6b2498f9078d0286`; changes are now in `main` only, **not yet published as a release**.
- The **exact PR head** `c0c33d9efeb1bd90c836783af8b928bfa6bf5320` passed all five gates: Profile Counts tests (38655858892), Desktop rendered UI (38655858890), integrated Windows EXE (38655858854), Android About emulator UI (38655858876) and IG Cleaner CI (38655858859).
- **Owner requirements implemented:** every robot now starts under Automations → Automation Center; Insights retains analytical results and pagination without reducing counted profiles. Chunked owner-scoped imported lists remove the former 50,000-person queue ceiling. Shared browser-admission locking prevents simultaneous Chrome actions/collection.
- **Still open:** browser localStorage quota can restrict very large historical data retention despite arbitrary list caps being removed. Issue #96 tracks an IndexedDB migration with high-volume synthetic tests and safe legacy history migration. End-to-end real Instagram session acceptance remains pending.
- Published stable release is **v120.45**; next development v120.46 has **no release authorization**.

## 2026-10-14 — v120.46 development: unify Automations, remove relationship dataset ceilings

- Owner reaffirmed two non-negotiable requirements: the number of people following or followed **must not impose an arbitrary dataset-count cap on analyses**; and **all Instagram robots must be accessible in the Automations area**, not split between Insights and Automations.
- Moved the complete Profile Counts Chrome robot (connect, pause, resume, current profile, pacing, optional browser Following refresh and manual CSV robot controls) out of Insights into a dedicated panel in Automations beside Unfollow, Cancel Sent Requests and optional Followback Audit. Kept Insight numerical summaries, profile counts results and exports on the Insights page, with a navigation link to Automations.
- Removed the global 50,000-profile imported queue cap and single huge request dependency. Profile Counts now stages arbitrary-size imported Following lists in owner/account-scoped, ordered 1,000-profile UI chunks (up to 2,000 per transport request), validates receipt and uniqueness atomically, then starts the Chrome collector only after all chunks have arrived. The request-byte cap remains **per HTTP request**, not per dataset.
- Added result-table pagination (250 rows rendered per page) so all matching rows remain accessible while aggregates count the **full** imported list. Pagination is presentation-only and never truncates analytics or exports.
- Added a shared browser admission lock across Profile Counts and the account action robot, preventing simultaneous use of their single persistent Chrome session. Parallel *local* analytics remain possible and should not be confused with parallel Instagram browser robots. Relationship-changing actions still require explicit approval, owner match and rate-control guards.
- Validation additions include 50,003-profile staged queue acceptance, ownership mismatch and duplicate rejection, missed-chunk atomicity, nonconcurrent Chrome robot admission, 50,003-profile Insights aggregate and multi-page result access, Windows Chromium staging and nested local bridge routes.
- This is development v120.46; v120.45 remains the published stable. No new release authorization. Real signed-in Instagram and physical Windows/Android acceptance remain pending.

## 2026-10-14 — Imported Following is authoritative for Profile Counts; no redundant browser discovery

- Owner supplied a real Windows v120.44 screenshot: @realmichelduarte session detection succeeded, but the robot failed because it searched for a visible own-profile Following link, then closed Chrome. The owner confirmed Insta Cleaner already holds **11,869 Following profiles** and wants the robot to visit those accounts directly to read their public Followers and Following counts.
- Corrected development flow: Desktop sends the current selected-workspace imported Following handle list to the local authenticated robot; imported profiles take precedence over a possibly stale browser discovery cache. The robot verifies the logged-in Instagram identity, resumes persisted per-account results, visits each imported profile and never opens the owner's Following dialog in this default mode.
- Raised the bounded imported queue ceiling from 10,000 to 50,000 (existing body-size guard still applies); explicit 11,869-profile test checks there is no silent truncation. Empty imports now show guidance rather than initiating implicit Instagram Following discovery.
- Browser discovery remains an **optional separate user action**, labeled "Refresh Following from Instagram (optional)", with safe owner verification, manual-recovery retry and unchanged protected/private-session boundaries. Imported snapshot completeness must not be misrepresented as a live Instagram-followback audit.
- Added Python import/identity/opt-in/end-to-end tests and file:// Chromium bridge fixture proving the queue comes from imported data without a Following UI scrape; old tests updated to opt into discovery explicitly. All tests are simulated, not acceptance of real 11,869-profile Instagram navigation or the owner's physical Windows installation.
- Applies only to unreleased v120.45 source PR #94. The existing v120.44 release is unchanged; publishing requires a new explicit owner instruction.

## 2026-10-14 — Live owner screenshot: Chrome signed in but Instagram Home account not detected (development fix)

- Owner's Windows v120.44 screenshot shows Instagram Home displaying the signed-in account with **Switch** in the right-hand account row, while Insta Cleaner Insights → Profile Counts remains at zero and reports identity not yet verified. This is live evidence of the symptom, **not** acceptance of a corrected build.
- Root cause in source: `signed_in_handle` relied on a semantic Profile navigation anchor or Edit profile inside a profile header; the Home account/switcher row is not recognized, particularly with collapsed/nonsemantic Instagram navigation.
- Development branch `fix/ig-home-switcher-login-20261014` detects a **visible, compact row** containing one valid Instagram profile link adjacent to a Switch / Cambiar control. Multiple or conflicting candidate handles, hidden controls, login forms, arbitrary suggested accounts and nav-vs-switcher disagreement fail closed. Existing semantic nav recognition remains.
- If Home still has no positive identity after a wait, the collector makes **at most one read-only visit** to the exact selected Instagram profile. Only a matching header and an **Edit profile** control prove ownership; a URL or preselected handle alone is never accepted. This does not trigger follow/unfollow/cancel, bypass a challenge or use private APIs.
- Added offline Chromium Home-account fixtures for positive Switch/Cambiar, collapsed nav, suggested profiles, hidden/login/ambiguous controls, conflict, and strict Edit-profile fallback. GitHub exact-head CI and the user's actual installed Windows session still require validation.
- Preserve existing account scopes/history and mark all real Instagram acceptance as pending. Development v120.45 only; stable v120.44 remains published until a separate explicit release request.

## 2026-10-12 — JWT expired during Desktop profile registry sync (user screenshot; development fix)

- User supplied screenshot of **Cuenta y sincronización** signed in to an IG Cleaner login, but cloud list profile registry failed with **JWT expired**. Source root cause: the shared Web sync client restored tokens as connected, only attempted a refresh after an HTTP 401/403, lacked proactive expiry handling/single-flight rotation and left the sign-in form hidden if rotation failed. Android's native client also refreshed only reactively and could accept an older WebView token after native rotation.
- Development branch `fix/supabase-jwt-refresh-20261012` adds Desktop/embedded-WebView proactive JWT expiry checks (server expires_at or JWT exp), single-flight refresh, automatic bounded retry on 401/JWT-expired 403, owner identity safeguards against pending refresh after account switches, and a visible login form only when refresh is definitively rejected. A temporary connectivity failure never deletes or logs out saved local state.
- Native SyncApi stores and conveys expires_at and refreshes before expiring authenticated requests; it refuses a stale WebView callback from overwriting a newer same-owner native token. Keeps former 401 fallback. Does **not** mutate Supabase/Auth hosted settings, migrate profiles, clear local data, or change release numbering/signing.
- Added full shared-sync JavaScript VM behavior contract and a native source guard, included in standard CI.
- **QA/release:** checks pending on exact PR head; user should reload their current app and, if refresh token is already invalid, sign in again using **Cuenta** (do not delete profiles or clear data). Published v120.42 remains unchanged; v120.43 requires separate explicit release instruction.

## 2026-10-12 — v120.42 stable publication verified (Windows Profile Counts + Android + Desktop)

- User explicitly requested **"dale release para probarla"**. Governed normal release [v120.42](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.42) published at **2026-10-12T07:13:17Z**, release commit `1c806e34e3f3b84c9311f466353a6ad30fe735c2`, GitHub Actions run **38216103775** SUCCESS.
- Seven assets confirmed in live GitHub release, including `IG-Cleaner-Pro-Automatic-Robot-Windows-v120.42.zip` (48,578,715 B), `IG-Cleaner-Pro-Android-v120.42.apk` (7,886,660 B), `IG-Cleaner-Pro-Desktop-v120.42.html` (3,307,218 B), full Desktop ZIP, privacy, logo and SHA256SUMS.
- Windows automation is **PC Chrome + persistent local browser controller only** and attempts to detect the signed-in Instagram account, collect its visible Following list and profile Followers/Following counters without manual CSV imports or exposed pacing controls. **Real Instagram signed-in DOM remains UNTESTED**; this is the first owner-testing release and automation may fail or be restricted. Android is signed with same production certificate, but does **not** host Windows Playwright collection or automatically sync the new counts across devices.
- First governed run 38215091151 failed during post-download archive validation (ZIP basename mismatch), **before publishing**; corrected the Windows ZIP version interpolation and download file normalization, added full Python ZIP-content verification instead of fragile `unzip | grep -q` pipefail, retriggered the owner-authorized request and verified successful publication. First run did validate signed Android package/certificate.
- Reconciled `release/distribution-manifest.json` current stable v120.42 / next target v120.43; consumed release-request authorization (`authorized=false`, `status=published`). Do not re-publish without new explicit instruction. Outstanding: owner Windows Chrome and authentic Instagram acceptance, physical Samsung install, optional Desktop↔Android counts sync, and preserving existing IG Cleaner workspaces.

## 2026-10-11 — Autonomous visible-browser Instagram Following discovery (PREVIEW, NOT RELEASED)

- Owner clarified: **do not show manual batch/cadence settings or require manual CSV queue**. Desired UX: open Insta Cleaner with the local PC launcher, log into Instagram in its browser window, then automatically discover the owner account, enumerate visible Following profiles and collect both visible Followers/Following counters; save progress with internal pacing.
- New `tools/profile_counts_instagram.py` reads labeled Profile navigation links, verifies a single unambiguous Instagram username, opens the normal `/username/` profile, clicks the visible Following control and scrolls the dialog using rendered DOM links (not Meta/private APIs). Persists discovered queue with account-handle provenance to an atomic local cache. Does not ask for passwords, follow/unfollow, or solve challenges. If Following cannot be fully read, it marks discovery incomplete; no invented counts.
- Loopback bridge: new idempotent `POST /api/auto` and `GET /api/following`; existing isolated owner + immutable Instagram account key retained. Automatic worker opens a persistent browser, waits for normal user login by observing the page, validates the detected Instagram username against the active account's known/cached handle, discovers profiles and uses the existing saved pacing/after-N rests before gathering counts. Aborts account mismatches rather than mixing data.
- Desktop Insights: the local launcher auto-initiates; the new browser Following list populates Profile Counts even when `followingRaw` is empty. Internal manual controls, CSV buttons and CLI instructions are hidden while the bridge is connected; progress/measurements remain visible. CSV mode remains available only when disconnected as a fallback. User does not need to configure a quota or press Start/Ya inicié sesión.
- Added simulated browser bridge and account-isolation acceptance in Python and Node, and a real Chromium file:// ↔ loopback test that starts automatically without manual queue or button. **No real Instagram account/DOM test** yet; visibility, interaction, Instagram platform restrictions and mobile runtime are unresolved. Windows remains a PC-local robot (not a standalone Android background collector). Do not merge or publish v120.42 based only on test fixtures.

## 2026-10-11 — User-configurable robot pacing and explicit long rests (UNRELEASED)

- User requested full timing control while reading all Instagram Following profiles: e.g. "200 every 5 minutes" and "wait 5 seconds between profiles." Added independent **maximum visits per rolling window**, **window duration in minutes**, **minimum time after each completed profile**, and optional **rest of configurable minutes after every N profiles**. The example of 200 per 5 min with a 5s gap yields at most about 60 visits per five minutes, not 200; the UI explicitly displays that limit. A separate 5-minute *rest after 200 profiles* may be enabled independently.
- Introduced `tools/profile_counts_pacing.py`: bounded input checks; atomic per-account `.visits.json` records **every attempted profile before navigation** and extends the visit timestamp to completion for the actual gap; preserves cooldown across pause/crash/restart. Added `.batch.json` for optional long-rest counter and `rest_until`, likewise persistent across launches. Scheduler uses the longest wait required by all enabled constraints and allows manual stop during waits. Failed/challenged profiles still consume slots; no bypass, CAPTCHA solving, or access to Instagram private endpoints.
- `tools/profile_counts_bridge.py` accepts `max_per_window`, `window_minutes`, `min_delay_seconds`, `pause_every`, `pause_minutes` on start/load and exposes them in status. CLI `tools/profile_counts_robot.py` accepts `--max-per-window`, `--window-minutes`, `--min-delay-seconds`, `--pause-every`, `--pause-minutes`; retains legacy `--per-hour` behavior if no explicit new count.
- Desktop Insights has five numeric controls, effective-rate explanation, progress/status, and per-owner + immutable Instagram `account_key` localStorage persistence for timing preferences. Separate all new scheduling/visit logs by account; never mix the data of different Instagram profiles.
- Added unit tests for independent pacing, 200/5min/5s, long rest, invalid settings, crash/restart and after-page delays; updated Node UI owner-isolation and real Chromium loopback request tests. Latest exact-head workflow validation must finish before merge. The existing v120.41 public release remains unchanged; no v120.42 publication authorized. Real Instagram authenticated DOM and Windows owner-device acceptance are outstanding.

## 2026-10-11 — Profile Counts direct PC ↔ local robot bridge (candidate, NOT released)

- User asked to avoid Meta API permission and minimize manual exports. Added `tools/profile_counts_bridge.py`, loopback-only `127.0.0.1` HTTP controller; a random per-run token is passed in a local HTML file URL fragment by the launcher. All API routes require its bearer capability in a custom request header and refuse non-local web origins; cookies/password remain in the user-operated local Chromium profile. The browser robot still reads only *rendered profile text*.
- Insights now has direct **Iniciar recopilación / Ya inicié sesión / Pausar robot** controls, 1–60 visits/hour setting, live status, automatic record import and local owner + Instagram `account_key` separation. Original CSV export/import stays as offline/mobile fallback.
- Back-end job persists CSV atomically after every visited profile, resumes `ok` rows, halts on Instagram challenge/login/block, and does not bypass restrictions. PC and launched local bridge process must stay running; Android cannot host desktop Playwright. The launcher must point to the user's exact existing HTML to maintain its existing profile/local storage origin; published v120.41 does not include it.
- New bridge unit tests enforce no unauthorized route reads, invalid input rejection, isolated result paths and local-only simulated start. **Exact PR CI** Profile Counts offline contract passed 11 Python cases plus Node source/owner-isolation case at commit `65474c978e240da1a8b89a69cb24eb8c03d3871c`. Other build/UI jobs must complete on this head; real Instagram login/DOM and file://→loopback browser interaction remain **untested**. Prior Android CI run failed visual screenshot capture after 12 frames (7 of 8 instrumented tests passed), not a confirmed app behavior regression; retest triggered and later superseded by new pushes.
- Next: real Chromium loopback UI acceptance, Android rendering/import compatibility, packaging/installers and manual real Instagram preview, plus documented data/security consent boundaries. **Do not publish** v120.42 or claim production readiness without these checks; v120.41 remains stable.

## 2026-10-11 — Profile Counts (robot navegador, NO API) — candidate branch, unreleased

- User clarified the requirement: **read Followers and Following counts shown on each third-party Instagram profile by visiting ordinary profile pages with a locally operated browser**, not via Meta API/app review. CSV export is optional workflow plumbing, not the purpose of the feature. Target cadence is configurable (e.g., 50 profiles/hour), not a guaranteed successful throughput.
- New **Insights → Profile Counts** surface for the active Instagram workspace: exports username/profile URL queue from already-loaded Following, imports robot CSV incrementally, filters pending/available/failed, renders observed counts/time/approximate status, exports complete results. No guessed data, no change to relationship/risk/review/Focus datasets. Stores new records using an explicit **app login owner + immutable Instagram account_key** key in local device storage; imports reject rows outside current Following and malformed numbers.
- New local visible-browser Playwright robot `tools/profile_counts_robot.py`: operator signs in in persistent local Chromium profile, robot visits profile URLs and reads header/meta description numbers; CSV checkpoints atomically after every visit, skips checked profiles on resume, spaces requests based on `--per-hour`, stops on login/checkpoint/challenge and never bypasses CAPTCHA, private endpoints or throttles. No passwords/API tokens in app/code. `docs/PROFILE_COUNTS_ROBOT.md` documents setup, policy caveats and exact limitations.
- **Evidence:** static source additions with Python unit cases and Node VM source/owner-isolation tests; focused CI workflow added. **Not yet live-verified or merged**. Must check exact-head GitHub workflow, packed Desktop Chromium, packaged Android/WebView file picker, real-session Instagram DOM, and backward compatibility before release. No production Supabase migration/sync of these new counters; device-to-device automatic sync remains an open separate task.
- Meta's Automated Data Collection Terms can prohibit scraping without prior written consent; avoid describing this as approved or guaranteed safe. Users should know account access can be restricted. No release/version bump: published v120.41 unchanged, proposed v120.42 requires explicit authorization. Issue #77.

## 2026-10-11 — Owner verified official Gmail sender and account switching; OTP copy mismatch identified

- New real delivered email screenshot shows **Michel's Lab · IG Cleaner Pro <michelslab.dev@gmail.com>**, not the old Brevo sender; owner reports both sign-up completion and the **Switch account** function working. No OTP value or password is captured in GitHub notes.
- The displayed OTP has **eight numeric digits**, even though both hosted email prose/template source describe a **six-digit** code. The app accepted the user's signup, so this is a **copy inconsistency**, not a broken registration method. Source Confirm sign up and Magic Link email templates now say **verification code** without a length promise; tests assert length-neutral messaging. A hosted Auth email-template update is necessary to reflect the revised source text live; our connected tools cannot save Supabase Auth email templates.
- Authentication RLS/account isolation, multiple real Instagram ZIPs and cross-device account switching with preserved history remain separately tracked in issue #24. Production v120.41 remains official; no v120.42 authorization nor binary release.

## 2026-10-11 — Owner confirmed OTP signup works after provider-side fixes

- **User-reported live acceptance:** owner configured Google Gmail SMTP within Supabase Auth (previous screenshots showed `smtp.gmail.com:465`, `michelslab.dev@gmail.com` username, 60-second interval), saved the settings, installed both `{{ .Token }}` email templates from the repository and then confirmed they **received the six-digit code and successfully registered a new IG Cleaner account**. This resolves the previously demonstrated inability to complete the requested code-based new-user registration *for that tested path*.
- **Evidence boundary:** user performed the provider actions directly. We did not see the final authenticated email headers, read confidential OTP/passwords, run separate email delivery from the plugin, prove Inbox instead of Spam, check an additional device, or verify cross-login isolation/recovery. These stay explicitly open in [issue #73](https://github.com/michels-lab/IG-Cleaner-Pro/issues/73) and #24.
- No new source release or further Supabase API modification is required for the now-functional hosted OTP path. Published stable remains **v120.41**, governed next **v120.42**, unauthorized until a new explicit release request.

## 2026-10-11 — Confirmed official Michel's Lab Gmail identity and practical SMTP route

- User clarified sender identity is **`michelslab.dev@gmail.com`**, a Gmail mailbox; company **does not own `michelslab.dev` domain**. Earlier placeholder `no-reply@michelslab.dev` must not be used without domain ownership and authentication.
- Brevo's official mail sender policy reassigns free Gmail senders to `@brevosend.com` (or transactional equivalents) since Gmail domains cannot be authenticated in Brevo; consequently using Brevo cannot guarantee an actual `@gmail.com` From identity. Setup guide changed from Brevo sender verification to conditional direct Gmail SMTP for small volumes: sender/username `michelslab.dev@gmail.com`, `smtp.gmail.com`, TLS port 465, dedicated Google app password after 2-step verification, sender display Michel's Lab · IG Cleaner Pro.
- **No Google credentials requested or handled. No live SMTP/Supabase Auth configuration applied** (current tools lack the relevant provider settings action); production P0 issue #73 tracks end-to-end acceptance. Verified source OTP templates remain prepared, no APK release or user-data change.

## 2026-10-11 — Signup confirmation mismatch: OTP requested, magic link delivered (source prepared; hosted Auth pending)

- **User evidence:** freshly requested registration email titled “Confirm your email address” contains clickable link and arrives in Spam as `IG Cleaner <realmichelduarte@12366255.brevosend.com>`; opening link attempts `localhost:3000/#error=access_denied&error_code=otp_expired` and gets ERR_CONNECTION_REFUSED. The app's existing native/Desktop `/auth/v1/otp` and `/auth/v1/verify` flows expect an email code.
- **Root cause:** Supabase default confirmation/magic-link HTML uses `{{ .ConfirmationURL }}`; it must contain `{{ .Token }}` to provide an OTP. `localhost:3000` is a hosted Auth development URL, not a running local IG Cleaner callback. The actual SMTP sender is a Brevo provider subdomain, not a verified Michel's Lab mailbox. Merely changing the display name does not authenticate an email domain.
- **Prepared in source:** canonical six-digit Michel's Lab confirmation and magic-link HTML under `supabase/email-templates/`, safe opt-in template-only Supabase Management API sync/verification utility `tools/configure_auth_email_templates.py`, CI offline template contract, and `docs/AUTH_EMAIL_SETUP.md` with precise dashboard steps and real end-to-end test matrix. No production Auth config, SMTP, Site URL, customer accounts, Instagram data, auth providers or database policies changed; no credentials committed.
- **Blocker:** connected Supabase tool has no hosted Auth template/SMTP/redirect write action; connected Brevo sender management is unavailable. A dashboard owner or a privately provided `SUPABASE_ACCESS_TOKEN` on an authorized maintainer machine must apply templates to production; sender/domain verification must occur in provider settings. Distinguish tested source from LIVE provider configuration. **Public v120.41 unchanged; v120.42 not authorized.**

## 2026-10-11 — Closeout QA infrastructure: pinned Supabase CLI

- The post-publication documentation PR #71 RLS job initially failed **before running any database assertions**: `supabase/setup-cli@v1` with `version: latest` returned `Failed to resolve latest Supabase CLI release: rate limit exceeded`. This was a GitHub dependency-resolution failure, not a product security/test regression.
- Replaced the unbounded `latest` lookup with the verified upstream latest stable **Supabase CLI v2.120.0** (GitHub release published 2026-10-06). Existing RLS database test content, schema, owner policies and runtime/release workflow remain unchanged. Re-run exact-head CI required; keep failure transparent until green. Public v120.41 already shipped successfully before this separate docs/CI issue.

## 2026-10-11 — v120.41 stable Desktop + Android published, verified and reconciled

- **Published:** [GitHub normal stable v120.41](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.41), `draft=false`, `prerelease=false`, 2026-10-11 08:50:34 UTC, exact source commit `1f711badcbc902e61beb7e382a49fe55f87fe9a1`. Governed publisher [run 38125964658](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/38125964658) completed **SUCCESS**, including real installed-Android/Chromium visual screenshot evidence check tied to this release commit, Android production keystore and APK signer/version checks, independent HTML and ZIP creation and GitHub asset validation. Five exact-head PR #70 checks and all five exact release-source CI checks passed.
- **GitHub assets checked:** `IG-Cleaner-Pro-Android-v120.41.apk` (**7,879,580 bytes**), `IG-Cleaner-Pro-Desktop-v120.41.html` (**3,283,790 bytes**), optional `IG-Cleaner-Pro-Desktop-v120.41.zip` (**1,401,875 bytes**), `SHA256SUMS.txt`, logo and PRIVACY.md. Standard package `com.michelslab.igcleaner`, versionCode **12041**, original persistent signing certificate. This is not Google Play distribution nor physical Samsung validation.
- Release delivers merged PR #67 Desktop complete account names + independent authenticated cloud profile registry refresh and PR #69 separate **Switch account / Cambiar usuario** actions for IG Cleaner login on both platforms, protecting Instagram workspaces. No Supabase production migration, actual user-data mutation, or local data wipe occurred in this release.
- Post-publication governance closes the consumed `authorized=false` request, updates `currentStableRelease=v120.41` and sets `nextRelease=v120.42`. No duplicate release; physical Samsung v120.40→v120.41 upgrade, own-account switching and genuine Instagram ZIP/sync round-trip remain pending issue #24.

## 2026-10-11 — User-authorized coordinated stable v120.41 release candidate

- User explicitly instructed **dale release** following integrated account-switch PR #69 and Desktop profile-selector PR #67. Public current stable is v120.40, latest verified GitHub release target `7ec454cbc5852bb8e96b9bd7ff59830b5872bb5a`; manifest next release is v120.41.
- Prepare identical v120.41 identities for Desktop title/About UI and signed native Android versionCode 12041/versionName 120.41, updating exact-version tests and release notes. Preserve Android package `com.michelslab.igcleaner`, original permanent production certificate, all `legacy` state/storage, Supabase RLS tables and cloud identities.
- Govenered `.michelslab/release-request.json` requests **normal stable v120.41** (`authorized=true`, `prerelease=false`) by this user's fresh request. Do not mark published until the exact main-commit action completes with verified signed APK, standalone Desktop HTML, ZIP, checksum, real emulator/Chromium screenshot proof and GitHub release assets. No pre-publication human review requirement; Samsung acceptance #24 remains post-release.

## 2026-10-11 — IG Cleaner account switch merged; release remains paused

- [PR #69](https://github.com/michels-lab/IG-Cleaner-Pro/pull/69) merged to `main` as `f66f9489fa468c45def86f4ee6845a5df3f84113` after all **five exact PR-head GitHub checks succeeded**: Desktop local contract, actual packaged Desktop Chromium visual, Android build/embedded workspace, installed Android emulator compact/wide About UI, Supabase RLS isolation. Correct distinction between app Auth user switch vs per-login Instagram workspace selector; preserves stored per-user data.
- Published GitHub stable remains **v120.40**; `release-request.json` still has `authorized=false`. User paused **v120.41** release; merging PR #69 did not authorize or publish a new Android/desktop artifact. Main push CI re-runs independently; real Samsung multi-login acceptance remains pending #24.

## 2026-10-11 — Account switching across Desktop and Android (PR candidate; no release)

- Added **Switch account / Cambiar usuario** beside existing Sign out in IG Cleaner Auth account screens. This switches the IG Cleaner *login* (email), not the selected Instagram workspace under that login. Sign out keeps the remembered login email; Switch account explicitly resets email and credentials, then presents a fresh login. No remembered passwords, new Auth service or migration.
- Desktop switch refuses while active sync is running, asks for confirmation, invalidates session/Android bridge explicitly, clears only shared sync metadata and email hint, then reloads into the signed-out owner namespace. Other users' Instagram registry, legacy/local reviews, IndexedDB and cloud data are not deleted.
- Android switch serializes logout behind existing native IO, resets in-memory lists, Focus/audit selections, clears account email and tokens, and returns to native login. Existing owner/profile-scoped persistent caches are preserved (unlike normal existing Sign out). Email identity changes now occur only after successful password Auth responses.
- Embedded Android WebView sanitizes an old different-owner session early, uses the actual native identity (including signed-out) as the local owner, never clears a newer native Auth session from an uninitialized web page, and restores native-authenticated session on bridge bootstrap.
- Added behavioral guard to existing multi-Instagram contract testing Desktop switch, busy/cancel paths, native UI & session isolation. Physical Samsung real two-login/ZIP round-trip acceptance still pending under #24.
- **Status:** branch `feat/switch-ig-cleaner-account-20261011`; source changes, automation validations pending exact PR head. Public stable **v120.40** remains unchanged; **v120.41 is paused** following user's request to wait. No release, version bump, production cloud mutation or destructive cleanup authorized.

# IG Cleaner Pro — Project Log & Functional Contract

## 2026-10-11 — Desktop account list and full @handle display corrected; merged, unreleased

- **Merged:** [PR #67](https://github.com/michels-lab/IG-Cleaner-Pro/pull/67), squash `6a7049702f284c2cae378d7aaecff31f5f3a0a80`, exact tested head `1a476fdbb1b6d85497d332086ae2d7ad2bb00421`. Previous PR #66 superseded because cross-app visual QA was merged concurrently.
- **Root causes:** ① Desktop `select` shared a flex row with four actions and could shrink to “Dat”; responsive @max780 further collapsed the entire Instagram section to zero width. ② Desktop initially showed only cached `legacy` and fetched additional identities via authenticated full sync without a visible explanation of missing account/session or cloud fetch error.
- **Shipped-to-source fix:** long @usernames wrap fully inside dedicated active-account card; full-width dropdown; labeled two-column action grid with manual `Actualizar perfiles`; compact viewport reserves nonzero account-rail width; signed-out/failed cloud request shown explicitly and authenticated refresh displays total available profiles. Named/unnamed workspace storage keys, original legacy lists, Supabase functions, Android native code and signing unchanged.
- **Validation:** all five exact-head GitHub checks passed: Desktop contract/owner isolation, real standalone HTML/Chromium compact+wide account geometry and About, Android embedded build, installed Android API35 UI, and 99 pgTAP owner/RLS tests. Real browser actively asserts complete 30-character handle, second choice visible, no squeeze/overlap, five buttons and login instruction.
- **Publication:** Public stable remains `v120.40`; merged fix is **not yet in a downloadable release**. `v120.41` Desktop+Android coordinated publication requires **explicit fresh user approval**. Real user desktop signed-in cloud result and Samsung⇄PC two-profile acceptance remain unverified pending user use of the next release. Do not claim installed PC is proven signed out based on screenshot alone.


## 2026-10-11 — Desktop switcher: incomplete account list and cropped @handle (candidate)

- User screenshot of v120.40 shows the dropdown limited to the locally cached `Datos anteriores` choice and text reduced to “Dat”; Android appears corrected.
- Diagnosed the HTML rail using a shared flex row for account `select` and 4 actions; cloud registry fetch depended on a valid Desktop sync session and failed without visible recovery guidance.
- Candidate corrective design: full multiline active identity label; 100%-width selector; separate explicitly labeled action grid; manual profile-registry refresh without full state sync; visible cloud count and login/network error status. This does not mutate any saved identities or lists.
- Regression: browser layouts at 390px/1360px check active long handle, second account, button geometry, and signed-out status; Node contract checks exact profile name and refresh path.
- This is **unreleased** source work for next v120.41; previous stable v120.40 remains published. Do not claim the user PC session has been diagnosed as signed out without verifying their local login.



## 2026-10-11 — Integrate Michel's Lab rendered UI evidence gate (candidate)

- The master cross-app QA identified P0 missing `tools/visual_release_gate.py` and CI invocation in IG Cleaner. Existing Android installed-emulator and Desktop Chromium Home/About screenshot suites were already present and must not be duplicated.
- Branch `fix/master-rendered-ui-gate-20261011` vendors the unchanged master validator and introduces a strict format adapter bound to existing real screenshots, two distinct viewports, source SHA and tested artifact digest. Reused screenshot/image/commit tampering fails closed. Original platform-specific evidence and checks remain authoritative.
- Desktop visual smoke now captures the actual packaged standalone HTML instead of unbundled source HTML; release QA rebuilds that distributable from the same commit and verifies its SHA-256. Android proof remains explicitly bound to installed emulator **debug** APK and does not certify the separately signed production APK or physical Samsung.
- Generic `release.yml` independently revalidates master screenshots before any publication; human review remains post-release and no version/release request was modified. Added adapter contract tests and workflow path triggers.
- **State:** implementation submitted for PR and exact-head CI validation; not yet merged or published. Physical phone review and any complete production-signed APK runtime equivalence remain separate work.

## 2026-10-11 — Coordinated IG Cleaner Pro v120.40 published and verified

- User explicitly authorized release of v120.40 for Desktop+Android after merged profile recovery/delete improvements. Release preparation [PR #63](https://github.com/michels-lab/IG-Cleaner-Pro/pull/63) merged to exact publication commit `7ec454cbc5852bb8e96b9bd7ff59830b5872bb5a`.
- **Five PR checks passed:** Desktop local contract and Chromium Home/About, Android Gradle build and installed emulator Home/About in compact and wide view, and 99 Supabase RLS tests. Production release workflow [run 38119945272](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/38119945272) **SUCCESS** on exact commit `7ec454cbc5852bb8e96b9bd7ff59830b5872bb5a`; proof tied to exact-release commit was downloaded and verified by the release process.
- GitHub [v120.40](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.40) published as stable (`draft=false`, `prerelease=false`) 2026-10-11 07:06:17 UTC, assets confirmed: `IG-Cleaner-Pro-Android-v120.40.apk` (7,876,223 bytes; SHA-256 `1b107ba0ed05a8b83f54a96c03fcc069c2b243ee4f6a647b0ed7ea867b2744db`) and standalone `IG-Cleaner-Pro-Desktop-v120.40.html` (3,277,081 bytes; SHA-256 `da49a4df6b0e9585ab43cdfe6dbf093a22c4943380c4a82199c44242812004d4`), optional Desktop ZIP and SHA256SUMS.txt. Publisher checks production signer against original certificate and Android versionCode 12040; no beta package.
- Main published features: reliable original Dados anteriores selector; smart legacy assignment and non-destructive duplicate @username resolution; named profile editing, independent metrics and cloud JSON backup; named/unnamed profile confirmed deletion; account scoping and Supabase RLS.
- After publication, release request marked `published`/`authorized=false`, currentStableRelease `v120.40`, nextRelease `v120.41` (requires new permission). No additional publisher invoked.
- **Still requires physical Samsung user acceptance**: upgrade existing v120.39, preservation of genuine locally held Instagram ZIPs, two-account imports and Android↔Desktop auth/state roundtrip, release update and About screenshot. Emulator/CI cannot prove these. [#24](https://github.com/michels-lab/IG-Cleaner-Pro/issues/24). Issue [#57](https://github.com/michels-lab/IG-Cleaner-Pro/issues/57) is fixed in production build but user-specific live duplicate recovery acceptance remains unverified.


## 2026-10-11 — Smart Instagram recovery, rename, summaries, individual backup

- Added and merged [PR #61](https://github.com/michels-lab/IG-Cleaner-Pro/pull/61), head `ddbfeda1dfbebdbe6e81349a4b8208e058e3fff9`, main `01235bfbfe1ab2f7f5c582e08571d18c995ba256`.
- Desktop/Android: smart legacy choice instead of surprise new empty workspace, metadata-only conflict reassignment with explicit confirmation, immutable workspace keys, editable handle, accurate server-side per-Instagram list/review counts and last snapshot, owner-filtered JSON backup before optional destructive deletion, safe handling for unassigned accounts.
- PostgreSQL: additive production migration `instagram_profile_identity_recovery_and_summaries_v1`, two invoker-only RPCs, authenticated execute, anonymous denied. All **99** pgTAP assertions, Android build/emulator, Desktop contracts/Chromium passed. No live customer records altered; original cloud lists/reviews retained (33,927 entries/7,764 states).
- **State:** source integrated and tested, next release v120.40 awaiting explicit authorization. Published v120.39 unaffected. Keep issue #57 open until production Android/Desktop release; real Samsung/account ZIP roundtrip issue #24 remains pending.


## 2026-10-10 — Safe Instagram profile deletion verified and merged

PR #59 merged as `428c828a614db6a03901a8b4ba61a7ddf0bc1d8a` after all five exact-head checks passed (Android build, Android installed UI emulator, Desktop source and actual browser UI, Supabase 78 assertions). New production SQL function `igc_delete_instagram_profile` deployed with invoker permissions and owner RLS; anonymous execution denied. Production legacy data remained unchanged (33,927 saved list items; 7,764 review rows), and both user profile records were retained. **No release published**; current public version v120.39, next v120.40 pending explicit instruction. Separate duplicate-handle UX #57 remains open.


## 2026-10-10 — Instagram profile delete controls (candidate)

Desktop and Android gain a confirmed remove-profile action for named Instagram workspaces. The original Datos anteriores workspace stays protected. The new authenticated, owner-scoped database function removes a named profile and its own synchronized rows in one transaction; failures roll back. Client-side safeguards require typed confirmation and restrict local cleanup to the selected profile. Added migration and test coverage. No new release published. See docs/MULTI_INSTAGRAM_WORKSPACES.md and PR #59.


## 2026-10-10 — Android profile selector hides data recovery choice (fix candidate, not released)

- User reported **no “Datos anteriores” entry** in Android profile manager after creating a blank Instagram workspace; attempting to assign the old @handle fails with a database unique-value constraint.
- Root cause in `MainActivity.showInstagramProfileManager()`: the Material alert builder chained `setMessage(...)` with `setItems(labels,...)`, hiding the selectable items list. `legacy` was already explicitly prepended and is untouched.
- Surgical fix: give the picker a direct “Seleccionar Instagram” title and remove its incompatible `setMessage`; preserve `setItems`, the original `legacy` slot, new account slots, Add/Assign/Cancel buttons, and all persistent data.
- Add a regression contract to `tests/multi-instagram-contract.test.cjs` checking the legacy-first choice and absence of the incompatible message.
- Released stable **v120.39 is unchanged** until a separately authorized, synchronized Desktop/Android publication. Physical Android acceptance still required; issue #57 tracks the distinct preexisting duplicate-handle reassignment UX defect.


_Last updated: 2026-10-07_

This file is the **functional contract** for IG Cleaner Pro. UI redesigns, refactors, performance work, and future releases must preserve the capabilities listed here unless Michel Armando Duarte Flores explicitly requests their removal.

## Stable reference

- **Stable functional baseline:** v119 — HTML comparable-range · JSON intact.
- Experimental v120.x redesign previews are **not** allowed to redefine or silently remove v119 functionality.
- Before merging a redesign into `main`, compare the new build against this contract and the v119 baseline.

---

## Non-negotiable architecture

### Review = Following only

Review is exclusively for accounts **Michel follows**.

It must preserve:
- Following cleanup workflow.
- Foco 20 / 30 / 40.
- Recommended batches.
- Recheck / second-review workflow.
- Double Check workflow.
- Protected / reviewed / snoozed states.
- Current-session counters and active-batch tracking.
- Saved history/activity.
- Filters and direct views for accounts that do not follow back.

**Do not reintroduce a "Clean followers" mode inside Review.** Followers has its own dedicated workspace.

### Followers = people who follow the account

Followers must preserve its own dedicated workspace and must not be reduced to a passive table.

It must include:
- Its **own focus controls**.
- Its **own batch/session bar**, equivalent in usefulness to Review.
- Saved history/activity visible inside Followers.
- Search, filters, relation status, risk, review state, protection, and profile actions.
- A Mutuals subview for followers Michel also follows.

### Mutuals

Mutuals is a sub-workflow inside Followers.

It must preserve:
- Foco 20 / 30 / 40.
- Recommended batch.
- Risk batch.
- Review state and protection.
- Its own session/progress tracking.
- Relationship context and review history.

### Pending

Pending is exclusively for pending follow requests.

It must preserve:
- Pending-specific focus/recommended/risk workflows.
- Pending session tracking.
- Pending review/decision state.
- Cross-check logic against Following/Followers.
- No Review or Followers focus may appear here by accident.

---

## Review — mandatory second-review system

The following controls and their behavior are **mandatory** and must not disappear during UI redesign:

### Revisar de nuevo 30
- Reopens accounts that **currently do not follow back**, even if they were already reviewed.
- Must allow already-reviewed rows to be checked again.
- Must show a confirmation popup after opening.
- Must update the review state when confirmed.
- Uses its own cycle/history state so the workflow can rotate through candidates.

### Double Check 30
- Opens accounts that **currently do not follow back**.
- Rotates through different profiles instead of repeatedly serving the same first 30.
- Maintains a separate seen/cycle state.
- Must show a confirmation popup.
- When all current candidates have passed through the cycle, the user can reset/restart the cycle.

### Ver NO ME SIGUE revisados
- Must remain available.
- Shows accounts that currently do not follow back **including already-reviewed accounts**.
- This view exists specifically so previously reviewed relationships can be validated again.

### Cycle controls
Keep visible controls for:
- Reset Double Check cycle.
- Reset Recheck / Revisar de nuevo cycle.

Do not replace these with a generic focus button.

---

## Focus behavior — mandatory

All Focus-style flows must:
- Open Instagram profiles in tabs.
- Leave a confirmation/review UI open in IG Cleaner.
- Preserve active-batch state until the user resolves or cancels it.
- Avoid mixing candidates from another module.
- Never let a global focus control silently switch between Review, Followers, Mutuals, or Pending.

### Context under each username

Where Focus/Recheck/Double Check shows a username, show useful relationship context directly below it when data is available, for example:

- `Lo sigues desde 2022`
- `Te sigue desde 2021`
- `No te sigue`
- `Revisado hace 18 días`
- `Nunca revisado`
- `Te dejó de seguir`

This is context for the user, not a hidden scoring explanation.

---

## Batch/session tracking — mandatory

Review, Followers, Mutuals, and Pending must retain useful batch/session feedback where applicable, including:
- Batches today.
- Reviewed today.
- Reopened/rechecked.
- Active batch.
- Available/openable candidates.
- Last action.
- Ability to recover/reopen/cancel an active batch when supported.

A one-line "Last action" message **does not replace** the batch/session system.

---

## Saved history/activity — mandatory

The app must preserve the automatic review/activity history.

Followers must have a visible saved-history/activity area comparable to Review, scoped to the relevant Followers/Mutuals workflow.

Do not replace the history table/list with only a "last action" label.

History should preserve useful events such as:
- opened
- reopened
- reviewed
- unconfirmed
- snoozed
- last section
- last decision
- last opened
- last reviewed

Export of automatic history must remain available when supported by the stable baseline.

---

## Relationship evidence rules

- Do not treat missing accounts in a partial HTML export as confirmed non-followers.
- JSON behavior from the stable baseline must not be changed casually.
- Relationship conclusions must respect the comparable-range / evidence safeguards already implemented.
- UI redesigns must never weaken evidence correctness.

---

## UX rules

- Primary visual direction is **dark**, not light.
- Avoid generic admin-dashboard styling.
- Redesigns may change layout and visual hierarchy, but **must not remove functionality**.
- Do not duplicate the same workflow in multiple modules.
- Each module owns its actions:
  - Review → Following
  - Followers → Followers
  - Mutuals → mutual followers
  - Pending → pending requests
- Do not add context-dependent global buttons that can trigger the wrong module.
- Keep Focus and review actions obvious and local to their section.

---

## Regression checklist before merge

Before any future build is merged to `main`, verify at minimum:

- [ ] Review still contains Following Focus.
- [ ] Revisar de nuevo 30 is visible and functional.
- [ ] Double Check 30 is visible and functional.
- [ ] Ver NO ME SIGUE revisados is visible and functional.
- [ ] Double Check and Recheck cycle reset controls exist.
- [ ] Followers has its own Focus workflow.
- [ ] Followers has its batch/session bar.
- [ ] Followers has visible saved history/activity.
- [ ] Mutuals has its own Focus workflow.
- [ ] Pending has only Pending actions.
- [ ] No cross-module Focus button appears in the wrong section.
- [ ] Focus cards show relationship-age/review context when available.
- [ ] Active batch can be recovered/resolved.
- [ ] Protected/reviewed/snoozed states are preserved.
- [ ] Relationship evidence safeguards are preserved.
- [ ] JSON import logic remains intact unless intentionally changed and tested.
- [ ] About / Legal / Version remain available.
- [ ] No duplicate DOM IDs.
- [ ] All scripts pass syntax validation.
- [ ] Existing saved local state remains compatible or migration is provided.

---

## 2026-09-29 — redesign lesson

During the v120.x UI experiments, several regressions were found:
- Followers controls were replaced with generic Focus buttons.
- Followers lost its batch/session presentation.
- Followers lost visible saved history.
- The second-review / Recheck / Double Check controls disappeared from the redesigned Review UI.
- A global/contextual Focus control could show actions from the wrong module.

These are now explicitly documented as **regressions that must not recur**.

The redesign may continue, but functionality must be preserved first and reorganized second.


## 2026-09-29 — mandatory module sidebars

The right-side **live sidebar is part of the functional UX contract**, not an optional decoration.

- **Review** keeps its existing right-side live panel.
- **Followers** must have its own right-side live panel with Followers/Mutuals-specific data.
- **Pending** must have its own right-side live panel with Pending-specific data.
- These sidebars should contain the module's live/session information such as last action, opened/reviewed counts, pending/resolved state, active batch, reopen counts, module-specific status, saved history/activity, and relevant quick actions.
- When Followers switches between **All Followers** and **Mutuals**, the same Followers sidebar may update its scope, but it must remain visible.
- Do **not** replace these sidebars with session/history cards inserted into the central workspace.
- The central workspace is for the module's focus controls, filters, tables and primary content; live tracking belongs in the right sidebar.
- A redesign that removes either the Followers or Pending sidebar is a regression.


### Recent activity parity across module sidebars

Review, Followers/Mutuals, and Pending must each expose a full **Recent activity** block in their right-side live sidebar.

At minimum, each module must show its own scoped metrics for:
- reviewed in the last 1 h and 3 h;
- opened in the last 1 h and 3 h;
- Focus activity in the last 1 h and 3 h;
- action count in the last 1 h and 3 h;
- reviewed today and in the last 24 h;
- opened today and in the last 24 h;
- batches today and in the last 24 h;
- protected/paused today as appropriate to the module;
- reopened today.

These counters must be **module-scoped**. Followers/Mutuals must not show Review or Pending activity, and Pending must not show Review or Followers activity.

A reduced sidebar that only shows last action + a few totals is a regression.


### Standard activity hierarchy for all three work sidebars

The right-side live panels for **Review**, **Followers/Mutuals**, and **Pending** must use the same primary activity hierarchy.

Required order, from top to bottom:
1. **Last action** — show exactly what was done and when it happened.
2. **Opened this session**.
3. **Opened today**.
4. **Opened in the last 7 rolling days**.
5. **Opened in the last 1 hour**.
6. **Opened in the last 2 hours**.
7. **Opened in the last 3 hours**.
8. **Module-scoped action history**.
9. Secondary module-specific state and controls.

“Opened” means profiles actually opened through logged open/focus/reopen actions; the same definition must be used across all three modules.

Followers may switch scope to Mutuals, but the hierarchy stays identical and only the data scope changes.

Do not replace this structure with different metric sets for each module.

### JSON detection diagnostic rule

The file-detection preview must never label a valid JSON file as invalid because only a truncated header was parsed.

- Full JSON must be read before using JSON.parse for validity.
- Header-only sampling may be used for HTML detection.
- “JSON inválido” is reserved for a full JSON document that actually fails parsing.
- Diagnostic/preview messaging must agree with the importer whenever the importer successfully parses the file.


### Explicit relative time for last action

The top card of the Review, Followers/Mutuals, and Pending sidebars must state the last action in explicit human relative time.

Required pattern:
- `ÚLTIMA ACCIÓN · hace 3 horas`
- `ÚLTIMA ACCIÓN · hace 5 días`
- `ÚLTIMA ACCIÓN · hace 12 minutos`
- `ÚLTIMA ACCIÓN · hace un momento`

Directly below it, show what was done. The exact date/time may remain as secondary text.

Do not show only an absolute timestamp or force the user to calculate how long ago the action happened.


#### Relative-time precision

The last-action relative timestamp must be precise enough to identify when the event happened, while still showing the exact date/time underneath.

Examples:
- `hace 7 min`
- `hace 1 h 23 min`
- `hace 5 h 04 min`
- `hace 2 días 3 h`
- `hace 1 semana 2 días`
- `hace 2 meses 5 días`
- `hace 1 año 2 meses`

For events under 24 hours, preserve minutes rather than rounding down to only whole hours.


## 2026-09-29 — Mutuals and non-followed Followers are separate workspaces

The Followers data must be partitioned into two distinct workspaces in the UI:

### Mutuals
Contains only followers that the user also follows (`iFollow === true`).

It must have its own:
- page/navigation entry;
- Focus 20 / 30 / 40;
- recommended/risk batches;
- filters and table;
- standardized right sidebar;
- last action, opened-session/time-window metrics and action history.

### Followers que no sigo
Contains only followers that follow the user but the user does not follow (`iFollow === false`).

It must have its own:
- page/navigation entry;
- Focus 20 / 30 / 40;
- recommended/risk batches;
- filters and table;
- standardized right sidebar;
- last action, opened-session/time-window metrics and action history.

Do **not** put Mutuals and followers the user does not follow in the same page behind an internal `Todos / Mutuos / No los sigo` selector.

Historical data may come from the same Followers export, but presentation, focus candidates, action history and live session scope must stay separated.

### Layout rule
Mutuals, Followers que no sigo and Pending use exactly one flexible central content column plus one right live sidebar on desktop. Never reserve sidebar width twice through nested padding/fixed-panel rules; doing so crushes the central content and is a regression.


## 2026-09-30 — Complete Instagram ZIP is the primary import workflow

The **primary** way to load Instagram data into IG Cleaner Pro is the complete `.zip` export downloaded from Instagram.

Required behavior:
- The Import page must present **Import complete Instagram export (.zip)** as the recommended/default path.
- The user should not need to unzip the export manually.
- ZIP processing happens locally in the browser; the archive is not uploaded to a server.
- Search recursively through folders inside the archive.
- Automatically identify and group every supported export, including:
  - Following;
  - all `followers_*` files;
  - Pending follow requests;
  - Recent follow requests;
  - Recently unfollowed profiles;
  - Blocked profiles;
  - other export categories explicitly supported by the app in the future.
- Following/Followers/Pending found in the ZIP must be loaded into their normal app workflows automatically.
- Additional supported exports must be analyzed and surfaced automatically rather than requiring the user to select them again.
- The ZIP route must reuse the **same format detection/parsers** as manual import. Do not maintain a second independent interpretation of Instagram data.
- Files may be nested in arbitrary folders; do not depend on one fixed Instagram folder path.
- Multiple Followers files must be combined automatically.
- Manual upload of individual JSON/HTML files remains available as an **advanced/alternative import path**, not the primary UX.
- Invalid/encrypted/unsupported archives must produce an explicit error without destroying the currently stored review state.


### ZIP fixture must be derived from a real export structure

The repository fixture at `tests/fixtures/instagram-export-sample.zip` must remain sanitized but structurally faithful to a real Instagram export.

For the 2026-09-30 reference structure:
- preserve the 13 real archive paths and nested folders;
- preserve JSON root types and key shapes;
- preserve the three `followers_*.json` split;
- preserve the real Pending / Recent / Blocked `label_values` schema;
- preserve ZIP STORE (method 0) when that is what the real export uses;
- include neighboring exports such as `following_hashtags.json` so regression tests prove they are ignored rather than misclassified.

The importer must be tested against both the sanitized fixture and the locally supplied real reference ZIP before a ZIP-import change is considered validated.

A real regression found during this validation: `following_hashtags.json` was initially misclassified as Following because of the filename substring. The ZIP classifier must only treat the actual Following account export as Following.

Validated reference counts on 2026-09-30: **11,785 Following / 21,824 Followers / 418 Pending**.


### ZIP-to-Pending synchronization is mandatory

When `pending_follow_requests` is found inside the primary Instagram ZIP import:

- parsed rows must be assigned to `pendingRequestsRaw`, persisted, and rendered immediately in the Pending workspace;
- the Pending workspace must visibly state that its current source came from the ZIP and show the number of loaded requests;
- the manual Pending file input is an alternative/replacement path only; it must not keep presenting `Sin archivo` as if no Pending source exists after successful ZIP import;
- ZIP import must reset stale Pending search/risk/age/view filters to a visible all-data state so imported records cannot appear missing because of an old filter;
- after global rebuild/filter routines run, Pending must be rendered again so later refreshes cannot leave a stale empty table;
- if Pending data exists but the current filters produce zero rows, the empty-state message must say that no rows match the filters rather than asking the user to upload `pending_follow_requests.json`.

The real 2026-09-30 reference ZIP contains exactly one `connections/followers_and_following/pending_follow_requests.json` file with **418** entries using the `label_values` schema.


## 2026-09-30 — Experience layer: Import Report, Command Center and Focus Session

These features improve execution speed without replacing the v119 engine or the module-specific workflows.

### Import Intelligence Report
After a complete Instagram ZIP is processed, Import must expose an operational report based on the current export.

At minimum show:
- Following;
- Followers;
- Mutuals;
- current accounts that do not follow back, respecting existing evidence safeguards;
- Followers the user does not follow;
- Pending;
- current critical-priority count;
- compatible extra-export records/files when available.

The report must provide direct navigation/actions into Review, Mutuals, Followers, Pending and/or Command Center. It must use the already parsed in-memory data and must not require the internal ZIP files to be uploaded again.

### Command Center live work queue
Home / Command Center must expose work that is actually available now rather than only static navigation cards.

It must include live candidate availability for:
- Review Focus;
- Recheck / Double Check;
- Mutuals;
- Followers the user does not follow;
- Pending.

If an active Focus batch exists, continuing that batch takes precedence over suggesting a new one. Starting a Command Center action must call the existing module-specific workflow; it must not create a second focus engine.

### Focus Session
A Focus batch may use a dedicated one-profile-at-a-time working surface.

Required behavior:
- preserve the existing active batch as the source of truth;
- show `resolved / total` progress and remaining count;
- show username plus relationship/review context already known by the app;
- show saved profile-history context when available;
- allow opening the current profile and reopening unresolved profiles;
- support individual decisions without automatically applying one decision to the entire batch;
- Review / Mutuals / Followers support Reviewed, Protect, Keep/Conserve, Snooze and the existing secondary decision types where applicable;
- Pending supports Still pending, Accepted, Reviewed, Snooze and the existing secondary decision types where applicable;
- “Next without marking” must leave that profile unresolved;
- resolving one profile must prune only that profile from the active batch;
- finishing all profiles must leave the active batch empty and show a session summary;
- closing early must preserve unresolved active-batch state so the session can be recovered;
- the legacy/classic batch confirmation UI remains available as a fallback.

The Focus Session is a new working surface over the existing v119/v120 batch state, not a replacement for module state/history or evidence logic.

### Regression found during v120.19 validation
`autoCleanGarbageStates()` referenced the nonexistent `savePendingSnooze()` helper. The correct persisted-state helper is `savePendingSnoozeMap()`.

### v120.19 real-export validation
Validated locally against the supplied 2026-09-30 Instagram ZIP:
- 11,785 Following;
- 21,824 Followers;
- 418 Pending;
- 11,087 Mutuals;
- 698 current no-follow-back rows under the app's current evidence rules;
- 10,737 Followers the user does not follow;
- 27 critical-priority rows;
- Import Report visible after ZIP processing;
- Command Center work queue populated from live candidate functions;
- Pending remained 418 visible rows after ZIP import;
- Focus Session individual-resolution smoke tests passed for Review, Mutuals, Followers and Pending;
- no page errors or console warnings in the final browser smoke test;
- 0 duplicate DOM IDs;
- all 12 inline scripts pass JavaScript syntax validation.


## 2026-10-03 — v120.20 ZIP HTML/JSON parity

- Source baseline: v120.19 experience upgrade.
- Complete Instagram ZIP remains the primary import workflow.
- ZIP import now activates the HTML relationship-evidence safeguards from the files found inside the ZIP itself, instead of depending on the manual Followers file input.
- JSON import/parsing behavior is intentionally unchanged.
- Manual JSON/HTML uploads remain an advanced alternative path.
- Structural validation: all inline scripts pass syntax validation and no duplicate DOM IDs were found.

## 2026-10-05 — Infrastructure / cloud audit

Added `docs/INFRASTRUCTURE_AUDIT.md`.

The current local-only architecture is an intentional privacy property: Instagram exports stay in the browser and no backend is required. Supabase/Google cloud must therefore remain optional future architecture, not a default dependency. Near-term infrastructure gaps are CI, update/distribution design, centralized privacy documentation and browser-storage migration/versioning.

## 2026-10-05 — Michel's Lab parent/child governance contract

Added the repository-level Michel's Lab governance declaration:

- `.michelslab/project.yml` identifies `michels-lab/Michel-Software-Standards` as the shared standards authority.
- `MICHELS_LAB_PROJECT.md` documents the human-readable reporting contract.
- App-specific implementation evidence remains in this repository.
- Reusable/cross-app decisions are promoted to the master standards repository.
- The master repository polls child status centrally; this repository receives no credential that can write to the master.
- Secret values remain prohibited from both repositories.


## 2026-10-05 — Android Companion v120.28 native rebuild

- Replaced the ultra-minimal v120.27 Android prototype after the first distributed APK was only ~25 KB and failed to launch reliably on the target phone.
- v120.28 uses a conventional Android app structure with AppCompat, Material Components, RecyclerView, XML layouts, theme resources, launcher resources and bottom navigation.
- Android UX is intentionally different from Desktop: Focus 20/30/40 is shown as a one-profile-at-a-time checklist instead of opening many browser tabs.
- Opening a profile records an `opened` / `reopened` event; it does not by itself mark the profile reviewed.
- Completing the entire checklist requires explicit confirmation before the batch and profile states become reviewed.
- Review events preserve source device (`android` or `desktop`) and remain distinct from Audit events.
- Audit includes quick access to the latest reviewed/opened profiles by Android or Desktop and records subsequent audit activity separately.
- Supabase URL + publishable key remain app configuration; users only see email OTP login.
- Sync tokens are excluded from Android backup/device-transfer rules.
- Android applicationId for beta debug builds uses `.beta`, allowing the v120.28 beta to coexist with an older installed build during validation.
- GitHub Actions build run 37378481902 completed successfully after the resource-string correction.
- Generated APK size: 5,911,264 bytes; archive contains Material/AndroidX/runtime resources rather than the previous minimal shell.
- APK SHA-256 from the successful build artifact: `30f5a48715279f419ae2610986ef28dbc6ed49bcc6f91bee1abceb513ca4898c`.
- Remaining validation before calling Android production-ready: install/launch on the target phone, OTP login on-device, Focus Desktop → Android round-trip, Android batch completion → Desktop review projection, and Audit origin verification.


## 2026-10-05 — Android v120.29 full Workspace

- Added a fourth Android module: **Workspace**, loaded by default.
- Embedded the complete Desktop workspace HTML inside the APK so Android exposes Home/Command Center, Review, Mutuals, Followers, Pending, Import, Insights, Changes, Vault, Health and About rather than only Focus/Audit/Account.
- Kept Focus, Audit and Account as native Android surfaces optimized for mobile.
- Desktop-style multi-profile Focus actions inside Workspace are redirected to native Mobile Focus so Android continues opening one Instagram profile at a time.
- Added Android WebView file chooser support so ZIP/JSON/HTML imports can be selected from the phone.
- Added Android bridge hooks for Instagram links and portable HTML exports.
- Added session bootstrap so the embedded Workspace can share the authenticated Supabase session/device identity with the native shell.
- Corrected system-bar insets so the toolbar no longer renders under the Android status bar.
- Android version bumped to 120.29.
- GitHub Actions run 37387118838 completed successfully.
- Verified compiled APK: 6,880,075 bytes, 904 entries, embedded `assets/ig_cleaner_workspace.html` = 1,670,732 bytes.
- APK SHA-256 from validated artifact: `ae6a02abd26c3cc09f9b735b162f4008c6e6a56c385d8b7a092312e50f3de30a`.
- Remaining device validation: install/launch on target phone, mobile ZIP import, Workspace navigation, Desktop ↔ Android Focus round-trip and export flow.


## 2026-10-05 — LIMÓN handoff: Android full workspace v120.29

### Estado actual
- Desktop estable/sincronizable: v120.27 con Supabase + OTP, Audit cross-device y Focus congelado/sincronizable.
- Android v120.28 fue una reconstrucción nativa Material que ya abre y compila, pero el usuario la rechazó como producto final porque seguía siendo un companion reducido y no exponía la amplitud funcional de la app Desktop.
- La dirección corregida es **IG Cleaner completo en Android**, no un companion recortado.
- Rama activa: `android-full-workspace-v120.29`.
- v120.29 conserva Focus / Audit / Cuenta como superficies Android nativas y añade **Workspace** como acceso al motor completo de Desktop.
- El Workspace empaqueta el HTML oficial de Desktop desde `desktop/` mediante Android Gradle `sourceSets`, evitando mantener una segunda copia funcional del motor.
- Navegación móvil actual: Workspace / Focus / Audit / Cuenta.
- Workspace carga el motor Desktop dentro de WebView con JavaScript, DOM storage, file access y bridge Android.
- El selector `<input type="file">` del Desktop abre el file picker Android, permitiendo importar ZIP/JSON/HTML desde el teléfono.
- Los enlaces de Instagram se enrutan a la app de Instagram cuando está instalada.
- Aperturas masivas desde el Workspace se redirigen/bloquean en Android a favor del flujo Focus de un perfil por vez.
- El bridge Android ya contempla transferencia de sesión/configuración, exportaciones hacia Descargas e integración con Focus nativo.
- Se corrigió el solapamiento visual con status bar usando WindowInsets.
- Se consolidó una sola implementación de Workspace tras detectar duplicaciones de variables/imports/insets durante el desarrollo.

### Validación
- GitHub Actions run `37388962937`: `gradle :app:assembleDebug` **SUCCESS**.
- El APK generado incluye el HTML Desktop oficial empaquetado como asset.
- Artifact ZIP de Actions: ~6.8 MB; APK inspeccionado previamente: ~7.8 MB.
- El Desktop HTML empaquetado pesa ~1.67 MB.
- El build incluye Material Components, AndroidX, RecyclerView, XML layouts, launcher resources, Workspace WebView, Focus, Audit y Cuenta.

### Release / ramas
- `v120.27`: pre-release publicada; primera sync Desktop ↔ Android.
- `v120.28`: pre-release publicada; app Android nativa abre, pero funcionalmente quedó demasiado reducida respecto a Desktop.
- `v120.29`: **todavía NO publicada ni fusionada a main** al momento de este handoff.
- No llamar v120.29 “lista” hasta instalarla en el teléfono objetivo y comprobar el Workspace real.

### Pendientes inmediatos para el siguiente chat
1. Eliminar/ignorar cualquier asset duplicado/obsoleto de Workspace que no sea el HTML oficial empaquetado desde `desktop/`.
2. Actualizar About/strings Android de v120.28 → v120.29 donde aún quede identidad vieja.
3. Revisar el workflow Android para que no quede acoplado innecesariamente a una sola rama temporal.
4. Instalar el APK v120.29 en el teléfono objetivo y verificar:
   - arranque sin crash;
   - status bar/insets correctos;
   - Workspace visible y navegable;
   - módulos Desktop disponibles: Home/Command Center, Review, Mutuals, Followers, Pending, Import, Insights, Changes, Vault, Health, About;
   - selector de ZIP desde Android;
   - persistencia de datos del Workspace;
   - OTP/sesión Android;
   - Focus Desktop → Android;
   - finalización Android → revisión visible en Desktop;
   - Audit con origen Android/Desktop.
5. Solo después de esa validación: merge a `main` y release formal `v120.29`.

### Decisión de producto
Android debe ofrecer el mismo producto/datos que Desktop, pero no necesariamente la misma interacción. La diferencia intencional principal es Focus: Desktop puede abrir múltiples perfiles; Android usa checklist y apertura uno-a-uno. No volver a reducir Android a una app de solo Focus/Audit/Cuenta.


## 2026-10-05 — LIMÓN handoff — Android full workspace v120.29

### What changed in this work session
- v120.27 established the first Desktop ↔ Android sync architecture with Supabase, email OTP authentication, device-aware review/audit events and frozen Focus batches.
- v120.27 Android was rejected as a real product build after the distributed APK was only ~25 KB and failed to launch reliably on the target phone.
- v120.28 rebuilt Android as a conventional Material/AppCompat application. GitHub Actions compiled successfully and the app launched on-device, but user validation found that it exposed only the companion surfaces and did **not** provide the feature breadth of Desktop.
- v120.29 therefore changes the Android product model from “small companion” to **full Android workspace + native mobile tools**.

### v120.29 current architecture
- Branch: `android-full-workspace-v120.29`.
- Android version metadata: `versionCode 12029`, `versionName 120.29`.
- The official Desktop HTML under `desktop/` is packaged into the Android APK through the Android Gradle main asset source set.
- Android starts on a **Workspace** tab that loads the real Desktop app in a WebView instead of reproducing its modules separately.
- Desktop surfaces available through Workspace include the existing Home/Command Center, Review, Mutuals, Followers, Pending, Import, Insights, Changes, Vault/exports, Health, About and other current Desktop modules.
- The Android bottom navigation also keeps native **Focus**, **Audit** and **Cuenta** surfaces because those workflows benefit from mobile-specific interaction.
- Native Focus opens one Instagram profile at a time and uses a checklist; opening and reviewing remain distinct events.
- Native Audit preserves source-device provenance and does not rewrite the original review timestamp.
- Cuenta uses the same email OTP / Supabase session as Desktop; end users do not enter backend URLs or keys.
- Workspace bootstrapping transfers the Android session/device identity into the embedded Desktop engine.
- Android intercepts Instagram links and routes them to the Instagram app/browser.
- Desktop multi-profile opening is redirected/limited on Android so bulk browser-tab behavior does not become the mobile workflow.
- Android file chooser support allows the embedded Desktop importer to request files from the phone.
- Workspace export bridge can save generated HTML exports into Android Downloads.
- System-bar insets were corrected so app content no longer renders underneath the Android status/navigation bars.

### Backend/privacy boundary
- Supabase is now an implemented backend for **sync metadata/state**: devices, Focus batches/items, audit events and projected profile review state.
- Authentication is email OTP.
- Row Level Security is enabled by the app schema; clients use only the publishable key.
- Raw Instagram ZIP/JSON/HTML export contents remain local to the client workflow and are not intentionally uploaded as part of the sync contract.
- Review metadata may sync across Desktop and Android; raw export backup is a separate future decision and is not implied by current sync.

### Validation at chat close
- GitHub Actions run `37388962937` on `android-full-workspace-v120.29` completed **SUCCESS**.
- The final successful build occurred after consolidating duplicate Workspace implementations, restoring the loading indicator and fixing root window insets.
- The Android build artifact `ig-cleaner-companion-debug` was produced by that run.
- The full Workspace uses the official Desktop file `desktop/ig_cleaner_pro_v120_27_synced_companion.html` as the packaged engine.
- No v120.29 GitHub Release has been published yet.

### Known pending work / next-chat starting point
1. Remove the obsolete duplicate `android/app/src/main/assets/ig_cleaner_workspace.html` file if still present; Gradle now packages the official `desktop/` asset directly.
2. Update About/product text that still identifies Android as v120.28 where applicable.
3. Make the Android companion CI trigger reusable/generic instead of branch-specific to v120.29.
4. Update `README_SYNC.md` fully for the current OTP + full-workspace architecture.
5. Install the final v120.29 artifact on the target phone and validate:
   - cold launch;
   - Workspace renders Desktop modules;
   - status-bar inset;
   - Android ZIP/file chooser import;
   - OTP/session persistence;
   - Desktop → Android Focus round-trip;
   - Android completion → Desktop reviewed state;
   - Audit device provenance;
   - Workspace HTML export to Downloads.
6. Only after those checks, merge `android-full-workspace-v120.29` to `main` and publish GitHub pre-release `v120.29`.
7. Do not modify the stable Desktop import/JSON parsing semantics while finishing Android parity.

### Handoff rule
The next chat should continue from this section instead of reconstructing the Android work from screenshots or older v120.27/v120.28 assumptions.

## 2026-10-05 — Android v120.29 single Workspace asset hardening

- Resumed from handoff trigger **LIMÓN** on `android-full-workspace-v120.29`.
- Inspected validated CI artifact from run `37388962937` and found two embedded Workspace assets:
  - `assets/ig_cleaner_pro_v120_27_synced_companion.html`
  - `assets/ig_cleaner_workspace.html`
- Both files were byte-identical: 1,670,732 bytes each, SHA-256 `cc9d3cbe83a453d20e7bd525af2a22f80e8be826d61d468df053b68efb320862`.
- Root cause: Android's default asset source remained active while `../../desktop` was added with `assets.srcDir(...)`, so Gradle packaged both the Android copy and the Desktop copy.
- Changed the Android source set to `assets.setSrcDirs(listOf("../../desktop"))` so the packaged Workspace has one source of truth: the official Desktop HTML.
- Confirmed Android user-facing version/About strings already report **v120.29 Beta**; no remaining v120.28 product text was found in the active Android files checked.
- Confirmed Android CI branch matching is generalized to `android-*`.
- Hardened Android CI to inspect the built APK and fail unless:
  - the official Desktop Workspace asset is present;
  - its packaged size is greater than 1.5 MB;
  - the obsolete duplicate `assets/ig_cleaner_workspace.html` is absent.
- CI workflow now also triggers when its own workflow file changes.
- Desktop parsers, JSON import behavior, HTML evidence safeguards, Focus determinism and sync semantics were not modified by this cleanup.

### CI revalidation after single-asset cleanup

- Hardened Android CI run `37390702783` completed **SUCCESS** on commit `8cbd0f048453d87283e03ae7ae67ebb885314421`.
- Workflow artifact: `ig-cleaner-companion-debug` (artifact id `11380688614`).
- Extracted APK size: **6,880,202 bytes**.
- APK SHA-256: `bc706c76857a18a5fdfce3ffafa9a3edfe01188c952edc4c57667a86529397d9`.
- APK inspection confirms exactly one IG Cleaner Workspace asset:
  - `assets/ig_cleaner_pro_v120_27_synced_companion.html` — 1,670,732 bytes.
- Obsolete duplicate `assets/ig_cleaner_workspace.html` is no longer packaged.
- Current release gate: device validation remains required before merging to `main` and publishing v120.29 pre-release.

## 2026-10-06 — GitHub Copilot agent delegation

Added repository-level Copilot instructions and custom App Maintainer, QA Regression and Release Manager agents. The contracts preserve the canonical Desktop engine/workflows, Android parity requirements, local raw-export privacy boundary, Supabase workflow-metadata/RLS model, Focus/opened/reviewed semantics and device provenance.

Purpose: delegate bounded implementation, regression checks and release preparation to repository agents so cross-project ChatGPT work can focus on product decisions and coordination.

No product behavior, schema, version or release artifact changed in this infrastructure-only update.

## 2026-10-06 — ChatGPT-ready task intake

Added `.github/ISSUE_TEMPLATE/chatgpt-task.yml` so new implementation/audit tasks can capture the desired outcome, evidence, scope, acceptance criteria, required validation and release permission up front.

Purpose: reduce repeated context reconstruction in future ChatGPT sessions and make repository work resumable from a bounded GitHub Issue without changing product behavior.
\n

## 2026-10-06 — CI and distribution hardening

Added a unified repository CI gate for the real Desktop/local-Web and Android product paths.

Desktop CI now checks:
- full-document JSON parsing contract;
- local HTML/raw import pipeline;
- Review / Followers / Mutuals / Pending workflow presence;
- stable localStorage and IndexedDB identifiers;
- full-backup controls;
- duplicate static DOM IDs;
- inline JavaScript syntax;
- sanitized Instagram ZIP fixture structure.

Android CI builds the real debug app and verifies exactly one packaged Workspace asset.

Added `release/distribution-manifest.json` and `docs/UPDATE_AND_STATE_MIGRATION.md` to define the browser-state schema, migration rules, checksum requirements and safe Desktop/Android distribution policy.

Legacy version-specific release workflows no longer publish from a qualifying push to `main`. v120.29 additionally requires explicit manual `publish=true`. Release publication remains separate from CI/build success and real-device gates.

### Validation evidence

Pull-request CI run `37507759707` completed **SUCCESS** on branch HEAD `86e9e01038e779f9b3520efbb565924c5e75c854`.

Validated:
- Desktop local-app contract;
- full-document JSON parsing and local import surface;
- persistent localStorage / IndexedDB compatibility markers;
- required Review / Followers / Mutuals / Pending workflows;
- inline JavaScript syntax and static DOM ID uniqueness;
- repaired auditable sanitized Instagram export fixture;
- Android debug build;
- exactly one embedded Workspace asset.

No release publication was authorized or performed.

## 2026-10-06 — Official IG Cleaner Pro product identity adoption

Implemented the Michel's Lab canonical **Option 3 — stacked layers + sparkle** identity from `michels-lab/Michel-Software-Standards/shared-assets/product-logos/ig-cleaner-pro`.

Adopted surfaces:
- vendored canonical app-icon, mark and lockup SVGs under `branding/ig-cleaner-pro/`;
- Desktop/local-Web favicon/shortcut identity using the official app icon;
- Desktop startup splash using the official app icon;
- Desktop rail/in-app branding using the official transparent mark;
- Desktop About using the official lockup;
- Android adaptive launcher using the official mark over the canonical dark-blue background;
- Android startup/window splash;
- Android toolbar mark;
- Android Workspace loading surface;
- Android About dialog mark;
- Android product display name aligned to **IG Cleaner Pro**.

The Desktop artifact remains self-contained: runtime surfaces embed the canonical SVGs as local data URIs and do not hotlink the standards repository.

Added `tests/branding-contract.py` and wired it into unified CI to guard canonical asset presence, launcher/splash/About references and removal of the obsolete IG/check-style active branding.

**Validation status:** implementation complete; PR Desktop + Android CI must pass before Issue #6 is closed.

### Branding validation complete

Pull-request CI run `37512776514` completed **SUCCESS** on functional/test commit `da3021660ea83614c50f7adf7584b3f12b1fba48`.

Validated:
- Desktop local-app regression contract;
- official branding contract for vendored canonical SVGs and active Desktop/Android references;
- Desktop inline JavaScript syntax after splash integration;
- sanitized Instagram fixture contract;
- Android debug build with the official adaptive launcher/startup resources;
- exactly one embedded Workspace asset.

The only later branch change is this documentation entry. No sync/auth/review data model change and no release publication occurred.

## 2026-10-06 — Stable GitHub release v120.29 published

Published/refreshed **v120.29** as a normal GitHub Release (not a prerelease) after official branding adoption and hardened CI passed.

Release validation workflow: `37516998786` — **SUCCESS**.

Published assets:
- `IG-Cleaner-Pro-v120.29-Desktop.html` — self-contained Desktop/local-Web app;
- `IG-Cleaner-Pro-v120.29-Android-beta.apk` — Android beta companion;
- `IG-Cleaner-Pro-logo.svg` — official product icon source;
- `SHA256SUMS.txt` — integrity hashes for all distributed assets.

The release is stable for the Desktop/local-Web product. Android remains explicitly beta pending target-device and production-store validation. No claim of Google Play/production-device validation was made.

## 2026-10-06 — Intelligent Michel's Lab brand-adoption guidance

Repository instructions now explicitly route logo, launcher, splash/startup and About work through the Michel-Software-Standards Product Identity Standard and Brand Adoption Playbook.

The required interpretation is structural integration rather than sticker placement: replace active legacy identity, adapt canonical geometry to the existing product design language, preserve unrelated behavior, validate the build, and keep release publication separate unless explicitly authorized.



## 2026-10-06 — v120.34 canonical candidate consolidation

### Release/version reconciliation
- Consolidated active work onto `release/v120.34`; this branch is based on current `main` and is the authoritative v120.34 candidate.
- Next release target is exactly `v120.34`; GitHub prerelease must be false.
- No v120.34 release has been published from this work.
- Publication remains explicitly gated; validation workflows do not publish.

### Canonical identity / About
- Confirmed the master identity is stacked layers + upper-right sparkle; the old rounded-square IG monogram is legacy/rejected.
- Child SVG identity copies match the master canonical assets.
- Vendored the canonical Michel Duarte portrait byte-for-byte at `desktop/assets/michel_duarte_avatar.jpg` (git blob SHA `18fe1a68722850c3d8f918dc0799f46ffeb6dbaf`).
- Vendored the finalized Michel's Lab About lockup byte-for-byte at `desktop/assets/michels-lab/official-lockup.png` (git blob SHA `7fd48093968b31ddacd3098f5b15d962de580652`).
- Removed the embedded base64 portrait from Desktop About and linked the canonical assets instead.
- Unified visible Desktop release identity from stale UI 120.26/120.27 labels to UI v120.34.
- Desktop distribution is now a ZIP/bundle so the external canonical About assets are never omitted.

### Android repair and Focus autonomy
- Restored missing Android resource/dependency parity required by the current native shell.
- Android build again compiles with Home / Review / Focus / Activity / Profile resources.
- Restored native Android Focus creation for Review, Mutuals, Followers-you-don't-follow and Pending Requests.
- Android supports Focus 20 / 30 / 40, freezes the selected usernames in shared Supabase batch tables and refuses unsafe creation when historical review state has not synchronized.

### CI evidence
- Run `37561825709`: Desktop contract **SUCCESS** and Android build + embedded Workspace **SUCCESS**.
- Run `37559946743`: Android companion **SUCCESS**.
- Validation after the Android Focus-autonomy restoration is required before this candidate is handed off as final.
- Physical-device/round-trip testing is still a manual gate and is not claimed as completed.

### Release safety
- The historical v120.34 publisher from the divergent `release-v120.34` branch builds a debug/`.beta` APK while labeling the GitHub release stable; that workflow is not acceptable as the final stable publisher.
- A stable Android v120.34 publication requires a real release artifact with signing continuity; otherwise Android stable publication remains blocked.


## 2026-10-06 — v120.34 final candidate validation

- Reconciled the candidate onto `release/v120.34`; the divergent `release-v120.34` line is marked superseded and must not publish.
- Restored Android native Focus creation for Review, Mutuals, Followers-you-don't-follow and Pending in sizes 20/30/40.
- Restored the v120.30 Desktop sync bridge, including legacy-review normalization, list snapshots and complete workspace review-state publishing. This directly protects already-reviewed profiles from reappearing as unresolved merely because Android has only raw relationship lists.
- Preserved the Android system-bar inset hotfix so Samsung gesture/3-button navigation does not clip the bottom navigation.
- Replaced the embedded About portrait with the exact canonical Michel Duarte asset and added the finalized Michel's Lab production lockup.
- Added a centralized local-first privacy surface/documentation and explicit retention/deletion boundary.
- Added CI regression contracts for canonical branding/About assets, full sync bridge, privacy/data handling, Android Focus autonomy and navigation insets.
- Final consolidated CI run `37562844481`: **SUCCESS** across Desktop contract, sanitized fixture, branding, privacy, Android UX/Focus contract, distribution manifest, Android build and embedded Workspace verification.
- Android companion runs after the relevant functional changes also passed, including `37562748629`, `37562402633` and `37562024494`.
- Manual physical-device/Desktop round-trip remains pending and is not represented as completed.
- v120.34 has **not** been published by this work.
- Stable Android publication remains blocked until a real release artifact/signing path is established; do not relabel a debug `.beta` APK as stable.


## 2026-10-06 — Persistent Android production signing

Decision:
- Stable Android releases use one persistent signing identity for `com.michelslab.igcleaner`.
- Debug builds remain isolated as `com.michelslab.igcleaner.beta`.
- Normal IG Cleaner Pro GitHub releases must include the latest validated signed Android APK once signing requirements are configured.

Implementation:
- Added environment-backed production signing in `android/app/build.gradle.kts`.
- Release tasks fail before packaging if the four production signing inputs are missing.
- Added `release/android-signing.json` with the public certificate identity/fingerprint.
- Added `docs/ANDROID_SIGNING.md` with backup and GitHub Secrets procedure.
- Added `tests/android-signing-contract.py`.
- CI now smoke-tests `assembleRelease` using an ephemeral disposable CI keystore.
- The v120.34 release workflow now builds, verifies and attaches `IG-Cleaner-Pro-Android-v120.34.apk` after validating package ID, version and signer fingerprint.
- Added `*.jks` / `*.keystore` exclusions so private signing material cannot be accidentally committed through normal workflows.

Production signing identity:
- alias: `ig-cleaner-pro`
- certificate SHA-256: `99C1DD7B0ED32B758AFAD253A774D85DC7A4481990342B5D09B54B9DCCA84F33`
- valid until: 9999-12-31 (practical non-expiring maximum)

Secret boundary:
- No production keystore bytes or signing passwords are stored in Git.
- Required repository secret names are `IGC_ANDROID_KEYSTORE_B64`, `IGC_ANDROID_KEYSTORE_PASSWORD`, `IGC_ANDROID_KEY_ALIAS`, and `IGC_ANDROID_KEY_PASSWORD`.

Validation status:
- GitHub Actions run `37568540656` — **SUCCESS**.
- Desktop/state/branding/privacy/signing contracts — PASS.
- Android debug build + embedded Workspace verification — PASS.
- Signed `assembleRelease` smoke test with ephemeral CI keystore — PASS.
- Release APK package identity verified as `com.michelslab.igcleaner` / `12034` / `120.34` — PASS.
- Real-phone validation remains separate and must not be claimed from CI.


## 2026-10-07 — v120.34 signed Android release closeout

Release state:
- **v120.34** is published as a normal GitHub release (`prerelease=false`).
- Final publisher run `37574744462` completed **SUCCESS**.
- Stable Android artifact: `IG-Cleaner-Pro-Android-v120.34.apk`.
- Stable Desktop artifact: `IG-Cleaner-Pro-Desktop-v120.34.zip`.
- Checksums, privacy document and official product logo are attached to the same release.

Production signing:
- package: `com.michelslab.igcleaner`;
- versionCode/versionName: `12034 / 120.34`;
- alias: `ig-cleaner-pro`;
- certificate SHA-256: `99C1DD7B0ED32B758AFAD253A774D85DC7A4481990342B5D09B54B9DCCA84F33`;
- certificate validity: `9999-12-31`;
- GitHub Actions signing secrets configured and successfully consumed;
- private signing material remains outside Git.

Release verification:
- production keystore restoration — PASS;
- signer identity verification — PASS;
- signed `assembleRelease` — PASS;
- stable package/version verification — PASS;
- exact signer fingerprint verification — PASS;
- release bundle verification — PASS;
- GitHub release publication — PASS;
- Android asset presence verification — PASS.

CI note:
- two earlier publisher attempts failed only because the verification script assumed an older `apksigner` output label/field layout.
- PR #16 and PR #18 corrected the verifier.
- the APK and FINAL-9999 signing identity themselves were valid; the final publisher passed end-to-end.

Governance:
- v120.34 is closed as the current stable baseline.
- next development/release target is **v120.35**.
- v120.34 authorization must not be reused for v120.35.
- physical-device validation remains separate from repository/CI evidence.


## 2026-10-07 — v120.35 infrastructure, RLS and synchronized-data privacy

Stable baseline:
- v120.34 remains the current published stable release.
- v120.35 is development only until explicit release authorization is given.
- FINAL-9999 Android signing identity is unchanged.

Generic release publisher:
- Added `.github/workflows/release.yml` as the canonical governed publisher for v120.35+.
- Version/tag come from `.michelslab/release-request.json`.
- Dynamic Desktop/Android artifact names come from manifest templates.
- The publisher validates explicit authorization, next-release target, Desktop/Android version parity, regression contracts, production signer fingerprint, stable package identity and normal/non-prerelease channel.
- Historical `.github/workflows/release-v12034.yml` remains manual/closed.

Supabase RLS:
- Added `supabase/tests/rls_isolation.sql` with 35 pgTAP assertions across all seven sync tables.
- Added `tests/rls-contract.py` and a dedicated CI job that starts local Supabase, applies `supabase/schema.sql`, runs the cross-user RLS suite and stops the stack.
- The live Supabase project was also checked transactionally with two temporary JWT subjects; user 2 saw only its own temporary device row. Transaction rolled back.
- Live policy inventory confirms CRUD policies are constrained by `auth.uid() = user_id`.
- Supabase security advisor returned no RLS exposure finding. A separate Auth warning remains for leaked-password protection being disabled.

Cloud data export/delete:
- Desktop Privacy now exposes **Exportar datos de nube** and **Borrar datos de nube**.
- Android Account now exposes **Export synchronized cloud data** and **Delete synchronized cloud data**.
- Export reads every RLS-visible row from devices, audit_events, focus_batches, focus_batch_items, profile_state, list_snapshots and workspace_state, with pagination, into `ig-cleaner-cloud-export-v1` JSON.
- Delete removes synchronized rows in FK-safe order under the authenticated user's RLS session.
- Cloud deletion does not delete the original Instagram ZIP/JSON/HTML export or independent Vault/file backups.
- Both clients sign out after cloud deletion so automatic sync cannot immediately re-upload remaining local state.

Version identity:
- Desktop visible UI: v120.35.
- Android versionCode/versionName: 12035 / 120.35.
- Android package stays `com.michelslab.igcleaner`; debug stays isolated with `.beta`.
- Desktop legacy filename/localStorage identifiers are preserved because they are compatibility identifiers, not visible release identity.

Validation status:
- Implementation complete on branch `development/v120.35-infra-privacy`.
- Full current-head PR CI is required before merge.
- Physical-device validation of Android privacy/download flows remains separate evidence.


### RLS performance hardening
- Applied Supabase migration `optimize_rls_policies_v12035` to all seven synchronized tables.
- Policies are now explicitly `TO authenticated` and compare ownership using `(select auth.uid()) = user_id`.
- Data semantics did not change; no application rows were deleted or rewritten.
- Supabase Performance Advisor: **28 Auth RLS Initialization Plan warnings → 0**.
- Live transactional smoke after migration: authenticated user 1 saw exactly 1 own temporary row and 0 foreign temporary rows; transaction rolled back.
- Remaining advisor items are unrelated to row isolation: leaked-password protection is disabled in Auth, and one unused-index notice is informational.


### v120.35 current-head validation state
- PR #20 head validation was requested repeatedly on GitHub Actions.
- GitHub Actions did **not** execute any workflow steps on the current head: Desktop, Android and Supabase jobs terminated before runner steps/logs existed. Re-running failed jobs produced the same zero-step result. This is an external runner/Actions blocker, not a passing or failing application test result.
- CI trigger policy was hardened to avoid duplicate `push` + `pull_request` runs on development branches and now uses concurrency cancellation for superseded PR runs.
- Current-head Desktop static validation via repository content: 16 inline scripts parsed successfully, 0 duplicate static DOM IDs, required v120.35/privacy/sync tokens present.
- Current-head Android structural validation: `MainActivity.java`, `SyncApi.java`, Gradle Kotlin and modified XML resources have balanced lexical/tag structure; this is **not** a substitute for `assembleDebug`.
- Live Supabase post-migration cross-user check: user 2 affected 0 user-1 rows across all seven synchronized tables for UPDATE attempts; temporary rows were transactionally rolled back.
- Supabase Performance Advisor after migration: 0 Auth RLS Initialization Plan warnings; one informational unused-index notice remains.
- Merge remains blocked until same-SHA executable CI/build evidence is available.


## 2026-10-07 — v120.35 direct validation while GitHub runners are unavailable

GitHub Actions:
- PR #20 head CI run `37696174790` failed before any runner step executed.
- retry attempt 2 reproduced the same pre-run failure for Desktop, Android and Supabase jobs;
- job payloads contain no steps and job log blobs do not exist;
- therefore this is treated as a runner/platform/account execution blocker, not as a failed product assertion;
- PR #20 remains Draft and must not merge until executable same-SHA CI passes.

Direct exact-branch validation:
- all 16 inline Desktop scripts parse successfully;
- 0 duplicate static DOM IDs;
- v120.35 identity, privacy, generic publisher and RLS contract sweep passes;
- targeted corrected sweep: 11/11 PASS;
- Android Java/Gradle delimiter structure passes;
- modified Android XML structure passes.

Live Supabase RLS behavioral evidence:
- rollback-only transaction seeded user 1 and user 2 data across all seven synchronized tables;
- authenticated user 2 saw exactly one own seeded row in every table;
- UPDATE attempts against user 1 affected 0 rows in all seven tables;
- DELETE attempts against user 1 affected 0 rows in all seven tables;
- authenticated own-row INSERT succeeded;
- transaction rolled back, leaving no test rows behind.

Advisor state after the optimized RLS migration:
- Security Advisor: no RLS exposure finding; one unrelated warning remains for leaked-password protection disabled;
- Performance Advisor: 0 Auth RLS Initialization Plan warnings; only the informational unused `audit_events_user_device_idx` notice remains.


## 2026-10-07 — v120.35 release-contract fix and CI minute protection

Release-contract regression found and fixed:
- the generic publisher itself was version-agnostic, but `tests/release-publisher-contract.py` and the CI manifest check still required the old closed v120.34 request state;
- an explicit v120.35 authorization would therefore have caused validation to fail at release time;
- contracts are now state-aware: they accept either the closed current-stable request or an explicitly authorized request that exactly matches `releasePolicy.nextRelease`;
- Android signing contract now derives the expected candidate version/code from `releasePolicy.nextRelease`;
- privacy contract derives the current stable Desktop artifact from the distribution manifest instead of hardcoding v120.34;
- simulated closed v120.34 request + authorized v120.35 request validation: PASS.

CI usage hardening:
- heavy Desktop / Android / Supabase jobs are skipped while a PR is Draft;
- `ready_for_review` explicitly triggers the full CI gate;
- this prevents long-lived Draft PR edits from repeatedly consuming GitHub-hosted runner minutes.

Final runner probe:
- PR #20 was marked Ready for review on head `e5a49aa55053599636a7c55d91df7b39df7207b9`;
- run `37702842845` created Desktop, Android and Supabase jobs;
- all three terminated before any step started and expose `steps: []`;
- PR #20 was returned to Draft;
- merge remains blocked pending a real same-SHA runner execution.

## 2026-10-07 — Master-first About governance synchronization

- Verified current master `michels-lab/Michel-Software-Standards` `standards/ABOUT_STANDARD.md`, `standards/PRODUCT_IDENTITY_STANDARD.md`, `AGENTS.md` and `brand/developer-profile.json` require exact `TOOLS WITH IDENTITY.` studio slogan and paired author/studio About composition (side by side where width permits; responsive stack on narrow screens).
- Updated local `AGENTS.md` plus app-maintainer, QA-regression and release-manager agent contracts to require fresh master reads before About work and rendered Desktop/Android verification.
- This change is **instructions only**: it does not alter UI assets, About implementation, app versions or published releases. Visible About layout/social icons/Android device acceptance remain unverified and open.

## 2026-10-07 — v120.35 CI and Desktop About closure work

- Verified public `michels-lab/IG-Cleaner-Pro` and restored real development-branch GitHub Actions execution after pre-run runner failures.
- Corrected stale v120.34 branding contract and privacy sign-out wording assertion; current Desktop and Android CI jobs subsequently executed successfully on run 37714614593, while Supabase failed during startup.
- Root cause of Supabase startup failure: the `20261007_optimize_rls_policies.sql` migration referenced public sync tables before a clean local stack created them. Added `supabase/migrations/20261006_initialize_sync_schema.sql` to initialize tables first; same-head successful Supabase CI remains pending.
- Updated Desktop About to display canonical `TOOLS WITH IDENTITY.` studio slogan, recognizable inline SVG icons for all five social controls, and master canonical URLs. Official portrait and Michel's Lab logo file bytes were not changed.
- Added Desktop About branding contract checks for official slogan, canonical social links/icons and hierarchy.
- Native Android `showAbout()` is still a plain message dialog. Full master-compliant native About, on-device visual acceptance, real ZIP import/Focus QA and authenticated Desktop↔Android round trip remain open. No release authorized or published.

## 2026-10-07 — Repository transferred to Michel's Lab organization

**Change:** repository ownership moved from `michels-lab/IG-Cleaner-Pro` to `michels-lab/IG-Cleaner-Pro`.

**Active references updated:** `.michelslab` governance, agent/Copilot authority and the distribution manifest now use the organization-owned repository and `michels-lab/Michel-Software-Standards`.

**Preserved intentionally:** Michel Duarte personal developer/social identity remains under `realmichelduarte`. No release is authorized by this migration change.

**Validation:** branch CI is required before merge.


## 2026-10-07 — Native Android About implemented and PR #20 merged

- Replaced Android's text-only About dialog with a native product-first panel, byte-identical canonical portrait and Michel's Lab studio lockup, visible `TOOLS WITH IDENTITY.` slogan, and Instagram/Facebook/LinkedIn/GitHub/Email icon-plus-name links.
- The new Android native panel stacks its paired author/studio columns on narrow screens, and reads the installed application version rather than hardcoding the release name.
- Desktop About now uses the canonical slogan and recognizable SVG social icons with standard canonical URLs.
- Release workflow retains separate explicit publication authorization; no v120.35 GitHub Release was published by this work.
- PR #20 merged after exact-head Desktop, Android and Supabase CI passed (run 37716560654); main merge commit `fd45720e09d6fe7cb399f0eafe0928d97d40f592`.
- Actual phone UX, live authenticated Desktop↔Android round trip, real ZIP imports, cloud export/download and cloud delete must still be validated on target devices; do not claim those device checks complete.


## 2026-10-08 — v120.35 production GitHub Release published

- Explicit user instruction **“dale release”** authorized v120.35 normal/stable GitHub publication on 2026-10-08.
- Generic publisher GitHub Actions run **37737077156** ended **SUCCESS** on release source commit `0e4b0c3d5b803436fd453c23e51dce1505871d8a`.
- Published normal release `v120.35` (`prerelease=false`) with signed production Android APK, Desktop ZIP, canonical logo SVG, privacy notice and `SHA256SUMS.txt`.
- Production Android certificate identity was verified by the publisher; package `com.michelslab.igcleaner`, version `120.35`, persistent FINAL-9999 signer.
- Release request authorization consumed (`authorized=false`, `status=published`), distribution manifest current stable changed to `v120.35`, next governed candidate advanced to `v120.36`.
- The generic publisher now safely skips already-published/unauthorized request changes to avoid accidental duplicate publication. CI contracts made version-aware instead of relying on former hardcoded v120.34.
- Pending real-phone acceptance is tracked in issue #24, including update-over-v120.34, ZIP import, Focus, sync and cloud controls. Not tested by GitHub CI, and no Google Play release claimed.

## 2026-10-08 — P0 Android About blank-region hotfix in progress (v120.36)

- User provided actual v120.35 Samsung screenshot showing product header and title but a large blank author/studio/social block. Root cause identified in `MainActivity.showAbout()`: at `screenWidthDp < 390`, `aboutPairRow` switches to VERTICAL while its children retained horizontal-only `layout_width=0dp` and `layout_weight=1`; their content was not visible.
- PR #29 repairs layout by assigning both identity panels `MATCH_PARENT` width and `WRAP_CONTENT` height, removing leftover weighted parameters and adding clear spacing. Names stable child IDs. Previous Android XML source-token tests passed despite failure.
- New real Android About UI instrumentation asserts nonzero measured dimensions/image drawables/reachable social button; emulator screenshots capture author/studio/socials at compact and wide resolutions, with screenshot/APK/source digest coverage validator.
- New release approval job depends on exact-source Android render screenshots and a GitHub `visual-release-approval` protected required-human-reviewer environment. A missing protection rule fails closed. Actual GitHub Environment configuration and reviewer approval are external and must be verified; do not claim it is configured.
- Cleared incorrect `AGENTS.md`-local app-maintainer reference to retired `IG` monogram. Selected logo is first proposal (profile cards / cyan orbit / gold sparkle), NOT the second circular filter proposal. Full-resolution original must be imported into master without changes before activating it. Existing app logo intentionally unchanged while source-import is pending.
- No new release was requested or published by this work. v120.35 remains stable; v120.36 is an unapproved candidate. Emulated UI and physical phone review remain distinct requirements, and Focus/ZIP/counters/sync device acceptance is still open in issue #24.

## 2026-10-08 — Release QA automation without manual review bottleneck

The user explicitly prefers to inspect apps **after release** rather than waiting for a manual pre-release reviewer. A dedicated PR replaces the `visual-release-approval` protected environment and required-human review step with an enforced automatic `rendered-ui-qa` dependency on the exact source-commit Android emulator screenshot workflow. Validated screenshots, build digest, source SHA and explicit authorization remain required; no human checkbox is needed to start release. Target-device tests and user visual opinion remain post-release separate evidence and never auto-PASS.

## 2026-10-08 — Compact About validated; v120.36 dev integrated (no release)

- After the first blank-region hotfix (PR #29), inspected real Android emulator screenshots and identified a secondary defect: **all five social links were below the fold on compact Android**, despite source/static CI and a scrolling UI test passing.
- PR #31 reworked Android About to a balanced side-by-side author/Michel's Lab composition with a compact two-column social button grid, preserving the **TOOLS WITH IDENTITY.** slogan. Strict test first failed with Email only **70% visible**; adjusted the layout without relaxing the test. Re-run 37808417135 passed at both compact and wide resolutions. Six source/APK-hash-bound screenshots were captured and opened for pixel-level inspection; all five links now appear on opening. PR #31 merged as `eb2ebca6768fa2dacc8441eaae3236f02030d96e`.
- User's explicit post-release review preference implemented in PR #32: mandatory **automatic exact-commit visual screenshot QA** remains in release dependency, no protected human-review environment. Merged as `5df21185eb89689635d26d7cc38262ef14dae0d4`.
- PR #33 raised Android package and Desktop dev identity to v120.36, retained immutable package `com.michelslab.igcleaner` / FINAL-9999 signing identity, and updated release notes/CI contracts. Desktop/Android/Supabase CI run 37810464858 passed; actual emulator UI run 37810464913 passed; merged as `b99b2357295d124fa783fa555f9793e87028899a`.
- Existing normal GitHub release remains **v120.35**. v120.36 source is ready in `main` but release not requested or authorized. The user-selected first logo remains an exact original binary upload/migration dependency (issue #30); actual Samsung update, Focus, ZIP and cloud tests issue #24; additional Home/Desktop screenshot automation issue #28. Never represent these as completed.

## 2026-10-08 — Instagram Cleaner Pro premium visual coherence pass (PR #37)

- User requested a global quality uplift: make native Android About match the rest of the app, improve overall visual polish with subtle gradients, and retain brand cohesion. This is a **UI-only change**, not a data/state/Focus or release rewrite.
- Work branched from `release/v12036-full-qa-logo` (PR #35) to preserve the user-approved Option 1 logo and pending binary/runtime-visual work. PR #37 targets that branch rather than silently overwriting the candidate.
- Introduced a cohesive semantic Android palette (deep navy, vivid but restrained cyan/blue, soft-gold accents, accessible pale text), four reusable gradient drawables (`bg_premium_panel`, `bg_premium_hero`, `bg_about_canvas`, `bg_about_social`), and updated canvas/header/nav indicator/badge gradients.
- Applied Android palette and gradient hierarchy across Main, Home dashboard, cards/profile rows, About, Activity and Profile. About retains the original portrait and official Michel's Lab lockup alongside the approved app icon; all five social links and their IDs/behavior remain intact. Layout dimensions and Focus/data flows intentionally left unchanged.
- Added late-scoped Desktop CSS `igc-v12036-premium-visual`: consistent navigation/surface hierarchy and softened compact About with product-first hero, paired author/studio identity, visible slogan and social link tiles. Preserves existing functional selectors, IDs and JS.
- Added `tests/premium-visual-contract.py` and wired it into CI. Corrected two inherited QA defects on parent PR #35 without weakening visual assertions: brittle expected Home screenshot test source token and a shell count that filtered About images while expecting eight Home+About screenshots.
- Acceptance remains contingent on actual installed-app screenshot workflows for both Android and Desktop on the final candidate commit. Do not claim visual/device acceptance or publication based only on source tests.
- No version bump, signing changes or new GitHub Release authorized by this PR.

## 2026-10-08 — v120.36 normal stable release published and verified

- User explicitly instructed finishing premium UI improvements, integrating and releasing Instagram Cleaner Pro v120.36. PR #37 (cohesive native Android + Desktop navy/cyan/gold visual system and compact About) was merged into release PR #35, then PR #35 was merged to `main`; approved first-option contact-card logo and exact 1254px PNG are included.
- Final authorized release source commit: `335cc84a3c5a823314f5283d3543a9fdf58174d3`. Automatic release run [37827876157](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/37827876157) completed SUCCESS. The release-request gate and actual same-SHA Android/Chromium rendered UI screenshot gates completed SUCCESS. Desktop, Android and Supabase CI run on exact SHA completed SUCCESS.
- Production signing identity was verified (FINAL-9999 certificate) and signed APK and ZIP were generated, bundled and checked. Normal latest non-prerelease [v120.36](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.36) published at 2026-10-08T19:00:43Z. Published artifacts: `IG-Cleaner-Pro-Android-v120.36.apk`, `IG-Cleaner-Pro-Desktop-v120.36.zip`, `Instagram-Cleaner-Pro-v120.36-logo.png`, `Instagram-Cleaner-Pro-v120.36-PRIVACY.md`, `SHA256SUMS.txt`.
- Outcome: **BUILD PASS / EMBEDDED APP PASS / EMULATED ANDROID UI PASS / REAL CHROMIUM DESKTOP UI PASS / SIGNED APK PASS / RELEASE PASS**. Physical Samsung upgrade, production account cloud round-trip, real Instagram export Focus and user aesthetic approval remain separate post-release acceptance checks; these were not run or claimed as passed.
- This follow-up commit records v120.36 as currentStableRelease, resets the release request authorization, and sets nextRelease to v120.37. It MUST NOT publish or silently rebuild v120.36.

## 2026-10-08 — Corrected ZIP-only v120.36 Desktop release contract

- User reported that GitHub release **v120.36** offered Desktop only as a ZIP, whereas **direct `.html` download is the desired product standard**.
- Root cause: generic publisher created `package/IG-Cleaner-Pro.html` and zipped it, but did not create/upload a standalone HTML; manifest `channels.desktop` exposed only ZIP. The source HTML also referenced three relative image assets, so uploading the same bare HTML without images would have produced broken About branding.
- Fix: primary Desktop artifact `IG-Cleaner-Pro-Desktop-v{version}.html`, bundled self-contained from validated HTML + exact official icon/author/lockup bytes as data URIs; retain ZIP as optional, preserve signed Android APK. Add real offline Chromium smoke, source/manifest/publisher CI contract and SHA256 coverage. Update release notes and verify GitHub asset presence.
- Backfill v120.36 using a one-time GitHub workflow that extracts the *already released* validated Desktop ZIP, creates/offline-tests the standalone HTML, attaches only HTML + regenerated checksum manifest, and keeps existing signed APK/ZIP and their bytes unchanged. Do not claim backfill completed until workflow ends successfully and the live GitHub release has the downloadable HTML.
- Release protocol now requires direct HTML for this app and master standard for all local-browser Desktop apps. Historical v120.36 ZIP is intentionally retained for compatibility.

## 2026-10-08 — v120.36 post-release support and issue triage

- Confirmed normal GitHub v120.36 release has signed APK, standalone offline Desktop HTML, optional ZIP, official logo, privacy file and checksums. Direct HTML was backfilled after the earlier ZIP-only release; signing and Android APK were not rebuilt.
- Updated public README's erroneous v120.20 and backend-free claims to the v120.36 source-of-truth: local raw export processing, optional Supabase-derived-data sync, Android signing continuity, release assets and remaining physical-device boundary.
- Resolved historical P1 logo (#30) and cross-platform Home/About runtime visual QA (#28) using the evidence already merged into v120.36; did not claim completion of the physical Samsung acceptance issue (#24).
- Carried forward issue #24 to target v120.36 as **post-release device acceptance**, not a human pre-release blocker. Stable release remains v120.36; v120.37 is not authorized.

## 2026-10-08 — About layout rejection, persistent access and unused Advanced tools removal (unreleased)

- User provided actual About screenshot and rejected the three-card/small-portrait implementation. Explicit design: equal-parent app and Michel's Lab logos side by side at the top, developer identity below, then a large canonical portrait with five social links in one vertical list to the side (below only when necessary). About entry visible in the top bar throughout the app. This overrides the generic master paired *author/studio* layout for IG Cleaner Pro.
- Rebuilt Android `dialog_about.xml` as a single flow and removed the obsolete narrow 0dp column adjustments from `MainActivity`. Removed the nonfunctional `Advanced tools` Android top-menu entry and its generic-workspace event handler; retained real Sync navigation.
- Moved Desktop About from the scrollable left-rail footer to the persistent header (outside runtime-generated context actions). Consolidated About styling into one canonical style component rather than competing late overrides, and redesigned its brand/developer/portrait/social hierarchy.
- Added/updated source and actual runtime UI regression assertions for paired marks, large portrait, stacked social list and permanently reachable About. Changes are **development only**; exact-commit CI/Android emulator/Chromium visual acceptance pending. No GitHub release authorized and no Samsung validation claimed.

## 2026-10-08 — Native Android QA failure caught and stronger actual-view inspection

- First candidate PR #39 CI, Supabase RLS, Desktop Chromium Home/About screenshots: **SUCCESS**. Installed Android emulator run `37833416640` reported **FAIL** after APK and androidTest compiled: API 35 UIAutomator text lookup could not locate either `Michel Armando Duarte Flores` inside About or the pre-existing Home title `Instagram Cleaner Pro`, despite native activity measurements; the test stopped before visual screenshots. Do not claim Android visual acceptance from that run.
- Removed brittle cross-window `UiDevice.By.text` dependency. Native `AboutRenderTest` now inspects the **real displayed window's** `getGlobalVisibleRect` for Home toolbar title, on-screen labeled About action, app and studio logos, developer name, large portrait and all five social buttons. Checks horizontal logo/portrait/contact geometry, all required visible pixel dimensions and actual drawable presence; takes the original 8 screenshot images only after assertions pass.
- The active native About dialog is exposed to same-package instrumentation during its lifetime and cleared on dismiss; no change to the user's saved state, sync/Focus logic or signing. Must rerun exact-head emulator and review screenshots before merge. No new release authorization.

## 2026-10-08 — Native Android About fixed by replacing adaptive menu with permanent header controls

- Exact candidate commit `dc8d3ff2c4e191e7a96fa304406bdd5a0c91ca0b` passed full Desktop QA, Android production-signing build and Supabase RLS CI. Real API-35 Android instrumentation run `37849453228` compiled and **native About structure, logos, developer name, large portrait and social geometry PASSED**. Its separate Home check failed: a labeled About action was missing from visible toolbar, exposing the actual regression that source tests had missed. This was a **real product issue**, not a locator false positive.
- Root cause: MaterialToolbar's `showAsAction=always|withText` did not guarantee that the plain-text About menu item became a visible header control under width pressure.
- Removed obsolete `top_app_bar.xml` adaptive menu and replaced it with a single layout-owned header row: responsive brand title plus explicitly labeled fixed-width **About** and dedicated **Sync now** action, each with direct handler. `Advanced tools` remains fully absent. Mobile title may ellipsize on narrow viewports; global actions may not collapse to three-dot overflow.
- Tightened Android installed-APK test to assert actual non-clipped visible and clickable About + Sync controls, no toolbar menu, and unchanged About dialog content and geometry. Run exact-head Android emulator Home/About screenshots and full Desktop/Android/Supabase CI; only merge once all pass. v120.37 release is authorized by user's October 8 instruction, but publishing waits for these pending fixes and version parity.

## 2026-10-08 — v120.37 preparation after completed About/UI QA

- PR #39 merged on `ab02b0d2db9923ad8cb79bb88e1ce669f34c3050` after Android native emulator Home/About screenshot workflow, Desktop real Chromium screenshots, production-signing build, Desktop contract and Supabase RLS checks passed on exact candidate SHA. The native toolbar is no longer an adaptive overflow menu: About and Sync occupy dedicated visible controls; Advanced tools was removed fully.
- User explicitly instructed `dale release` and then `pero primero termina los pendientes`. Pending UI fixes were finished and CI passed before preparing **v120.37**. Increment both Desktop and Android version, signing/public metadata and release notes together while preserving package ID, FINAL-9999 signer and storage state. Keep the prior normal GitHub v120.36 published until the new publisher confirms real signed APK + offline HTML + ZIP + checksums; no success claim before then.

## 2026-10-08 — v120.37 published, signed, parity checked and authorization consumed

- Following user's explicit `dale release` and `pero primero termina los pendientes`, completed and merged functional/layout PR #39 and versioned PR #40 before sending final `.michelslab/release-request.json` authorization.
- Exact release source `15177fee95358a891619266dc90a523d13b8aaef`; `release.yml` run `37851259478` completed all three jobs **SUCCESS** (release request gate, same-commit Android and Desktop rendered UI proof, signed production publisher).
- The publisher verified unchanged FINAL-9999 certificate digest `99c1dd7b0ed32b758afad253a774d85dc7a4481990342b5d09b54b9dcca84f33`, Android v2/v3 signing, stable package/version, published normal GitHub release `v120.37` (not prerelease) at 2026-10-08T22:12:02Z.
- Live GitHub Release assets confirmed: `IG-Cleaner-Pro-Android-v120.37.apk`, `IG-Cleaner-Pro-Desktop-v120.37.html`, `IG-Cleaner-Pro-Desktop-v120.37.zip`, official logo PNG, privacy notice, `SHA256SUMS.txt`.
- Closed v120.37 release request (published / `authorized=false`), reconciled distribution manifest stable v120.37 and next v120.38, updated user-facing README/handoff. Preserve real-device Instagram ZIP, Focus and cloud roundtrip acceptance in issue #24 as post-release follow-up; not a manually blocking gate.

## 2026-10-09 — Android Focus information parity, Double Check and per-section last-batch history (candidate, unreleased)

- User requested Android Focus to **show the same informative fields as Desktop**, not to copy Desktop visual design: both follow dates ("Lo seguiste" and "Te siguió"), their order, confirmed/missing relationship evidence, last review and decision, per-profile opening/review history, context changes and unknown-date safeguards. Frozen Desktop batch context now supplements the newest list snapshots; null dates remain clearly `Sin fecha` and no follow-back claims are explicitly qualified as **snapshot observations**.
- Native Android now loads newest normalized snapshots + workspace review state during Focus and renders them via dedicated `FocusInsights`; it does not bypass the native checklist, change existing migration/storage or silently mark opened profiles reviewed.
- Added **Double Check 30 for Review / not following back** as native Android Focus: eligible currently followed profiles absent from synced followers, exclude protected/snoozed and accounts already in active batches; cycle avoids repeated usernames; completion offers explicit restart. The cycle lives in a separate Supabase `workspace_state` key `focus_double_check_cycle`, not in `primary`; Desktop's existing Double Check state reads/writes the same epoch+seen set. Android marks profiles reviewed only after explicit batch confirmation; multiple review decisions can be recorded.
- Added a native last-batch summary for Review, Mutuals, Followers, Pending and Double Check with date/count/status/device and completion time; old Desktop Double Check audit events are included even without a `focus_batches` row. Separate cycle progress gives visited/remaining totals.
- Added real Android emulator `FocusInsightsTest` tests for relationship date direction, historical fallback, unknown dates, reviews, request dates and last-batch details, alongside existing Home/About screenshot tests. Exact-commit CI, installed emulator test and cross-device user acceptance are **pending**. No v120.38 release is authorized by this request.

## 2026-10-09 — Android native Focus parity / Double Check PR #42 merged; exact-head QA PASS

- **Merged PR #42** https://github.com/michels-lab/IG-Cleaner-Pro/pull/42 via squash commit `9447ae29bb7fe758f7791c0a7be23ebd9fc28841`. Validated exact PR head `9b3fdbd6647d9635076e3610ccd75de63d84809f` before merge.
- **All required checks SUCCESS:** general CI run `38008299846` (Desktop contract, Android build/signing smoke, Supabase RLS); Desktop real Chromium Home/About visual run `38008299836`; installed Android emulator compact+wide Home/About and **5 instrumentation tests per viewport** run `38008299843` with binary-backed screenshot artifact `11652775546`.
- **41 database assertions** passed: original 35 account-isolation checks plus 6 new same-account Desktop/Android Double Check cycle read/update/primary-state protection/cross-user isolation checks. Uses existing `workspace_state` `state_key=focus_double_check_cycle`, no SQL schema migration, does NOT overwrite `primary`.
- Fixed real Android 1080px emulator screenshot race detected in earlier artifact: a Home frame was actually blank while About rendered. Emulator instrumentation now retries compositor captures until **real app pixels** are visible rather than weakening the strict binary-backed screenshot validator. Latest exact-head screenshot QA is PASS.
- Native Focus now shows exact+relative follows/follower dates, who followed first and difference, review dates/decisions, available profile history and provenance; unknown dates/partial followers HTML never become false proof of no follow-back. User can start Double Check 30 on Android, track eligible cycle allocation across Desktop/Android, confirm review separately from opening, and see latest Review/Mutuals/Followers/Pending/Double Check activity including earlier Desktop audit-only tandas. Native Focus sync button refreshes an open batch, not just an idle list.
- **Publication deliberately NOT performed.** v120.37 remains current stable, v120.38 requires separate explicit authorization; CI validation does not equal real-user acceptance. Physical Samsung upgrade, genuine IG export, live authenticated Desktop↔Android activity/review roundtrip remain pending acceptance (issue #24).

## 2026-10-09 — Explicit user-requested stable v120.38 publication preparation

- User explicitly instructed `dale release`. The current GitHub stable release is v120.37; `release/distribution-manifest.json` authoritatively declares `nextRelease=v120.38`. No v120.38 release previously exists at candidate creation.
- Cut one synchronized Desktop + Android candidate: Desktop HTML/title/About `UI v120.38`, Android production package versionName `120.38`, versionCode `12038`, and `release/android-signing.json` identity version while preserving certified original production alias/certificate and app ID. Exact-version tests updated.
- Release payload focuses on merged PR #42 Android Focus information parity, native Double Check 30, latest history for all modules, partial-HTML evidence safety and coordinated Desktop/Android state; PR #43 documented baseline.
- Governed release publisher remains `.github/workflows/release.yml`; publish only after candidate CI and exact-commit rendered screenshot checks, with explicit fresh one-time release authorization consumed afterward. No human pre-publication visual approval is required; user's visual review is after release.
- **Status at preparation:** candidate only, not yet published. Retain stable v120.37 manifest and download references until GitHub verifies a new stable release. Physical Samsung/real cloud acceptance remains open on issue #24.

## 2026-10-09 — v120.38 officially published, complete release reconciliation

- GitHub normal stable release https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.38 published at **2026-10-10T00:47:55Z** (`prerelease=false`, `draft=false`), exact publication SHA **`589d67230e62a7f1ad2cf21bc75a5348bcf4b93a`**. Publisher GitHub Actions run **`38010213161`** fully **SUCCESS** (authorization, exact-commit rendered Android/Desktop proof, signed APK and two Desktop packages/upload verification).
- Verified six release files uploaded: Android v120.38 APK **7,855,994 B**, primary Desktop standalone HTML **3,254,813 B**, Desktop ZIP **1,393,218 B**, product logo PNG, PRIVACY.md, SHA256SUMS.txt. Production Android package `com.michelslab.igcleaner`, versionCode **12038**, versionName **120.38**, unchanged persistent FINAL-9999 signing certificate.
- Prerequisite main-commit runs: Android installed emulator **`38010213267`** SUCCESS, Desktop Chromium **`38010213135`** SUCCESS, CI Android build + Desktop contracts + 41 Supabase cross-account assertions **`38010213180`** SUCCESS.
- After verified publication, mark release request **consumed** (`authorized=false`, `status=published`), manifest current stable **v120.38**, next governed **v120.39**; README/Handoff/AGENTS/migration docs updated. Do not trigger a second publication. Initial duplicate candidate PR #46 was closed unmerged because release candidate PR #45 and authorization had already landed on main.
- Genuine Android device installation, the user's private Instagram export and real authenticated desktop/mobile acceptance remain **post-release** issue #24; never claim they passed in CI.

## 2026-10-09 — Multi-Instagram per-login workspaces, PR #50 (in development)

- User requirement: one IG Cleaner Pro account controls multiple independent Instagram accounts. Existing Supabase tables were keyed only by `user_id`; an additional Instagram export would replace the previous account's following/followers/pending and merge decisions. Reviewed code/data keys and built **new additive registry+scoped tables** instead of unsafe in-place destructive key changes.
- Desktop: preserved legacy browser storage and IndexedDB, added profile picker and namespaced nonlegacy local data, scoped Supabase API writes/reads, registration/alias of legacy, account-wide privacy export/delete. Full local backup encodes its Instagram account and rejects mismatched restoration; named profile ZIP import requires confirmation.
- Android: same account_key, native Profile manager, per-login selected label and per-Instagram cache, per-IG Supabase REST mapping for lists/reviews/Focus/history/audit, explicit memory reset after selecting another Instagram. The selection is queued behind existing IO writes and stale list loads are discarded. Added runtime scope tests and updated instrumented test count to eight at both viewport sizes.
- Source docs: `docs/MULTI_INSTAGRAM_WORKSPACES.md` and `docs/INFRASTRUCTURE_AUDIT.md`. Cloud migration and 60 pgTAP assertions pending verified CI success; production database has **not** been changed. PR #50 not merged, no release. Stable v120.38 unchanged; v120.39 requires separate explicit authorization.

## 2026-10-10 — Multi-Instagram on Android + literal newline rendering regression

- User confirmed Instagram profile selection must work on Android too, and supplied a browser screenshot showing visible literal `\\n\\n` above Instagram Cleaner Pro's sidebar.
- Root cause verified in actual Desktop HTML source: a stray `\\n` text sequence directly after a CSS `</style>`, and another immediately before the next `<style>`. Chromium's HTML parser renders those as body text instead of whitespace. Removed **both source text nodes**, not covered by CSS or hidden overlays.
- Added Desktop source contract plus **running Chromium body-node/geometry assertion** to reject non-whitespace text before the app shell, at compact and wide viewports; retain About visual tests.
- Android Account/Profile contains native Instagram manager: create account, label immutable legacy dataset, select Instagram; added clickable, accessible **always-visible active profile in the top header** (separate from About) for quick switching from Home, Review, Focus and Activity.
- Fixed native emulator test data to use valid opaque Instagram account keys; the previous `Invalid Instagram profile scope` failure came from test values shorter than the minimum schema length, not production profiles (which use UUID keys).
- PR #50 remains **unmerged and unreleased**; stable v120.38 unchanged. Await green exact-head emulator and browser checks, required live Supabase additive migration rollout, and real two-Instagram/phone roundtrip acceptance. Never migrate/copy a legacy Instagram dataset into another profile automatically.

## 2026-10-10 — Multi-Instagram PR #50 merged; live additive migration verified

- PR #50 https://github.com/michels-lab/IG-Cleaner-Pro/pull/50 merged to main in commit `66f43cb38b3f0a046a819d196b6859dd04a521a1` after **three all-green exact-head checks**: IG Cleaner CI `38105541087`, Android installed-emulator UI `38105541099`, Desktop Chromium rendered UI `38105541095`.
- Supabase production project `ig-cleaner-sync` (`ilmztedebwdzgnlrvwxy`): applied additive migration `multi_instagram_workspace_isolation_v1` successfully. Verified **all 7 new tables have RLS** and **7 separate composite primary keys**; the 3 pre-existing legacy snapshot rows remained 3. The registry and new profile tables were empty immediately after deployment, as expected. No legacy row was deleted, copied or overwritten.
- CI's database suite has **60 pgTAP assertions** (the earlier in-progress status note of 59 was outdated); two profiles can have independent same-named list/review/batch identifiers, and another app login cannot access them. No live user Instagram exports were used for testing.
- Android Profile and always-visible header both switch Instagram without requiring another IG Cleaner login. Desktop escapes `\\n\\n` are removed at their two raw HTML source positions; actual Chromium screenshot workflow validates that no stray body text appears above the sidebar. Native emulated Home/About and scope tests passed after fixing test fixture keys.
- **No app release was published:** current stable `v120.38`, governed next `v120.39` (requires explicit authorization). Physical Samsung, real two-account Instagram ZIP imports and authenticated Desktop↔Android round-trip are still pending user acceptance.

## 2026-10-10 — Multi-Instagram completion: app-login-local isolation and real switch proof

- PR #53 https://github.com/michels-lab/IG-Cleaner-Pro/pull/53 merged into `main` via `83d8273568cc3625766145cfff86e0d171a7025f` after **all-green exact-PR-head** jobs on `9793e422a655a958e0f4096e4aa3ddd223551593`: Desktop Chromium `38108180542`, general CI `38108180395` (including Android build/signing smoke, isolated 60-assertion Supabase RLS, desktop contracts), installed Android emulator `38108180430`.
- First implementation PR #50 and deployed migration remain authoritative; this final follow-up prevents different **IG Cleaner app login emails on one computer** from seeing the same Instagram profile registry, selected profile or newer profiles' localStorage/IndexedDB. Owner-specific fingerprint scopes local new-profile data; legacy v120.38 local keys stay unchanged to preserve all existing reviews/snapshots. Native embedded WebView obtains the current owner email through AndroidBridge. After signing in with another email or verifying a different email, Desktop reloads into the newly selected owner scope **before** syncing.
- Added behavioral Node contract checking local-storage and new-profile IndexedDB keys, scoped Supabase REST payload and isolation of two app-logins; added real Chromium switch `legacy → Instagram A → B → A → legacy` with review persistence and no cross-account registry. Original Home/About/branding checks include a real DOM scan for stray text above app shell (including the user-reported literal backslash-n rendering). All verified green.
- Supabase live `ig-cleaner-sync` already contains 7 additive profile tables with RLS; no second migration was applied. Existing user-owned rows remain untouched; physical Samsung real user imports and authenticated Desktop↔Android two-profile sync still require acceptance.
- **Version state:** merged features not included in published v120.38 binaries. Next governed release v120.39 is not authorized. No release published by PR #53 or this documentation closeout.

## 2026-10-10 — v120.39 synchronized Desktop + Android release candidate

- User responded `pues hazlo` to the proposal to prepare v120.39 with the completed multi-Instagram implementation and proceed through the release checks; this candidate does **not** itself publish or alter v120.38's official stable manifest.
- Main baseline includes merged PR #50 (profile-aware Desktop/Android/Supabase) and #53 (per-app-login isolation), plus merged documentation closeout #54. Production additive RLS migration already deployed; legacy records untouched; latest baseline validation success included 60 pgTAP assertions, Android emulator and real Desktop Chromium.
- Candidate bumps Android `versionName=120.39` / `versionCode=12039`, production-signing metadata and all five Desktop title/UI/About references to `v120.39`; aligns exact-version source regressions and update notes. Stable Android package, FINAL-9999 signing SHA-256, canonical assets and source/workflows stay unchanged.
- No destructive migration, new secret, unsafe credentials or loss of local history. Desktop standalone HTML remains primary; signed APK and ZIP publish together on the governed stable release only after verified exact-SHA CI and UI proof.
- **Status on branch creation: candidate, not yet published.** Manual Samsung/real account ZIP and authenticated cross-device acceptance remain tracked in issue #24; automated screenshots are not equivalent to physical-user approval.

## 2026-10-10 — v120.39 stable release published and reconciled

- User requested proceeding with v120.39. Candidate PR #55 aligned all Desktop and native Android version IDs and tests, signing metadata and release notes; preserved the unchanged FINAL-9999 signer and all v120.38 legacy storage keys/tables. All five exact-candidate checks PASS; PR merged as `ffe09d14d887d501b73cd2f95bed3af7532acd84`.
- One-shot release authorization committed at `4170696589c22dc669deac10ca1a0ceddd88bfea`, consumed only after GitHub published normal stable `v120.39` on 2026-10-11T04:51:14Z. Governed publisher run `38112617481` SUCCESS, including exact-SHA installed-emulator and Chromium proof, production certificate verification, signed APK package/version integrity, standalone HTML and ZIP packaging and asset existence checks.
- Verified latest GitHub Release `draft=false`, `prerelease=false`, tag v120.39, exact release target `4170696589c22dc669deac10ca1a0ceddd88bfea`. Verified uploaded primary `IG-Cleaner-Pro-Desktop-v120.39.html` (3,267,531 bytes), optional ZIP (1,397,171 bytes), signed Android APK (7,863,819 bytes), logo, Privacy and SHA256SUMS.
- Release state reconciled: currentStableRelease `v120.39`, nextRelease `v120.40`, consumed request `authorized=false` / `status=published`; Desktop and Android share the same stable version. Public README/handoff/Supabase multi-Instagram guide and agent version authority updated without touching app behavior.
- Post-release QA still required on user's Samsung: update over original APK, authentic export ZIPs for two Instagram profiles and independent relationship/history decisions, cross-device Supabase syncing, About/native Focus and layout acceptance. This remains issue #24 and is **not** claimed as completed or made a pre-release human approval gate.

## 2026-10-12 — Shared agent contract synchronization

Synchronized only the managed blocks in AGENTS.md and .github/copilot-instructions.md to Michel-Software-Standards child-agent-core 2026-10-12.1. Local product instructions remain byte-for-byte unchanged outside those blocks. Carries current installer EULA/shortcut, standalone HTML (where applicable), and independent work during CI policies; does not modify app code, workflows, versions or releases. Validation: one managed block per target, exact canonical body and preserved local prefix/suffix. Product/runtime acceptance is not inferred from this documentation change.


## 2026-10-12 — Profile Counts visible controls + Automation planner + Mutuals Focus ratio (candidate)

- Owner reported that Windows robot's Instagram connect/login entry, batch size/window, per-profile delays, Pause/Resume, progress and error counts were not findable. Root cause in Desktop source: #igcCountsRobotActions and #igcCountsRobotPaceNote intentionally hidden, and automatic startup on page load; old /api/resume only signaled manual login, not paused work.
- Candidate adds explicit Conectar Instagram/Chrome, visible per-account pacing controls, Save, Pause, Resume and progress (analyzed, success, remaining, errors, unavailable, current username/wait, percentage). A saved pause is reentered only by explicit Resume; local controller requests enforce owner/account and preserve visits/results across sessions. No secrets or Meta API access.
- Separate **Automatizaciones** planning page gives per-list Skip this batch, persistent ★ protected favorites, search and accessible Protected view for cancel-sent-requests and unfollow-not-followback tasks; timing stored by owner/account/task. Browser actions explicitly **disabled** until DOM/owner acceptance; do not misrepresent the queue as an automated execution.
- Mutuals **remains Focus-only**; Following/Followers ratio from valid Profile Counts records ranks review batch candidates, with existing review/history exclusions and protected checks. Ratios are not used to unfollow, and missing numbers provide no ratio priority.
- Added/adjusted controller, UI, Chromium and planner behavioral tests plus `docs/AUTOMATIONS.md`. Await exact-head CI including Android emulator and Windows packaging; keep changes on PR branch until validation. Real Instagram login, action execution and physical Android acceptance not yet verified; no release authorized. Stable remains v120.42.

## 2026-10-12 — Automations Chrome action engine implemented on PR #82 (candidate)

- Follow-up requirement: `Automatizaciones` must **execute** Cancel Sent Requests and Unfollow Non-Followback, rather than show a read-only queue. Keep Mutuals Focus-only.
- Added `tools/profile_actions.py`: per-owner/Instagram/task SHA-256 segregated local journal, guarded visible Playwright browser actions from a user-signed-in Chrome window, verification of signed-in owner before any target visit, strict target URL/header and pre-/post-button verification. Requested→Cancel Request→Follow and Following→Unfollow→Follow in English/Spanish are best-effort DOM selectors; explicit visible "Follows you/Te sigue" blocks unfollow. Challenge, login, identity mismatch, incorrect control or unverified final action stops and records state. No Meta API, login password capture or CAPTCHA evasion.
- `tools/profile_counts_bridge.py` now exposes token-protected loopback `/api/actions/status`, `start`, `pause`, `continue`, `protect`, `skip`, binding action attempts to the IG Cleaner owner/account and expected IG handle; refuses concurrent Profile Counts and action-browser sessions. Rate-window and batch cooldowns remain disk-backed. Resuming skips successful results and ambiguous click results to avoid duplicate side effects; no silent retries.
- Desktop Automations UI now has an explicit **Ejecutar tanda seleccionada** approval dialog with username preview, live action metrics/status/progress, per-profile favorites/skip, pause/resume and timing. Unfollow requires nonempty full Following+Followers evidence and refuses detected partial HTML. The user is shown a message if the Windows loopback runner is not connected.
- Added Python mocked-DOM and owner-scope tests (`tests/test_profile_counts_actions.py`), Desktop bridge integration (`tests/automations-execution.test.cjs`) and CI path coverage; updated Windows preview package instructions and `docs/AUTOMATIONS.md`.
- Validation **not assumed**: review exact final PR #82 head actions and Windows portable preview (GitHub CI) prior to merge. A live owner-signed-in Instagram check, genuine UI selector/confirmation behavior and physical Windows testing are **not yet verified**. The stable public v120.42 is unchanged; no release authorized.

## 2026-10-12 — Corrección de flujo Unfollow público/privado

- Evidencia de usuario: las pantallas reales distinguen el menú de **Siguiendo → Dejar de seguir** del posible diálogo adicional de una cuenta privada. No asumir un único diálogo obligatorio para todas las cuentas.
- Implementación en `tools/profile_actions.py`: encontrar acción en menú visible (`menuitem` o botón), verificar cambio a Seguir inmediatamente después en público, y confirmar modal privado **solo si está visible**; ante ausencia de estado o múltiples botones homónimos marcar revisión sin repetir clic. Comprobación de protección/omisión antes de ambos clics. Mantener verificación de identidad y resultado final.
- Se añadieron fixtures/test de perfiles públicos y privados en español e inglés a `tests/test_profile_counts_actions.py`. Esperar CI de head exacto y aceptación del dueño en Chrome real; sin release.

## 2026-10-12 — Evidencia real de modal de solicitudes pendientes y prueba

- Capturas del propietario: una solicitud no aceptada se muestra como `Requested` en el perfil; al pulsar aparece advertencia de tener que volver a solicitar seguir a @handle si se cambia de opinión, con **Unfollow** rojo y **Cancel** neutro. Importante: Unfollow aquí cancela la *solicitud*, no el seguimiento aprobado.
- `tools/profile_actions.py`: la ruta cancel exige estado previo `Requested/Solicitado`; mantiene compatibilidad con acciones explícitas Cancel Request, pero para el texto Unfollow/Dejar de seguir solo actúa si el diálogo contiene referencia al **@handle exacto** y evidencia de volver a solicitar seguimiento. `Cancel` nunca es una acción de cancelar solicitud. Si el modal es incierto, no se pulsa.
- `tests/test_profile_actions_chromium.py`: añade casos de confirmación pendiente en inglés y español, perfil protegido, aviso impreciso, @handle que no coincide y estado final no confirmado. Validación de navegador real pero HTML local interceptado, sin usar credenciales ni cambiar Instagram. Esperar verde en Windows preview exact-head antes de integrar o publicar.

## 2026-10-12 — Dos videos de flujo real y corrección de estado final

- Se inspeccionaron los dos videos aportados: uno muestra cancelación de solicitud pendiente (`Requested` con diálogo `Unfollow`); el otro muestra menú de `Following → Unfollow` de una persona que sí sigue al propietario, de ahí resultado `Follow Back`. Conservar esa semántica; `Follow Back` no implica que se la siga de vuelta.
- El CI de Windows del commit anterior falló **1 de 15** casos Chromium: el texto español terminaba `@target.user.`, y el matcher interpretaba la puntuación final como extensión del nombre. `tools/profile_actions.py` corrigió el control de límite de username y diferenciación de `Follow` vs `Follow Back` en mensajes de auditoría.
- `tests/test_profile_actions_chromium.py` extendido con pruebas de `Follow Back` EN/ES y de @handle extendido malicioso o incorrecto. Mantener prohibición de unfollow automático a mutuals verificados o protegidos. Pendiente validación exact-head, paquete Windows y aceptación real; no marcar producción como probada.

## 2026-10-12 — Pending desactualizado, mutuals detectados y resumen de excepciones

- Requisito nuevo: tras las acciones del robot, mostrar **lista interactiva** de perfiles anómalos, especialmente si la tanda era `No me siguen` pero el resultado fue `Follow Back`, si faltan datos al abrir el perfil, o si un perfil listado en `Pending` ya muestra `Following/Siguiendo`.
- Motor `tools/profile_actions.py`: prevalidación `Requested` protege contra unfollow accidental cuando la solicitud ya se aceptó. `Pending` → `Following` devuelve revisión sin clic y etiqueta `pending_already_following`; se etiquetan también `unexpected_followback`, `pending_not_requested`, `missing_profile_info`, `mutual_before_action` y resultados ambiguos/bloqueados. Diario JSON del robot ahora guarda `issue` por perfil y API snapshot `issues`, `issue_count`, `processed`, `pending`; los hallazgos previos al clic pueden acumularse en la tanda sin bloquear otras visitas.
- Interfaz `desktop/ig_cleaner_pro_v120_27_synced_companion.html`: panel resumen siempre accesible dentro de Automatizaciones con selector de tarea, filtro, búsqueda, `Abrir perfil`, `Proteger` y `Ya revisé`, guardado de revisión/local cache por cuenta y tarea; nunca deduce que una acción debe repetirse solo porque se marca pendiente.
- `tests/test_profile_counts_actions.py`, `tests/test_profile_actions_chromium.py`, `tests/automations-issues.test.cjs`: casos de protección sin click, estado stale Pending, ausencia de datos, persistencia de incidencias y aislamiento entre cuentas; CI debe pasar en commit exacto. **Sin validación real contra sesión Instagram** y sin release hasta validaciones.

## 2026-10-12 — Integración real Windows: una sola aplicación, sin CMD

- Decisión confirmada por el propietario: el robot de Instagram debe iniciarse **dentro de Insta Cleaner**, sin un lanzador .cmd ni procesos auxiliares que él deba gestionar.
- Causa anterior: el producto usaba un HTML suelto más `IGCleanerProfileCounts.exe` lanzado mediante `Start-Insta-Cleaner-Robot.cmd`; la acción Chrome/Instagram estaba conectada por puerto y token locales, pero no era una aplicación integrada.
- Implementación PR #82: nuevo `tools/ig_cleaner_desktop.py` abre ventana propia de Insta Cleaner en Chrome `--app` con perfil persistente, alberga el servidor tokenizado de forma interna en el mismo EXE y apaga/pausa los jobs al cerrar. `tools/profile_counts_bridge.py` expone referencias locales al controlador para cierre seguro; ningún servicio se publica a Internet. No se automatiza Instagram al abrir la app, solo cuando el usuario autoriza la acción.
- El compilador `.github/workflows/profile-counts-windows-preview.yml` genera `InstaCleanerPro.exe` con `--onefile --windowed`, icono canónico y HTML embedded; ZIP sin .cmd ni HTML independiente. `tests/test_native_desktop.py` comprueba persistencia, rutas, servidor único, shutdown y que un solo EXE lance app mode. README de paquete documenta la ruta estable, migración mediante respaldo y uso.
- Límite: el nuevo perfil de la ventana de aplicación tiene almacenamiento de navegador propio; la importación desde HTML anterior es una migración explícita y no puede afirmarse automática. Chrome/robot siguen requiriendo sesión real; no hay aceptación en la PC del propietario ni release estable. CI Windows exact-head y revisión de regresiones pendientes antes de merge.

## 2026-10-12 — Switch Accounts was Sign Out; fixed account chooser (Android + Desktop)

- User-reported regression: **Switch account** did nothing different from Sign out; both discarded the active session, with no list of previously authenticated users. Exact root cause: Android `MainActivity` called `api.logout()` inside Switch; Desktop `igcSyncSwitchAccount` set `S.session=null` and reloaded.
- Android: added `AccountSessionVault.java` using Android Keystore AES-GCM for **one encrypted access/refresh session per IG Cleaner login**. Existing active login migrates on startup, and tokens rotate in the corresponding slot. Switch chooser lists remembered emails + **Add another account**. Selecting an email restores and verifies that account/session, clears in-memory caches and rebuilds the native UI. **Sign out** forgets only the active saved session. Stale WebView messages from another owner are rejected. Per-user Instagram workspaces and local histories remain untouched.
- Desktop/Windows: `Cambiar cuenta` opens an actual chooser with stored users and **Añadir otra cuenta**, restoring the selected session and reloading the owner-dependent namespace. Refresh updates the relevant saved session. Sign out forgets only the current user; other sessions remain available. No Instagram password is stored. Browser-stored session tokens still have the same inherent risk as the existing single-session storage; never treat a shared Windows profile as a secure multi-user device.
- New tests: `tests/auth-account-switch.test.cjs` (two logins, dialog, reload and owner isolation) and Android `RememberedAccountSwitchTest.java` (AndroidKeyStore encrypted storage, switch/sign-out, mismatched identity). Instrumentation count updated from 8 to 10. Existing CI and Windows integrated preview must complete for this exact commit before merge/release; no stable release approved.

## 2026-10-12 — Real Chromium login-switch acceptance and action-job owner guard

- **Verified:** CI `38241950533` ran `tests/auth-account-switch-browser.test.cjs` against the exact single-file Desktop artifact opened through `file://` in real Chromium; switched from the first fixture app login to a second remembered login, verified the new session, preserved the prior login and review history. No real Instagram or Supabase requests.
- **Safety fix:** an action robot started under IG Cleaner owner/Instagram account must not continue while the user switches the app login or active Instagram profile. New `window.igcAutoSwitchGuard` fails closed when the local robot's state is unknown or its worker is active/starting/pausing. Desktop `IGC_INSTAGRAM_PROFILES.switch`, `igcSyncSwitchAccount`, `activateRemembered`, Add Account and Sign Out refuse identity changes until the backend confirms the action job is paused/stopped. Action pause remains available in Automatizaciones.
- **Regression:** `tests/automations-execution.test.cjs` now checks unknown/running robot blocks identity changes and confirmed paused worker allows them. This avoids changing the UI owner while an already approved batch is still making Instagram changes; without the guard the old worker could continue after interface reload.
- **Packaging/UI:** removed obsolete instruction requiring a separate `.cmd`; the integrated Windows application is `InstaCleanerPro.exe`. No stable release, real-owner account authentication test or actual Instagram action confirmation implied by the offline assertions.


### 2026-10-12 — Integración de PR #80 en candidato PR #82
- **Hallazgo:** una lectura Following incompleta podía sustituir la lista guardada y excluir perfiles previamente descubiertos.
- **Cambio:** reconciliar checkpoints de la misma cuenta, exigir un contador visible exacto para marcar una lectura completa y procesar la cola reconciliada; incluir pruebas de parser y reanudación.
- **Seguridad:** la lectura parcial nunca acredita ausencia de followback ni autoriza automatizar unfollow. Sin publicación ni cambio de versión.
- **Estado:** pendiente CI exact-head y aceptación del navegador de Instagram con sesión real del propietario.


### 2026-10-12 — Instrucciones de lanzamiento de Windows alineadas
- Hallazgo: la interfaz seguía pidiendo el launcher CMD y el README nombraba otro ejecutable para healthcheck.
- Corrección: mensajes de UI y documentación ahora usan únicamente InstaCleanerPro.exe, más test de regresión sobre los artefactos fuente.
- Validación pendiente: CI exact-head y aceptación en equipo Windows con Chrome y sesión real; ningún release público automático.


### 2026-10-12 — Preparing governed v120.43 release (owner explicitly requested)
- Prepared integrated Windows publishing pipeline (single `InstaCleanerPro.exe` without legacy CMD, verified ZIP contents and Chromium/Windows tests), signed Android versionCode 12043, matching HTML UI v120.43 and release notes.
- Pending: exact-head CI on new version, PR merge, separate governed release request on main, exact-publish-commit visual checks and signing, GitHub assets/checksums verification.
- Disclose unverified owner Instagram UI, real action acceptance, and Windows↔Android Profile Counts sync limitations; no automated action performed on the owner's account.


### 2026-10-12 — Official normal v120.43 published
- Owner expressly authorized release. Squash-merged PR #82 then published commit `469189095fa1e2f2308689c59d6e60eddec36868` through governed [run #38270817146](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/38270817146), all jobs SUCCESS.
- Seven release assets verified: integrated Windows robot ZIP, production-signed Android APK, standalone Desktop HTML, optional Desktop ZIP, logo, privacy and SHA256SUMS. Exact-commit Android/Desktop visual evidence and frozen Windows EXE QA succeeded.
- Release accepted as GitHub distribution for owner-supervised testing; **not** validated with real Instagram UI/actions or physical Windows/Samsung session. No Google Play publication.
- Request consumed; next release target v120.44, pending new authorization.


## 2026-10-12 — Owner-reported stuck Instagram login + optional independent followback audit (PR #85)

- **User evidence:** integrated Windows v120.43 stayed at `Status: login` and zero processed profiles while the user had Instagram open. Source defect: a narrow sidebar Profile-anchor assumption plus polling only the first browser tab and an unbounded login loop; it never gave actionable timeout diagnostics. Live underlying DOM cause cannot be confirmed without the owner browser.
- **Fix candidate:** detect uniquely labeled sidebar profile links and visible profile avatars, inspect all nonclosed Chrome tabs for a unique signed-in handle; never infer identity from arbitrary target URL or cross account scopes. After 40 seconds with no proof, raise a visible `needs_attention` warning but KEEP Chrome open and automatically continue identity detection after the owner signs in or reloads, without closing Chrome mid-login. Keep challenge/mismatch as hard stops.
- **Unfollow queue:** use current `isDoneValidForMode(row,'following')` and the same non-followback membership as Focus; reviewed-current accounts are excluded by default, stale reviews become eligible again, protected/skipped remain excluded.
- **Optional Followback Audit:** completely separate explicit `audit` job, NEVER a prerequisite for existing Unfollow. Suspected non-followbacks are derived from following minus imported followers and are read-only checked using visible search in the *owner's own Followers list*. Return `follows_you`, `not_following` only if the search explicitly and stably displays no results, or `unverified`; do not treat missing labels or incomplete HTML as negative proof. The job never presses Follow/Unfollow/Cancel Request and saves account-scoped results and pacing.
- **Localization:** action workspace/menu, queue, issues, and the Profile Counts screen/robot progress were translated to English. Older modules have legacy Spanish UI copy remaining, so a separate whole-app language audit is still required before claiming English-only completeness.
- **Tests:** Profile Counts Python + Node, mocked real Chromium read-only audit no relationship clicks, Desktop screenshot, Windows integrated EXE and Android emulator. Initial failures were corrected (fake Playwright Page.is_closed, test English labels, Python Page.add_init_script signature, and counts UI accidental quote removal). Exact-head CI, real Instagram session acceptance and new preview EXE validation still required; **no stable release or automatic account operation performed**.


## 2026-10-12 — PR #85 merged (read-only optional audit / stuck login fixes)
- PR #85 merged to main at `a4f75ea4749399b5eac32004da3238fb32b2eeaf` after the **same exact head `8c87da65074173cdee043c52261b3fa1cb932b85`** passed all five GitHub Actions families: general CI, Profile Counts, real Chromium Desktop rendering, integrated Windows EXE/offline action tests, Android emulator screenshot/visual gate.
- Unfollow queues now exclude reviews still valid under the existing Following review metadata; the separate Followback Audit is **optional**, read-only and never a prerequisite for Unfollow. It checks candidates from imported Following minus Followers against the owner-visible Followers search, classifying explicit matches, stable explicit no-match, or inconclusive evidence without modifying relationships.
- Account recognition improved for labeled navigation avatars and own-profile Edit Profile fallback; login warning no longer silently stalls forever and automatic recognition can recover when the user opens the correct Chrome profile. Multiple/conflicting identities remain fail-closed.
- The affected Automations and Profile Counts UI was converted to English; other historical screens still contain Spanish copy, which requires follow-on English-only audit. The real owner's Instagram DOM and physical Windows/Android acceptance remain **not validated**.
- **Release**: last published stable remains `v120.43`; Windows test preview from run #38292268299 is available but not a release. No new version, APK or destructive Instagram changes published by this merge. Future v120.44 requires version bump, exact-commit QA and explicit authorization.


## 2026-10-14 — Verified v120.44 publication, release authorization consumed

- GitHub release https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.44 is a normal stable publication (not prerelease/draft), 2026-10-14 07:10:05 UTC, exact source `90337e23b8bb91b3b2720f73a958c85cea152f77`. Governed Actions workflow https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/38525933376 finished **SUCCESS**.
- Seven expected files verified: `IG-Cleaner-Pro-Android-v120.44.apk` (7,900,232 bytes), `IG-Cleaner-Pro-Automatic-Robot-Windows-v120.44.zip` (48,711,196 bytes), `IG-Cleaner-Pro-Desktop-v120.44.html` (3,347,216 bytes), optional desktop ZIP (1,419,292 bytes), logo, privacy and SHA256SUMS. Production APK signing identity, exact commit Android/Chromium visual evidence and Windows executable passed the governed gates.
- Separate validated PR #89 fixed release candidate vs published stable artifact assertions. No user data, authentication secrets, Supabase production tables or Instagram follow relationships were changed.
- After confirmed publication, consumed release-request authorization and recorded published run/commit, promoted `currentStableRelease=v120.44`, reserved `nextRelease=v120.45` with `authorized=false`. Desktop/Android development metadata now targets 120.45 only, not distributed as a release.
- Live Instagram signed-in action flows, actual Windows owner machine and Samsung installation, account scoped sync, and full English-only UI remain pending. PR #88 is separate and **not** included in v120.44.

## 2026-10-14 — English UI v120.45 continuation (PR #91; supersedes PR #88)

- Rebased the prior English UI work onto reconciled v120.45 development source without overwriting v120.44 published binary/version history. Android native translations, Desktop Review/Pending/Account, test protections and relevant CI gates are carried forward.
- Additional high-traffic English pass: 169 + 75 static labels, filters, Focus/Review/Pending/Import/Insights/Vault/diagnostics descriptions; over 60 Focus/recheck/session/audit status and confirmation strings; workspace navigation, dynamic toolbar controls, About Legal and Privacy copy. Bilingual Instagram DOM selectors and localized historic user strings are deliberately separate from app UI.
- **Data safety:** Guided Session statuses `pendiente`/`vacío`, legacy audit module `Seguidores que sigo`, review keys and browser state identifiers remain unchanged. English labels are derived at presentation. Native app preserves language-specific recognition tokens. Do not migrate stored keys for cosmetic translation.
- **Destructive action safety:** cloud delete stays opt-in, verifies the exact newly localized phrase `DELETE CLOUD` and signs out after deletion to avoid immediate re-sync. No deletion executed in development.
- Added `tests/android-native-english-contract.py` and `tests/english-ui-contract.py` to both CI and signed-release contracts; updated older Desktop/privacy assertions to match actual English UI without weakening export/deletion checks.
- **Pending acceptance:** system-wide generated JS strings and robot feedback still have legacy Spanish; final rendered wide/narrow Desktop, Android and Windows integrated EXE tests must pass on exact PR head. Live owner-signed-in Instagram confirmation/cancellation and optional audit require supervised acceptance; no Instagram relationship changes were executed. This is **development only**: v120.44 remains the stable official download; no authorization to release v120.45.


## 2026-10-14 — Static UI and collector CLI language audit (PR #92)

- After PR #91 was merged with five successful exact-head checks, continued the remaining static Desktop language audit on unreleased v120.45.
- Translated 42 long static instruction fragments and remaining labels in Review, Focus, Mutuals, Pending, Import, snapshot comparisons, Vault, diagnostics and confirmation dialogs. Audited 1,000+ rendered HTML source text nodes: zero still contain Spanish diacritics/inverted punctuation. This is **not** proof that all JS-generated text is English.
- Translated `tools/profile_counts_robot.py` terminal prompts, CSV errors, progress and argument help. Kept the Spanish/French strings used to recognize Instagram UI and page errors untouched.
- Expanded `tests/english-ui-contract.py` with static-HTML source text scan plus English CLI messages and multilingual parsing guard. CI should verify actual Desktop Chromium and Windows packaging as well as Android emulator before integration.
- Still pending: full audit of JS-generated status/error dialogs and live UI acceptance. Real signed-in owner Chrome, physical Samsung, and full language UI checks are separate. No v120.45 release authorization.

## 2026-10-15 — v120.47 dynamic Desktop English pass (development branch, not published)

- Source audit after PR #99 found many Spanish **rendered runtime strings** in Focus, Review, Mutuals, Pending, snapshots, account recovery, cloud delete confirmations, portable status reports and followback KPIs despite earlier static-only English checks.
- `fix/v12047-dynamic-english-desktop-20261015` translates more than 100 runtime occurrences using text-only substitutions (not changes to review IDs or saved state): active-batch notices, protection/verification prompts, Double Check/Recheck reset requests, filters and export report labels, migration dialogs and destructive-action confirmations.
- Adds positive/negative dynamic-copy assertions to the existing `tests/english-ui-contract.py`; preserved historical `pendiente` and `Seguidores que sigo` keys as well as bilingual Instagram DOM parsing.
- The language pass has NOT been verified on the owner's full real dataset or all reachable UI states. Exact-head Desktop Chromium, Windows EXE, Android emulator and CI must be green before integration. Untranslated secondary runtime messages elsewhere may remain and continue to be tracked under #86.
- Public stable remains **v120.46**, and newer v120.47 development cannot be published without an explicit release instruction.


## 2026-10-20 — Orden permanente GRANADA GRANDE (gobernanza; no release)

- El propietario exige bloques **más grandes y ambiciosos**, con entregables relacionados y funcionamiento de extremo a extremo. Vigente el protocolo maestro en `michels-lab/Michel-Software-Standards/standards/GRANADA_CONTINUOUS_BLOCK_PROTOCOL.md` y la copia local `.michelslab/GRANADA.md`.
- Para el siguiente comando GRANADA: leer HEAD, issues, PR abiertos, claims y este log; escoger un paquete de **tres o más entregables sustanciales relacionados cuando haya alcance real**, incluyendo implementación, prueba del flujo principal, errores/reintentos y validación. Un solo P0 indivisible puede ser suficiente; no inventar trabajo artificial.
- Si cualquier parte está ocupada por otra rama, requiere equipo físico, una cuenta de proveedor, resultados científicos que solo existen en el portátil o autorización del propietario, **aparcar con evidencia y pasar a otra subparte independiente**. Conservar identidad visual, datos, credenciales y estándares de publicación.
- Registro obligatorio: A/B/C con estados separados, ruta/PR/sha, QA **ejecutado** (no simplemente escrito), bloqueos, recuperación, reentrada. Esta actualización de política **no significa ninguna funcionalidad del producto implementada, probada ni publicada**.
- Repositorio: `michels-lab/IG-Cleaner-Pro`. En los siguientes bloques aplicar este alcance sin modificar los PR activos o trabajos no relacionados.


## 2026-10-27 — Windows reference Unfollow transport routing repair (child of v120.68; not released)

- Exact head d97eb522c1d2557605c7a537ed0674c79b7c2f29 of open release PR #262 failed 3/6 Windows-installed real Chromium local reference tests in run 40493835174: changed default to visible-menu Unfollow while ActionRobot never explicitly selected the reference transport. Root cause and CI reproducible without owner Instagram access.
- Isolated child branch keeps legacy visible default but explicitly routes real Windows worker Unfollow to owner reference, never Cancel Pending; WAL before one-shot GraphQL POST and fresh read-only Follow confirmation for green OK. Owner-reference Chromium fixture now explicitly selects that transport, preserving separate visible-action tests. Added worker AST contract and accepted-POST/stale-Following negative fixture. An initial global default restore failed two valid visible-action tests; reverted to keep both flows isolated.
- [Owning-repo audit](docs/GRANADA_WINDOWS_REFERENCE_TRANSPORT_ROUTING_2026-10-27.md). New exact-head CI and merge are pending. Published stable v120.67 unchanged; real user Windows Chrome acceptance and old saved cohort remain open (#164, #172).


## 2026-10-27 — Separate GRANADA P1: Desktop account chooser read-only while sync busy (source staged)

- Parent stable publisher v120.68 is still independent at Actions run `40499536879`; no release claim is made by this block. Issue #264 records first-attempt Desktop Chromium `Switch Account` chooser not visible and later same-SHA retry pass. Code review found a real early `S.busy` return that can hide the chooser during startup sync; intermittent trigger not conclusively reproduced on the owner device.
- New isolated branch permits opening only the **read-only** chooser during sync, checks action/sync admission afresh for every chosen account and prevents closing/switching on veto, reports an explicit safe reason code without exposing credentials, and preserves local reviews/saved accounts. Browser + Node VM negative tests cover busy sync, robot starting after opening, no delayed replay, successful later separate click.
- [Owning audit](docs/GRANADA_ACCOUNT_CHOOSER_SAFE_ADMISSION_2026-10-27.md). Merge/release/installed physical acceptance pending exact-HEAD QA; never alter current v120.68 publisher or its signed assets for this P1 follow-up.


## 2026-10-27 — GRANADA: independent live Followers + Following lists without ZIP (staged, not released)

- Owner clarified that current account Followers/Following must be retrievable directly from their authenticated Instagram Chrome, **as an alternative** to the historic ZIP, not merely the existing Followback Audit over imported batches. Previous `profile_lists_live.py` lacked a standalone user entrypoint, whole-list comparison, saved snapshot and direct list browser.
- Added guarded local read-only worker + token-protected loopback API + UI `Verificar seguidores y seguidos ahora` + complete per-owner saved snapshots with full Followers, Following, non-followbacks and fans, timestamp, paginated results, consent, cancellation, strict owner/session proof, no mutation and no old journal/click replay. Source is isolated from ongoing v120.68 governed publisher.
- Hardened `has_more` terminal proof; absent/contradictory pagination stays unavailable, never a false negative. Added offline tests, real Chromium local-fixture contract, general/Profile Counts/Windows/desktop CI entrypoints and integration audit at [docs/GRANADA_FULL_LIVE_INSTAGRAM_RELATIONSHIPS_2026-10-27.md](docs/GRANADA_FULL_LIVE_INSTAGRAM_RELATIONSHIPS_2026-10-27.md).
- Status separates source-submitted, exact-SHA QA, merged, release and physical owner acceptance. No real Instagram credentials or following/follower counts were fetched here. Human Chrome acceptance remains pending.

## 2026-11-18 — GRANADA: full cloud review GET/POST generation guard (unreleased)

- Found an A→B→A race **between REST calls**, not within a call: `readCompleteProfileState` paginates 9,896+ review rows but formerly guarded only account ID/owner, so return to A could combine GET pages from different generations. The 4-second scoped cache also omitted generation. `pushProfileState` could continue sending chunks from an earlier generation after the active slot switched.
- Capture and check owner + Instagram active account key + generation for whole GET scan, full cache, before/after preflight and every 500-row POST. Stop on any ABA change without replaying or deleting prior decisions. `tests/cloud-review-scope-cache.test.cjs` now exercises delayed second-page GET and delayed first/second chunk POST with real production functions; 9,896 historical pagination remains CI-wired.
- [Audit](docs/audits/2026-11-18-cloud-multipage-aba.md). User browser / two Windows windows / Android & HTML owner sync still unverified (#360/#371/#377). v120.80 stable unchanged; next v120.81 unauthorized, no release.

## 2026-11-18 — GRANADA P0: avoid false Pending Focus starts after second storage write fails (unreleased)

- Confirmed real source path: successful durable active cohort → rejected `savePendingOpened` after RAM marked all targets opened → no Chrome tabs or Reviewed dialog, with dropped in-memory counts and premature opening-history entries. New RAM rollback on failure, visible recovery and no attempted tabs or opening events until Pending opened ledger is durable; preserves the saved active cohort for manual recovery.
- Pending Double Check previously wrote normal cohort to disk, then added `reviewMode='double'` and performed a second quota-vulnerable save; now first write includes the double-mode flag. Persist cycle attempt ledger before mutating selection; reject failed cycle saves without requesting tabs; render Reviewed before tab requests and isolate individual popup exceptions. Defer open-history writes until both required ledgers succeeded.
- Extended `tests/focus-confirmation-storage-popup-regression.test.cjs` and `tests/pending-double-check.test.cjs` with production-code negative paths (quota, exact RAM identity, durable metadata, rejected dialog, thrown Chrome popup, explicit retry). See [audit](docs/audits/2026-11-18-pending-focus-two-ledger-durability.md). Official stable v120.80 unchanged; v120.81 not authorized. Owner #360/#371/#377 acceptance OPEN.

## 2026-11-19 — GRANADA P0 Focus Reopen consolidated; timer launcher deleted (source only)

- Root cause: `reopenActiveFocusBatch` and `reopenSafeFocusBatch` had two unsafe `window.open` loops; one exception stopped all later profiles, and the Safe path showed Reviewed after attempting tabs. Both could reopen resolved profiles. Dead `openFocusRows` used a delayed popup timer and falsely logged 'opened' though browsers may block popups; removed from source rather than hidden.
- New `igcReopenSavedFocusBatch` filters unresolved using the module's existing review predicate, renders owner Reviewed and direct links FIRST, refuses tabs if modal fails, catches each popup exception and warns, logs `reopen` after requests without claiming actual browser success. Secondary history and audit quota errors preserve the saved cohort.
- CI-wired real-source `tests/focus-reopen-recovery.test.cjs`: disabled/failed modal, all-resolved guard, first thrown popup with later requests, null noopener return, history/audit quota warnings, existing cohort and reviewed state preserved. [Audit](docs/audits/2026-11-19-focus-reopen-single-path.md). No public release; v120.80 unchanged, v120.81 unauthorized. Owner #360/#371/#377 acceptance OPEN.

## Granada 2026-12-08 — bloque de seguridad de robots Windows

- [PR #419](https://github.com/michels-lab/IG-Cleaner-Pro/pull/419), fuente `b39ac88deebc972f18dc9ab659be33d0e26628be`. Recheck histórico y de tanda reservan el diario y el perfil Chrome, revalidan la tanda guardada y evitan detener las olas con marcas de tiempo iguales. Se conservan el diario original y el formato local. [Causas y regresiones](docs/audits/2026-12-08-windows-robot-recheck-isolation.md).
- Windows offline: 168 pruebas de acciones, 86 de carriles y supervisión dual, 8 de Recheck histórico y 6 del interlock pasaron. Profile Counts registró 101 pases y 10 omisiones. La prueba de 40 perfiles reproduce el fallo con reloj fijo.
- [PR #419 integrado](https://github.com/michels-lab/IG-Cleaner-Pro/pull/419) en `c0b5e00439de0c99bf5a2116f16d1ca67f203e86`, con 8/8 controles exitosos en `13ff214ccfd874ef25822a40e4e88e23ba3d7c9b` y árbol de merge idéntico. [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48092484780/job/147569569366) verificó Chromium offline, instalación, arranque, actualización, desinstalación y conservación de datos de prueba.
- En el SHA del merge pasaron 6/6 workflows. Se repitieron las regresiones de Recheck y la comprobación instalada de Windows con datos sintéticos. [Windows en `main`](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48101303444).
- Ruta P0 58% → 58% (7/12). v120.83 sigue estable, publicador #45568444602 con 4/4 y nueve activos. #413 History y #418 recibo y manifiesto permanecen en sus ramas. Los cinco hitos de cuenta o dispositivo y el arranque físico #416 siguen pendientes. Esta operación usó solo datos ficticios y no solicitó publicaciones.

## Granada 2026-12-08 — aislamiento de ChromeLaneLease en Collector, LiveRelationships y DeveloperLiveProbe

- Rama `granada/chrome-lane-collector-live-20261208` (base `origin/main` `077a0034`). `Collector._run` (`tools/profile_counts_bridge.py`), `LiveRelationships._run_with_lease` (`tools/live_relationship_snapshot.py`) y `DeveloperLiveProbe._run` (`tools/developer_live_probe.py`) ahora adquieren `ChromeLaneLease` sobre su directorio Chrome antes de invocar `sync_playwright`, cierran `browser` antes de liberar el lease y fallan cerrado ante `ChromeLaneBusy` (liberando `ActionLease` en `LiveRelationships`). [Auditoría](docs/audits/2026-12-08-chrome-lane-collector-live-isolation.md).
- Pruebas locales Windows Python 3.12 (todas con mocks/subprocesos offline, sin Instagram real): `test_chrome_lane_collector_live_isolation.py` (4/4 OK), `test_profile_counts_bridge.py` (19/19 OK), `test_live_relationship_snapshot.py` (9/9 OK), `test_developer_live_probe.py` (5/5 OK), `test_robot_interlock.py` (6/6 OK), `test_historical_recheck.py` (8/8 OK). Conectado a `ci.yml` y `profile-counts-ci.yml`.
- Ruta P0 **58% → 58% (7/12)**. Estable publicada **v120.83** sin cambios; sin release ni toque a `#418`/`#413`. Siguen pendientes los 5 hitos físicos/reales (`#371`, `#377`, `#360`, `#164`, `#172`) y arranque `#416`.

## 2026-12-12 — Granada: durable manual activity + Main Repo root recovery

- Product candidate [#484](https://github.com/michels-lab/IG-Cleaner-Pro/pull/484), exact head `647c8ef575148a9ecda36c9dbec4c3865b57c00c`: both active HTML entrypoints stage per-profile open/reopen history and batch activity together, validate exact persisted base and scope, compensate on failed write, and refuse opening links or advancing counters if either ledger fails. Generic activity logging no longer overwrites stale/corrupt activity or throws on quota after a successful action. The English contract now requires truthful link-request wording rather than asserting tabs physically opened.
- Directed source-derived V8 fixtures: 294 assertions passed (142 manual selection/navigation, 152 review receipt); not physical Instagram acceptance. Exact hosted checks: Insta Cleaner integrated Windows app preview in_progress (48995445434); Desktop rendered UI success (48995445426); Android Developer Edition runtime success (48995445519); Android About rendered UI success (48995445481); Profile Counts feature tests success (48995445460); IG Cleaner Pro CI success (48995445454). Integration pending full green Windows installer gate.
- Main Repo #247 merged 964b0b0b: lossless exact master URL reclassification, retains strict owning-repo evidence and race guards; post-merge 3/3 workflows green. #248 merged 7132acaa: canonical read-only connector receipt validation, one project row/two reports/history preservation; both PR workflows green. No release or cross-project evidence fabrication. Existing central #245 will carry current child receipt; no claim of synchronization until merged.
- P0 remains 7/12 (58%); official stable v120.83; v120.84 held. No live Instagram account changes, data deletion or new Android features. Next: Windows gate, stale manual receipt and partial HTML coverage, five physical milestones.

## 2026-12-12 — Granada integration checkpoint: #484 green, #485 evidence authority

- [#484](https://github.com/michels-lab/IG-Cleaner-Pro/pull/484) merged `9f141a590b1880323c5a91dcfc7c63e13632300b` from exact `647c8ef575148a9ecda36c9dbec4c3865b57c00c`: 6/6 hosted workflows successful, including integrated Windows installer and Chromium. Prior scope 294 directed V8 assertions. No live Instagram actions.
- [#485](https://github.com/michels-lab/IG-Cleaner-Pro/pull/485), exact candidate `0e618df78533b71d73618d9de4291f48e557fb40`, retargeted to main after dependency integrated. Both active HTML entrypoints now freeze review metadata and relationship timestamps/coverage in manual receipts; reject a stale decision rather than overwriting newer work. HTML absence classification requires common verified date coverage for all shards; unknown/mixed/unreadable evidence stays neutral, known positives remain valid, late A→B→A evaluation cannot publish. Idempotent unknown risk adjustment. 273 source-derived V8 assertions passed (232 receipt/coverage, 41 legacy 30-profile quota); not physical acceptance. Hosted candidate checks: Android Developer Edition runtime in_progress (48996740305); Android About rendered UI in_progress (48996740253); Insta Cleaner integrated Windows app preview in_progress (48996740308); Profile Counts feature tests success (48996740181); Desktop rendered UI success (48996740342); IG Cleaner Pro CI success (48996740269).
- Master #245 merged `464051c2ec3a4d7a07b27c9b7797a22e4874af81` through new canonical connector validator; post-merge progress workflow 48996577234 success. This receipt was prepared before #484 merged; a follow-up central receipt is needed for the newer checkpoint. #247 and #248 remain integrated.
- Progress 7/12 (58%), official stable v120.83, explicit v120.84 hold, five physical milestones unverified. No data deletion, real account actions, new Android features, or release.
