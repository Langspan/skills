# Investigate context and cache cost

Measure the installed model and harness. Providers and hosts differ in caching boundaries, lifetimes, prompt assembly, compaction, tool deferral and accounting. Do not treat a video's price ratio, subscription limit or old model behavior as a current contract.

## Capture the experiment

Record model, host version, effort configuration, tools, task, input history, prompt/context changes and terminal usage. Separate uncached input, cache reads, cache writes, output and any reasoning tokens the host reports. Use the provider's current accounting definition; avoid adding fields that overlap.

A hit percentage without token counts, misses and prices is insufficient to estimate cost. Subscription usage and API-priced tokens may not correspond directly. Missing final usage remains unknown; partial event totals are lower bounds if later work may be absent.

## Test a suspected cause

1. Identify the costly transition: model switch, compaction, an idle interval, tool changes, growing history or changing prefix content.
2. Compare matched tasks with a stable setup and with the single change. Retain failed and incomplete runs and an identical-setup control where noise matters.
3. Inspect actual cache fields and complete session cost, not only the next turn's hit rate.
4. Determine whether a larger next-turn cost is offset by cheaper later work or better accepted output.
5. Keep the authorized quality boundary fixed. Fresh context or a capable model may be worth a cache miss.

## Design stable context where supported

Keep shared instructions and tool definitions stable within their intended cache scope. Place volatile dates, IDs and counts after stable material when the host permits it. Append new observations rather than rewriting prior evidence unnecessarily.

Load relevant skills and tools on demand when the host supports deferral. A CLI can reduce a tool schema's context footprint, but still needs safe argument handling, complete output and observability; MCP can provide useful structured access. Compare actual total work and permission surfaces rather than choosing by fashion.

End or summarize a session at a useful task boundary. Do not keep an idle agent awake merely to refresh a cache, and do not compact repeatedly without a context or cost reason.

## Historical source

LangSpan's [prompt-cache reference](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/performance-engineering/references/prompt-cache.md) includes creator-reported experiments and host-specific claims dated December 2026. This adaptation intentionally removes their numeric ratios and fixed idle/model-switch prohibitions. It preserves the experiment and accounting questions; no efficiency improvement is claimed.
