# Design principles

## Engineering judgment at the entry point

Engineering Brain supplies a compact decision policy: recover the intended outcome, inspect raw evidence, choose the method that resolves the uncertainty, and carry authorized work to its actual destination. It does not replace the specialists or become a mandatory process for every edit.

Separate advice, status and execution. A CTO update needs consequences and the remaining decision. A handoff needs an independently acceptable outcome and a next owner. An execution request needs work performed, not another prompt. Preserve current authorization and retrieve available facts before asking questions.

Keep literal ambitious targets. A failed experiment is a reason to revise the hypothesis or architecture, not quietly lower the goal. Bound individual experiments and retries using actual constraints; report the best validated result and gap when the target remains unmet.

## Build trust in the environment

The order drawn from Lauren Tan's supplied talk is code and API design, mechanical constraints, verification, then prose for judgment. Use these as investment priorities, not a rule that all tasks must traverse every layer.

| Layer | What belongs here | What demonstrates it |
| --- | --- | --- |
| Code and API | Cohesive owners, explicit types, supported entry points, clear dependency direction | Real callers retain meaningful distinctions and invalid states are constrained |
| Mechanical constraints | Compiler checks, import boundaries, lint, protected contracts and narrowly scoped ratchets | A known bad case fails and a valid case still succeeds |
| Verification | Native consumer checks, runtime evidence, state exploration, appropriate proofs and property tests | Candidate-bound receipts, independent expected behavior and explicit scope limits |
| Judgment | Discovery, tradeoffs, review depth, experiment design and interpretation | A decision tied to evidence, alternatives and uncertainty |

A new skill is justified by a recurring decision that needs transferable judgment. An exact command usually belongs in a tool or project adapter. A deterministic prohibition usually belongs in an enforceable rule. Product policy belongs with the product owner.

## Keep three kinds of ownership clear

This repository owns reusable procedures, packaging and source provenance. The consuming repository owns its domain, architectural contracts, tests, commands and enforced delivery policy. The active user request and tool permissions determine what the agent may do now.

Skills are self-contained for copying. Root workflows and templates make the collection usable by people; selected skill folders contain checked copies of the resources they need. `resources-sync.json` declares those copies and validation catches drift.

Preserve the existing consumer's behavior rather than copying implementation shapes. Rust ownership guidance, for example, must explain who owns cleanup after cancellation and what an external caller can still observe. Separation of concerns means one accountable owner per rule and clear interfaces; it does not mean splitting every file into smaller files.

## Keep the factory bounded and useful

Use the shortest route that can resolve the task. A typo needs a focused edit and check. A strategic product change needs a decision before dependent implementation. Size a worker team by ready independent work and verification capacity. Keep task ownership, file ownership and integration authority separate.

Record the progression from source idea to decision, issue, candidate, verified integration, release, availability and measured outcome. Recover ambiguous external writes before retrying. Preserve failed attempts and rejected approaches. End with the result and the remaining decision.

## Preserve learning without accumulating rules

For each new source: read the source, identify the reusable decision, compare existing coverage, classify claims, choose an enforcement mechanism, add a realistic evaluation and update the source mapping. Combine repeated clips into one evidence family. Keep raw private inputs in their authorized location.

Never silently promote anecdotes into universal defaults. The transcript's comment bans, PR counts, crew sizes, model rankings and token ratios do not become mandatory settings. A test suite that cannot discriminate a bad implementation cannot establish the success of a factory.
