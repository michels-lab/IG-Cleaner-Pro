# 2026-12-30 — #545 Focus cold boot and review confirmation

Owner on v120.96 reports account B's Following 30-profile bulk confirmation does not close after OK. Account A works. Console shows `Cannot access 'IGC_FOCUS_ROW_FIELDS' before initialization` and `igcLiveConfigLoad is not defined`. Login, manual opening and Automations on B now work; restart persistence not yet owner verified. Sessions are not changed.

## Root cause and change

On main base `c6550b7e545416a6aa8776c237659396a3bb809b`, the first desktop script calls loadActiveFocusBatch() before its compact v2 row schema is initialized; valid durable rows are incorrectly flagged unreadable. The source-level regression reproduces the exact ReferenceError with a saved 30-row v2 cohort. Move the single schema declaration before boot, retaining codec semantics and byte preservation. The initially open Live settings HTML details element also carries a premature inline handler calling a function assigned in a later script. Bind its toggle and reload listeners after the automation module has initialized, with a normal initial scoped load for the open panel when the bridge is present.

## Evidence and limits

Local Node 24 regression fails on original exact HTML blob `aff21d22db7caec2f59d1facd6665dcb25bf2e94` and passes on corrected blob `e301992955aec17c8483373894bddcb4a11d55b7`. It executes production boot order, decoding, local ledger transaction, history and bulk confirmation with simulated DOM/storage adapters. Covers 30 saved rows, offline sync exception, first-account preservation, restart, stale concurrent write refusal without modal closure, late settings bindings. Syntax check PASS. Actual installed Windows/Chromium not run locally (Chromium executable absent); exact hosted CI and real UI test pending. The owner-specific post-OK failure may also involve a separate storage conflict, so do not close #545 yet. No real account actions, no cookies, no data changes, no release. Overall route remains 7/12 (58%). Other active PRs #542 and #543 own shared project/progress logs and release receipt; leave their files untouched. MASTER_SYNC_BLOCKED pending canonical merge/reconciliation.
