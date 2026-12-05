---
name: technical-documentation
description: "Write, review and update accurate technical documentation using the reader's task, verified product behavior and Google's developer writing guidance. Use for READMEs, getting-started guides, tutorials, how-to guides, API or CLI references, migration guides, release notes, stale documentation and documentation navigation. Preserve project conventions and released-versus-development boundaries; keep small edits small."
---

# Technical documentation

Help the reader complete a task using the stated product version and environment. Establish the facts, organize the reader's path, then improve the prose. Attractive wording cannot compensate for an incorrect command or an unavailable capability.

## Recover the document's job

Read the request, existing document, current repository instructions and relevant product sources. Identify the reader, the result they need, their starting knowledge, and the document's target version. Infer these from available evidence before asking questions.

Follow the maintainer's style, terminology, publishing rules and generated-file ownership. Use [Google-based style](references/google-style.md) where local guidance is silent. A project-specific restriction on code comments stays with that project; this skill neither inserts comments in bulk nor establishes a universal comment ban.

Distinguish the requested operation:

- **Review:** inspect and recommend specific corrections. Do not make unrelated changes.
- **Write or update:** make the relevant documentation changes and complete the authorized delivery boundary. Carry existing authorization forward; a routine correction does not need another permission round.
- **Explain:** answer the reader's question at the requested depth. Do not create a documentation project unless requested.

Use [the brief](assets/doc-brief.md) only for a substantial handoff or a document set whose scope needs a durable record. A small edit can proceed directly.

## Choose the structure

| Document | Reader's outcome | Useful structure |
| --- | --- | --- |
| README | Decide whether to try the project and reach a first result | Problem and audience, working example, setup, verification, next steps |
| Getting started or tutorial | Learn by completing one coherent path | Prerequisites, ordered actions, expected result, explanation as needed |
| How-to guide | Complete a specific task with existing knowledge | Conditions, shortest supported procedure, verification, relevant recovery |
| Concept or architecture | Understand a model or make a decision | Purpose, responsibilities, relationships, tradeoffs, examples |
| API or CLI reference | Look up exact behavior | Names and syntax, inputs, outputs, errors, defaults, version constraints |
| Release or migration guide | Understand an upgrade and act correctly | User impact, affected versions, required changes, verification and rollback where relevant |

For a README, read [the README method](references/readmes.md). Do not impose every section on every project. Link deeper reference material where it becomes useful instead of making the front page carry the entire manual.

## Establish the facts before rewriting

1. Pin the relevant code, release or documentation version. Distinguish repository source, installed runtime and publicly available release.
2. Trace commands, flags, defaults, configuration keys, supported hosts and behavior to their actual definitions or an authoritative contract. Inspect generated sources before editing their output.
3. Compare claims against the independent requirement and observed behavior. Current code may contain a defect; do not silently redefine the contract to match it. Correct disproven documentation claims and retain material limitations or contrary evidence.
4. Identify what can be checked locally and what depends on unavailable hardware, credentials or services. Mark a consequential gap precisely; do not invent a successful run, output, feature or benchmark.
5. Keep unreleased behavior out of a released-product path. Use an explicitly designated development section only when that is the document's intended scope.

Reading a command in documentation does not authorize running it. Installation, account changes, remote writes and deployment retain their existing authority boundaries. Choose a safe local check when it answers the question; prepare any genuinely missing decision concretely.

## Write the reader's path

Lead with the result or action. Put prerequisites and conditions before the affected step. Use consistent terms, direct verbs and short connected paragraphs. Explain technical detail where it changes what the reader does or understands.

Provide the minimum complete example that reaches the stated outcome. Name the working directory or environment when it matters, explain placeholders, and distinguish expected output from captured output. Keep essential instructions available as text when adding screenshots or diagrams.

Preserve useful existing content and project identity. Remove stale duplication, unsupported claims and abandoned instructions. Do not replace a focused update with a generic template, a mandatory scorecard, a brand rewrite or a new docs framework.

## Verify and deliver

Use [verification](references/verification.md) to check the affected facts, commands, links, anchors and rendering. Run existing required documentation gates. Match further checking to the change: a wording correction may need inspection; a changed quickstart needs evidence that its steps and outcome agree.

Review from the reader's starting point. Check whether each prerequisite appears before use, an example can be followed in order, and the final result can be recognized. A fresh reader or agent can expose hidden assumptions, but its approval alone does not prove that commands work.

Complete the requested destination and report what changed, why, the checks actually performed and any material limits. Distinguish edited, validated, committed, merged, published and available documentation. Stop optional checking when the remaining material risk is resolved.

Keep canonical facts at their owner. When a change exposes recurring documentation drift, prefer an existing generated section, checked example or focused link check over copying the same policy into more files. Do not build new automation for a one-off wording edit.

## Sources

Read [provenance](references/provenance.md) for primary guidance, selected README references, licenses and rejected prescriptions. Popularity is a discovery signal, not evidence that a skill improves documentation or delivery.
