# File steward: repository file audit

All tracked files classified; Markdown/text docs inspected with size cap. Binary/research-content validity and untracked files not assessed.
No file is auto-deleted or declared unused.

## Coverage

Tracked: 577; classified: 573; readable documents: 203; above read cap: 3; findings: 6.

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
| document | 199 |
| index | 6 |
| installer_metadata | 1 |
| source | 59 |
| test | 169 |
| text_metadata | 2 |
| web_ui | 7 |
| workflow | 12 |

## Findings (human review required)

- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/UPDATE_AND_STATE_MIGRATION.md: Missing: docs/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md. Next: Fix link or restore target (ID 8061313a9f06a2a1)
- **CONFIRMED / BROKEN_RELATIVE_LINK** docs/UPDATE_AND_STATE_MIGRATION.md: Missing: docs/docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md. Next: Fix link or restore target (ID 1eed8bdccf588c59)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md. Next: Fix link or restore target (ID 96fe7f5aa7855aed)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md. Next: Fix link or restore target (ID d34dbdedaafa4d6f)
- **CONFIRMED / BROKEN_RELATIVE_LINK** release/RELEASE_NOTES.md: Missing: release/docs/GRANADA_V12070_FINAL_RECEIPT_2026-10-27.md. Next: Fix link or restore target (ID 5c362704fd56e07f)
- **REVIEW / POTENTIAL_UNLOGGED_CHANGES** PROJECT_LOG.md: 13 implementation/config paths changed since this log's last commit; examples: android/app/src/androidTest/java/com/michelslab/igcleaner/AboutRenderTest.java, desktop/ig_cleaner_pro_v120_27_synced_companion.html, index.html, tests/android-contract.py, tests/cloud-list-snapshot-freshness.test.cjs, tests/test_android_visual_transfer.py. Next: Inspect diffs and reconcile only meaningful decisions/results in the canonical log (ID 3da8f98f105bce20)

Complete path → purpose/role/certainty list lives in FILE_GOVERNANCE.json. SUMMARY.json has counts only for master polling.
A dated file, duplicate, or suspicious name is an **investigation candidate**, not unwanted material.
No historical science cases, audit logs or evidence may be deleted automatically.
