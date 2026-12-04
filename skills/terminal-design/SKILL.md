---
name: terminal-design
description: "Design or review terminal interfaces and CLI output for clear, immediate, honest interaction. Use for keyboard/focus behavior, setup and onboarding, attention layout, terminal motion, resizing, Unicode, cleanup and real-terminal verification."
---

# Terminal design

Make keys act promptly, put consequential state first and report real progress.

## Establish the surface

Read the target repository's terminal conventions, accessibility goals and data model. Resolve runtime, captures and checks from its current instructions or adapter. Use the existing authoritative operation model; a screen should not invent another source of truth.

Run the real binary in a terminal and capture the baseline before redesigning it.

## Method

1. Name the user's task and the most consequential moment: a blocked operation, failing check, completed action or required decision.
2. Order information by attention: what needs action, what is running, then history. State what happened, why and what the user can do.
3. Exercise every action by keyboard. Keep focus predictable, selection stable across refresh, Escape responsive and navigation available during effects.
4. Preserve terminal restoration on normal exit, error, interrupt and relevant disconnect paths. A static rendering test does not establish cleanup in a real process.
5. Give motion a state-related purpose and match it to frequency. Avoid delaying repeated controls. Derive frames from state and elapsed time where practical so any frame and the still state are reproducible.
6. Exercise zero, one and many rows/actors; long names; wide and combining characters; narrow windows; resize during refresh; monochrome; reduced motion; and an unavailable backend.
7. Keep current and historical state distinguishable. Do not animate fabricated progress or imply completion from absence.
8. Compare alternatives for unresolved design questions, then use an independent uncoached task to judge the result.
9. Measure input responsiveness, idle resource use and representative load. A pleasant effect does not excuse blocked input or excess CPU.

## Evidence

Provide real-terminal before/after captures with size and environment, keyboard task results including exit/recovery, adverse-state coverage, reduced-motion behavior and measured performance. Label platforms and terminal types still untested.

Use current project branding and motion preferences rather than importing LangSpan's product-specific defaults. Continue within the approved design scope; seek a decision only for a material unresolved identity or product change.

## References

- [Provenance](references/provenance.md) for the original terminal methods.

Use usability-research for discoverability and performance-engineering for latency.
