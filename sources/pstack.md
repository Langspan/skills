# pstack: project verification generation and maintenance

Source ID: `PSTACK-VERIFICATION-2026-12`. Inspected 6 December 2026. Author: **Lauren Tan**. License: **MIT**, with the original [copyright and permission notice](../licenses/Lauren-Tan-pstack-MIT.txt) retained in the collection and both affected installable packages.

## Inspected source

The selected files come from the host-neutral [backnotprop/pstack mirror at bbbb41f4b3545c444bbe0ffb6d67b2129af06c76](https://github.com/backnotprop/pstack/tree/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76). The original plugin is [Lauren Tan's pstack in cursor/plugins](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack), the upstream revision recorded by the mirror. The mirror makes the source accessible across hosts; it is not the original attribution for these methods.

| Source file | Material adapted |
| --- | --- |
| [create-verification-skill/SKILL.md](https://github.com/backnotprop/pstack/blob/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76/skills/create-verification-skill/SKILL.md) | Discover the real app and existing harness; generate a project-local procedure; launch, doctor, drive, capture evidence and clean up; run it before claiming it works. |
| [maintain-verification-skill/SKILL.md](https://github.com/backnotprop/pstack/blob/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76/skills/maintain-verification-skill/SKILL.md) | Reuse the verification path, separate documentation drift from a harness gap or product regression, keep evidence through cleanup, and allow a no-change outcome. |
| [LICENSE](https://github.com/backnotprop/pstack/blob/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76/LICENSE) | Original MIT notice, Copyright (c) 2026 Lauren Tan. |

## Where it is used

The canonical method is [engineering-review/references/runtime-verification.md](../skills/engineering-review/references/runtime-verification.md), with a [procedure scaffold](../skills/engineering-review/assets/verification-procedure.md). Both are bundled into `langspan-skills` so the single installed entry supports the workflow. `resources-sync.json` checks the copies and their notices for drift.

The existing `audit` action can identify a missing verification path. The existing `fix` action creates or maintains the selected path within the user's authority. Project-specific commands and helpers belong in the consuming repository, using its current tooling and conventions.

## Adaptation decisions

- Reuse the five verification responsibilities and the requirement to execute the procedure before calling it verified.
- Keep routine work scoped to one affected journey and relevant failure paths. A full feature-map pass is optional, based on the requested scope and risk.
- Reuse an existing script or runbook. Generate a host-specific project skill only when useful and after checking actual discovery conventions.
- Keep extra agents, formal models and recurring schedules optional. No scheduler, plugin, upstream installer or executable helper is imported.
- Preserve established authorization and independent acceptance. Verification-only maintenance does not authorize product changes, and a failing check must not be rewritten merely to pass.
- Keep evidence after cleanup and remove only resources owned by the run. A dry-run name does not establish that its effects are contained.

The Samwise screenshots supplied by the owner helped identify how the methods were composed. They are reference evidence, not a license for reproducing that bot's instructions. This change adapts the two MIT-licensed pstack files above; it does not export Samwise's prompt or depend on Grok, a specific model, or a cloud-agent service.

## Evidence and revisit condition

The source contains procedures, not a controlled demonstration of a productivity gain for LangSpan Skills. Packaging checks establish availability; isolated behavioral scenarios establish only the observed tasks. Consult [evaluation and evidence](../docs/evaluation.md) for recorded results and limitations. No throughput or reliability claim is inferred from attribution or installation.

Revisit this adaptation when a consuming project exposes a failed cleanup, stale candidate, weakened expectation, unusable generated path, or excessive work for a small change. Update the mechanism or narrow the guidance while retaining the failed attempt.
