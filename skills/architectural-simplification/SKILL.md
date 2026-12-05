---
name: architectural-simplification
description: "Remove unnecessary code, state, dependencies or coupling while preserving supported behavior. Use when simplifying a module, removing duplicate rules, reducing architectural debt, or executing a literal target such as deleting half the codebase."
---

# Architectural simplification

Measure the same footprint before and after. Verify supported behavior on the final candidate.

## Protect the boundary

Read current project instructions, governing decisions and the target repository's architecture adapter if present. Inventory supported interfaces, persisted formats, authority rules and refusal behavior. Preserve independently owned contract fixtures and the reference revision.

Identify coherent structures that must remain together. A shorter file or more modules is not necessarily a simpler system.

## Method

1. Define the footprint and counting command: production code, dependency surface, state, coupling or end-to-end work. Freeze inclusions and exclusions before measuring both revisions.
2. Inventory call paths, rule owners, duplicate implementations, unused options, compatibility obligations and dependencies. A tool's unused-dependency suggestion needs inspection.
3. Find removable categories: a repeated rule, redundant state, repeated round trip, unnecessary adapter or obsolete path with evidence that support ended.
4. Compare plausible designs by caller obligations and consequences of a future change. Prefer an existing owner over a new abstraction that saves little.
5. Remove in reviewable steps that preserve an independently green integration path. For cross-cutting migration, use expand–contract or an explicitly shared integration branch. Migrate the actual callers and retire the old implementation within the authorized scope; a second path alone has not removed complexity.
6. Compare behavior to the pinned reference on relevant inputs after meaningful steps. Keep deliberate behavior changes distinct and explicitly authorized.
7. Run the repository's actual build, contract and architecture checks on the final source. Re-evaluate results invalidated by intervening edits.
8. Measure the original scope again and record rejected options as well as retained changes.

## Evidence

Report baseline/candidate identities, matched footprint, supported contracts, verification results, remaining coupling and intentional changes. Explain the removed category and what a caller no longer needs to know.

Continue while a removable category meets the same acceptance boundary and budget. Stop the affected removal at a contract you cannot preserve; continue independent improvements. Do not meet a size target by deleting required behavior, tests or inconvenient data.

## References

- [Provenance](references/provenance.md) for original principles and source.
- [Delete-half campaign](references/delete-half-campaign.md) for a literal 50% target, fixed accounting and contract-preserving removal.

Use behavioral-equivalence for the comparison, software-architecture for the new ownership boundary, and test-integrity for changed verification.
