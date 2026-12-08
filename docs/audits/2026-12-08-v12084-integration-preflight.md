# v120.84 integration preflight — 2026-12-08

This is a read-only release eligibility assessment, not a release request or physical acceptance receipt. Latest GitHub stable v120.83, exact tag source `23a4759b0aae444e876f54017050f59a252720e3`, nine assets, draft=false and prerelease=false. The manifest reserves v120.84; the prior one-use release request and override are consumed. All eight critical acceptance flags remain false. Do not change the request or publish based on this document.

## Source delta since stable

- [#419](https://github.com/michels-lab/IG-Cleaner-Pro/pull/419): Windows Recheck admission, ledger and isolation; [installed QA](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48092484780).
- [#420](https://github.com/michels-lab/IG-Cleaner-Pro/pull/420): ChromeLaneLease shared across Collector, LiveRelationships and probe; [installed QA](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130281).
- [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413): canonical account/generation journal and filter scope, abort obsolete reads; exact candidate 11390cce8adfae8b00c995ddba95cc5c612df6e9, six jobs pass, merge a6c16cd5452cb6d87470b7e179e2f3f10127d6af. Only progress docs differ between tested candidate and merge. [Installed QA](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48138008097).
- [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) English UI is not yet integrated. Prior candidate d18b1660660cb1cc4c307512191e929e1ee77e3e 9/9; concurrent combined candidate ace02915caf0c3ad25dd1073bea501d116d1026f preserves both account-switch regression changes. Four of nine jobs success and five in progress at cut; require the combined exact-head results. Do not substitute old results.

## Release and physical boundaries

No source version bump, publisher trigger, release request mutation, account data change or real Instagram action. The release publisher requires exact-source rendered Android/Desktop evidence, installed signed production Android, Windows installer/upgrade/startup, checksums and authorization. Five P0 physical milestones remain open: #371 real Focus quota and history, #377 independent signed-in Windows windows, #360 Focus counter persistence across reload/switch, #164 exact real Unfollow, #172 exact real Cancel Pending. #416 owner startup remains separately unverified. The existing stable release is the only owner-testable artifact. Do not ask owner to test an Actions preview or perform blind retry of real relationship changes.
