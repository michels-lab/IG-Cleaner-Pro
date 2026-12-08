# File steward: repository file audit

All tracked files classified; Markdown/text docs inspected with size cap. Binary/research-content validity and untracked files not assessed.
No file is auto-deleted or declared unused.

## Coverage

Tracked: 548; classified: 544; readable documents: 184; above read cap: 2; findings: 9.

## File roles

| Role | Count |
|---|---:|
| agent | 9 |
| asset | 20 |
| bitacora | 1 |
| build_script | 6 |
| config | 74 |
| database_migration | 7 |
| database_schema | 1 |
| document | 179 |
| index | 6 |
| installer_metadata | 1 |
| source | 59 |
| test | 160 |
| text_metadata | 2 |
| web_ui | 7 |
| workflow | 12 |

## Findings (human review required)

- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/PROJECT_PROGRESS.md: Missing: docs/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md. Next: Fix link or restore target (ID 21d3a960d83f865a)
- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/PROJECT_PROGRESS.md: Missing: docs/docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md. Next: Fix link or restore target (ID 43f9e3af91f2b36f)
- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/PROJECT_PROGRESS.md: Missing: docs/docs/audits/2026-11-24-visible-owner-controls-viewport.md. Next: Fix link or restore target (ID b7b89c0ec3f42069)
- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/UPDATE_AND_STATE_MIGRATION.md: Missing: docs/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md. Next: Fix link or restore target (ID 8061313a9f06a2a1)
- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/UPDATE_AND_STATE_MIGRATION.md: Missing: docs/docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md. Next: Fix link or restore target (ID 1eed8bdccf588c59)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md. Next: Fix link or restore target (ID 96fe7f5aa7855aed)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md. Next: Fix link or restore target (ID d34dbdedaafa4d6f)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12070_FINAL_RECEIPT_2026-10-27.md. Next: Fix link or restore target (ID 5c362704fd56e07f)
- **REVIEW / POTENTIAL_UNLOGGED_CHANGES** PROJECT_LOG.md: 8 implementation/config paths changed since this log's last commit; examples: android/app/src/androidTest/java/com/michelslab/igcleaner/RememberedAccountSwitchTest.java, android/app/src/main/java/com/michelslab/igcleaner/MainActivity.java, android/app/src/main/java/com/michelslab/igcleaner/NativeAccountScope.java, android/app/src/main/java/com/michelslab/igcleaner/SyncApi.java, tests/android-contract.py, tests/multi-instagram-contract.test.cjs. Next: Inspect diffs and reconcile only meaningful decisions/results in the canonical log (ID e6108d03d232e052)

Complete path → purpose/role/certainty list lives in FILE_GOVERNANCE.json. SUMMARY.json has counts only for master polling.
A dated file, duplicate, or suspicious name is an **investigation candidate**, not unwanted material.
No historical science cases, audit logs or evidence may be deleted automatically.
