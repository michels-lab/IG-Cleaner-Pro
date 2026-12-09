# Audit recovery: durable identity collision guard — 2026-12-08

Follow-up #360/#371 after #436 merge 6260e24f13da30ea0d3096264007a631ac540a8a. Reproduced against exact source: conflicting same-ID IndexedDB/fallback rows produced ready=true instead of blocking recovery (negative V8 fixture failed). The old RAM-only guard also did not see a durable ID written after hydration. No Instagram actions, no account data, no deletion.

Fix: reject contradictory normalized evidence before fallback reconciliation; check durable ID inside its IndexedDB read/write transaction before insertion; exact replay is idempotent; conflict aborts the entire transaction and cannot downgrade to fallback. Preflight fallback identity, compare fallback bytes during recovery, refuse contradictory fallback writes, read back fallback persistence before reporting success. Unavailable/stale workspace render hides previous rows/session and presents count unknown rather than zero. Bytes remain untouched on conflict. No cross-storage atomic lock across all windows; simultaneous fallback read/write still has a race between compare and set; no production cloud upsert redesign or legacy migration.

Synthetic V8 adapters passed 77+68 assertions; adapters model IndexedDB transaction callbacks, not actual Chromium. Exact GitHub CI and installed runtime required before merge. Real account acceptance and release hold unchanged.

Real Chromium regression added to existing rendered workflow: actual built standalone with isolated file origin, real IndexedDB late durable ID, atomic abort, exact replay and reload with contradictory fallback; UI count unknown and bytes preserved. Runtime result pending; no live network.
