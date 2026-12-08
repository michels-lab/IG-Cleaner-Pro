# Windows robot Recheck admission and visit pacing

On Windows, both **Recheck saved batch** and **Recheck history** launched `ActionRobot._run` directly. The ordinary action entry point reserved the canonical journal and the scoped Chrome directory. Recheck could enter the same browser worker despite either reservation. Although Recheck only reads Instagram, `_save_recheck_result` writes the shared batch history or historical observations, so two writers could lose an observation or save against a resolved cohort. Older tests mocked `Thread.start` and checked observation semantics without exercising worker admission.

Both routes now acquire the existing journal and Chrome leases in the worker before browser entry. Saved-batch Recheck revalidates the exact pending ID and ordered targets under both leases. Busy or changed state stops before browser startup and releases any lease already held. An inaccessible journal root uses the existing busy response and preserves its contents. The original action journal and disk formats are preserved.

The wider Windows suite reproduced a second failure on `origin/main` `f9b8ddfff505101feda7fe3e7e9a895a31075c6e`. Serial navigation finalized the latest visit by looking up its timestamp as if it were a unique identifier. More than one visit can land on the same clock tick, including a previous visit whose finish time equals the next visit's start time. The worker could stop with a journal-drift message and leave an incomplete wave. Both serial paths now finalize the slot they just appended. Shared pacing behavior for callers that support interleaved visits, durable visit counts, saved rest windows and the fail-closed click journal are preserved.

The regression runs real Windows kernel locks and both entry points with an offline browser substitute. It proves blocked browser entry on either busy resource, exact batch revalidation, lease lifetime through a real observation write, and release for another job. The 40-profile state-machine regression uses one deterministic clock tick for all visits and tests four ten-tab waves. The admission and same-tick regressions failed before the corrections. The interlock suite also exercises child-process exclusion and recovery.

## Evidence

Windows Python 3.12 passed 168 action tests, 86 dual-window/worker tests, 8 historical Recheck tests and 6 interlock tests. Profile Counts ran 111 tests with 101 passes and 10 skips. No user export, authenticated browser profile or live Instagram session was used.

The exact [PR head](https://github.com/michels-lab/IG-Cleaner-Pro/pull/419/checks) `13ff214ccfd874ef25822a40e4e88e23ba3d7c9b` passed 8/8 checks. The [Windows job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48092484780/job/147569569366) passed the offline Chromium regressions, installed-app launch, upgrade, uninstall and fixture preservation. GitHub integrated the same tree in `c0b5e00439de0c99bf5a2116f16d1ca67f203e86`. Physical two-login and live action acceptance remain open. The published stable v120.83 predates this work.

All six workflows on merge SHA `c0b5e00439de0c99bf5a2116f16d1ca67f203e86` completed successfully. The [post-merge Windows job](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48101303444) repeated the busy-resource and stale-cohort regressions and verified installed launch, upgrade, uninstall and local fixture preservation.

The work is independent of the Automations History read changes in [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413). The release receipt, manifest, and release authorization lifecycle are tracked in [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418). [Progress](../PROJECT_PROGRESS.md) · [Scope decision](../product-reviews/2026-12-08-windows-robot-guardrails.md).
