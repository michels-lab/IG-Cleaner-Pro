# 2027-01-02 — Profile Counts first-pass recovery (#551)

Base f8732c755622dc888785de4025e696eebe150bce, integrated #552. A successful reading is fsynced to the dated history before latest-index CSV replacement. A process exit or exhausted rename retries can leave a durable success missing from the index, causing the first-pass queue to visit it again.

Candidate reconciles selected account/cohort after worker admission and before scheduling first-pass visits. Only valid dated successes missing from the verified index are considered; newer/equal failed index evidence, unselected rows, verified index rows, other accounts and conflicting historical observations are preserved. Atomic guarded index save remains mandatory; no history writes or synthetic audit receipts. Three offline fixtures cover interrupted commit/restart, idempotence, selected scope, conflict/newer evidence, and failed recovery write.

This is bounded first-pass repair, not a general transaction log, cross-process lock, audit-cycle completion recovery or proof of the original Windows handle cause. Non-success attempts not in dated history may still need rechecking. Explicit owner start/resume and platform verification remain required. No physical acceptance, release or increase from 7/12 (58%). Standards untouched by owner scope. Exact hosted QA pending.
