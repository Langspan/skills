# Correction ladder

| Observed failure | Candidate intervention | Discriminating check |
| --- | --- | --- |
| UI imports storage internals | Application interface plus dependency boundary | Invalid import fails; allowed interface compiles |
| Aggregate response loses a caller's record identity | Typed per-record contract with explicit unknown | Active, completed, expired and never-issued IDs remain distinguishable |
| Expected output changes to match a regression | Protected oracle and explicit contract-change review | Defective implementation fails the original check |
| Every agent rebuilds a fragile command sequence | Small CLI with explicit inputs and receipts | Failures propagate; retries are safe where promised |
| Verified work stops until a person says continue | Single transition owner, durable pending state and an actual wake-up | Eligible work resumes after interruption; refusal/exhaustion exposes reason and recovery owner |
| A timed-out mutation is repeated | Stable operation identity and authoritative reconciliation | Lost acknowledgement does not duplicate the effect; unknown remains distinguishable from absent |
| Agent misses the other repo | Repository map and explicit instruction loading | Cross-repo task identifies both consumers before editing |
| Hundreds of legacy lint violations | Exact legacy baseline, strict new-code boundary | Updating a count cannot expand the exception |
| Repeated subjective design correction | Named principle, examples and observed usability task | A fresh user completes the task; preference remains distinguishable from policy |

Which bad state is representable? Where is its authority? Can an invalid caller bypass the intended entry point? Which transition has no owner or executable next action? Which assumption would make the fix wrong?

Choose one intervention that addresses the demonstrated mechanism. Use actionable diagnostics that name the violated contract and supported alternative. A linter cannot decide which product to build. Preserve comments that explain non-obvious invariants and retire obsolete workarounds when the replacement is proven. Do not add every row as a universal gate.

Record the lesson's scope, source/version, result, counterevidence, owner and revisit trigger. Distinguish a drafted recommendation, an installed mechanism and prevention observed in later work. For promotion-progress repairs, controlled recovery checks do not replace multiple genuine successful promotions with all attempts and interventions retained.

## Provenance and limits

Original synthesis of the user-supplied [Lauren Tan talk](https://www.youtube.com/watch?v=O_zcc6Xl12g), especially 02:03–03:25, 04:59–09:38 and 15:11–16:03, and @thehypekevin's October 4, 5, 9, 14 and November 18, 2026 transcripts. Reported PR volume, comment bans and automation rates are anecdotes, not acceptance thresholds or independently established effects. The repository source catalog records individual videos and overlap.

The 5 December 2026 revision incorporates the user-supplied Engineering Brain methods §§2–4 and 10 and its dated 4 December promotion case. This is procedural guidance; it does not claim a repaired runtime or measured reduction in interventions.
