# Granada — Focus storage capacity and cloud review atomicity (#371, #545, #360)

Base main `dc3c04c7c7492e25efb922453ff914f887990e42`. Current official stable [v120.97](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.97), exact tag source `7b4b3a7099dabc6b8da93cce6dbd02157a961d73`, 9 assets. No new release. Mutuals selection logic excluded (previous implementation #526).

## Root cause and changes

- v120.97 writes whole review ledgers and history in synchronous scoped localStorage. Capacity exhaustion blocks normal confirmation and cancellation; cancelling is not a prerequisite of normal batch progression. Fail-closed rollback is correct but does not reclaim headroom. Earlier v3 dictionary compression does not cover many repeated default row fields.
- v4 preserves v3 dictionary and encodes absent fields and exact defaults with two masks. All existing v2/v3 and plain histories remain readable; v4 is chosen only where smaller. Unknown formats now fail closed in the new reader. Windows recovery decoder supports v4 comparisons and rejects malformed records. No decisions, events or profile identities removed by migration. Portable in-memory export remains plain.
- Cloud reconciliation validates scoped disk and RAM evidence, omits unchanged or absent-empty keys, orders legitimate shrinking writes ahead of growing writes, verifies every write and final state, and conditionally compensates; does not overwrite concurrent changes. Failed cloud write does not publish RAM decisions. Focus ledger error now identifies a redacted logical ledger and attempted UTF-16 size when quota fails.

## Evidence — synthetic, no account data

- New production-source regression `tests/focus-large-ledger-quota.test.cjs`, both HTML entrypoints: 10,000 synthetic profiles; original v3-only representation rejects confirm/cancel at fixed simulated capacity. v4 saves 178,890 UTF-16 code units (13.0%, 1,377,941 → 1,199,051) in that fixture. Same capacity permits normal 30-profile confirmation and a later cancellation; confirms prior reviewed state, reload and account A-B-A preservation. Redacted quota diagnostics asserted.
- Existing history v2/v3 migration, malformed v4, stale writer, both HTML batch workflows and other targeted tests: 9/9 Node scripts PASS. Cloud regression includes synthetic 40,000-row page, unchanged writes, silent refusal and rival window.
- Native recovery 97/97 offline Python tests PASS, including v4 comparison and malformed records, not installed Windows QA.

## Release holds

Draft source only. No claim of unbounded capacity or IndexedDB migration. v120.97 and earlier readers cannot interpret v4: verify safe upgrade/downgrade/portable-backup conversion across standalone HTML/browser origin, Windows installed and Android before activation in a released artifact. A genuinely full browser can still fail closed; design resumable transactional high-volume storage migration rather than remove review evidence. Exact hosted CI, cross-version recovery, rendered/runtime Windows, Android, cloud real account and owner physical acceptance not yet verified. No version bump, technical release request or account action. MASTER_SYNC_BLOCKED: existing master PR #329 exact head `0d41816eda25058d89c6328371d47b91aaa95dc9`, run 52776941085 failure; reconcile after provider recovery. Progress remains 7/12 (58%).
