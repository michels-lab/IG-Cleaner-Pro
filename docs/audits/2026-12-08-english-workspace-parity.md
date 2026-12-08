# Granada — English workspace parity and native History, 2026-12-08

Continuation of #142 after #143 exact-head 9/9 and merge 51efc9e64650956b06ab35e87f3cc158d88a7635. One coherent follow-up; no replacement of distinct platform implementations.

- Web index: 55 matching previously validated translation groups (56 occurrences), 13 mixed-language follow-ups, 25 additional contextual UI label occurrences.
- Embedded Android workspace: 60 matching groups (61 occurrences), 13 mixed-language follow-ups and 27 contextual occurrences, preserving Android-specific behavior.
- Desktop: 13 mixed-language follow-ups and 16 contextual occurrences, including Automations navigation and current status labels.
- Installed Windows History: translate native panel labels, periods, outcomes, partial/unknown messages, aria labels and refresh text; clear stale data-history-partial metadata when the journal is cleared. Announce status politely and atomically. No bridge operation, persisted history classification, origin, count, owner/account generation, endpoint or relationship action change.
- Tests: extend the existing scoped runtime language contract to Web/Android/native History; adapt only presentation assertions in the real Chromium History fixture and assert old completeness metadata is gone synchronously during account switching. Exact current candidate CI/installed gates required. This is scoped parity, not a claim that all application text is English.

No release request, version change, live Instagram action, Developer Edition work or owner physical acceptance. v120.83 remains stable; v120.84 reserved and held. Global P0 58% (7/12).

## P0 Focus safety continuation (#371/#360)

The failed-save retry was scoped to active account and current mode only. Returning A → B → A, or changing authenticated owner with a matching workspace key, could reuse a stale unsaved preview. Capture the canonical owner and generation alongside account and mode; both Retry and the explicit local diagnostic export reject a different scope. Legacy standalone mode without a generation keeps its existing null-scoped behavior. The export uses only the redacted diagnostic string, a fixed logical key name and allowlisted error codes; arbitrary exception names, storage key values, account IDs and usernames do not enter it. No automatic upload or deletion, no persisted schema changes. Reset the volatile write attempt before a new save; diagnostic button appears only on failed saves with a report.

The first #421 candidate passed Desktop local-app and Profile Counts jobs, but real Chromium navigation still expected Spanish tab captions. Update only those visible-label expectations; retain four tabs, keyboard, geometry, one-action and one-account assertions. Extend real-source Focus fixtures for owner/ABA rejection and local redacted download across Desktop and standalone. Fresh exact-head CI required; physical #371/#360 remain open.

## 2026-12-08 continuation: exact CI privacy contract and Windows startup

Run 48155260872, job 147792785081, failed at `focus-quota-alternative.test.cjs:67` because the older test expected the physical key, conflicting with the new fixed logical `activeFocusBatch` name. Keep the redaction; verify both quota and denied storage do not disclose the physical key. Direct V8 execution of both exact production diagnostic functions confirmed v4/v2, attempted size and privacy. The candidate now also fixes a separate Windows lifecycle defect: `chrome.wait()` previously ignored nonzero exit codes, and generic raw exceptions exposed paths without a reproducible failure stage. The native launcher returns failure on nonzero exit, retains existing controller/socket/mutex cleanup, and displays bounded version, phase, fixed error class and numeric Windows/Chrome codes without raw exception text. Regression tests exercise both slots, chooser failure before any workspace creation, thread/launch failure, and missing metadata. This is a consolidated P0 continuation of the existing candidate, not a new branch or an accepted physical startup fix. No Instagram account action or data deletion; exact-head CI and owner #416 remain mandatory.
