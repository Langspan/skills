# Diagnose a store change

Identify authoritative bytes first. Durable events, receipts and retention snapshots may establish retry and restart truth; a derived search index can be rebuilt. A rebuild strategy for the latter can destroy evidence if used for the former.

Use a disposable database or a consistent backup. Copying only the main SQLite file can omit committed WAL state; follow the actual backup method supported by the application and SQLite.

1. Trace the transaction that commits state, durable effects and retry receipts. Follow every error and lost-acknowledgment path before batching or changing write ownership.
2. Populate representative history, skew and page sizes. Measure selective and worst supported reads. Inspect query plans for seek/filter/order behavior and temporary sorting, while recording added write cost.
3. Separate time executing a statement from time obtaining the write transaction. Hold a reader while writes occur, then observe checkpoint progress, WAL size and bounded busy handling.
4. Migrate a real older disposable store. Interrupt at relevant boundaries, reopen and replay. Compare state, retry identity and surviving historical evidence.
5. Distinguish event time, observation time, receipt time and migration time. A migration that assigns one timestamp to old rows does not recover their individual historical order.

Use the locked database/library versions and target repository's real integration checks. SQLite plan text can change between versions, so avoid asserting incidental wording when the intended property is access behavior.

References: [SQLite WAL](https://sqlite.org/wal.html), [query-plan guide](https://sqlite.org/eqp.html), and [historical LangSpan investigation](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/performance-engineering/references/sqlite-store.md).
