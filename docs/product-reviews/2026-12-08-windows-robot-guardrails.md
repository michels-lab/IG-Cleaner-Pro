# Windows robot guardrails · Granada 2026-12-08

Scope is the Windows Recheck and visit scheduler in IG Cleaner Pro at `f9b8ddff`. Applied three review lenses in one maintainer session. Local regressions supply the evidence below. Frequency on the owner's installed app remains unknown.

| Lens | Observation and decision | Smaller alternative and acceptance |
| --- | --- | --- |
| Contrarian | P1. Two offline Recheck entry points bypassed both leases. Chrome's own exclusion could prevent a duplicate launch in some installations, but would leave local journal writes uncoordinated. | Leaving the Chrome profile unchanged and using existing OS and journal leases avoids redesign. A busy lease must prevent every browser call in both entry points. |
| User advocate | P1. When a different process resolves a cohort between request and startup, an old selection can still open profiles. A blocked status with explicit retry preserves the operator's decision. | Refreshing the page alone leaves the race. Archive or replan the saved cohort after initial selection and verify zero browser calls and byte-preservation of the replacement. |
| Systems architect | P1. A serial visit ledger incorrectly assumed unique wall-clock timestamps. Repeated ticks caused Windows test runs to stop and may explain some short batches. The owner's physical scenario remains unverified. | Avoid a new journal format. Close the slot just appended in serial navigation. Require all 40 targets to run under a frozen clock and keep the old interleaved visit tests. |

Trust and scope decision. Keep the change local and synthetic, preserve owner/account scoping and log formats, and defer any broader change in mutation scheduling. This block trades brief contention for journal consistency and leaves #413's History scope alone. A second Windows login, the owner's real clock and browser state, and actual action outcomes remain independent verification work. [Regression evidence](../audits/2026-12-08-windows-robot-recheck-isolation.md).
