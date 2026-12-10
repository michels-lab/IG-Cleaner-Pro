# Focus durable readback — 2026-12-10

#360/#371/#448. Cohort and bulk confirmation treated normal-return storage calls as durability; rollback could overwrite competing writes or a switched account. Exact readback and frozen scope now protect save/clear/prune/recovery, stale RAM and multi-ledger confirmation. Compensation only touches attempt-owned bytes in unchanged scope. Regression covers silent refusal, competing writer, scope switch, stale RAM and an actual Chromium quota fixture with 30/789 synthetic profiles. No second store, cross-tab ACID, live account actions or release. Exact CI required.

### Follow-up within #466

- Real Node CI exposed unrelated Following globals in the Pending-only VM. Select the preflight map by batch kind; keep the original Pending fixture unchanged.
- Unconfirmed Pending retry checks durable opened/decision snapshots, exact readback and frozen workspace; compensation only touches bytes written by this attempt in the same scope. Profile history writes require exact readback; rejected history restores in-memory events.
- Added regression fixtures for silent refusal, competing history failure, account switch, newer Pending decisions and history readback. No claim of cross-tab ACID or atomicity across independent browser keys.

- Second Node run found the quota alternative fixture extracted prune/clear without loading the new production helper. Fixture now loads the real verifier and tests silent deletion refusal in both isolated paths (no weakened assertion).
