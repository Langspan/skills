---
name: backlog-refinement
description: "Translate a product decision into deduplicated, independently acceptable work and GitHub issue drafts. Use when decomposing approved scope, defining acceptance and dependencies, sequencing migrations, or preparing authorized issue creation."
---

# Backlog refinement

Give each work item an outcome, a boundary and a check another worker can use.

## Establish the scope

Read the source decision, approved behavior, non-goals, affected consumers and target repository's issue process. Resolve templates, labels, prioritization and work limits from current instructions or its adapter. Preserve the check that rejects a superficially plausible implementation.

Use session authorization as given. Preparing a draft and publishing an issue are different operations; do not ask again when publication is already explicitly authorized.

## Method

1. Search open and closed issues, PRs and releases by symptom, job and operation. Inspect close reasons and released behavior. Record queries, date, important matches and limits.
2. Recommend updating existing work, reopening, splitting or creating an item. If access is unavailable, mark duplicate status unknown and recheck before a remote write.
3. Keep one issue when one outcome can be released and verified independently. Add children for distinct outcomes, not merely distinct files or roles.
4. For each item specify the user-visible outcome, starting artifacts, source decision, scope/non-goals and observable acceptance. Derive expectations from the approved behavior, independent examples or an invariant; neither current code nor the eventual implementer's output defines success. Include adverse cases proportionate to the risk, the verification method, delivery boundary, owner and proposed metadata.
5. Give each dependency a reason: what evidence, interface or deliverable it supplies, and which acceptance it unblocks. Distinguish blocked work from siblings ready in parallel.
6. Sequence broad migrations with expand–contract: introduce compatible new behavior, migrate batches whose old path still works, then remove the old form after all required consumers move. If slices cannot be green separately, declare a shared integration branch and a final integration check instead of calling each independently releasable.
7. Use the repository's real ranking scheme. Keep value, urgency, effort and risk inputs unknown until supported; explain uncertainty rather than manufacturing a precise score.
8. Prepare the complete issue body and planned mutations. For authorized publication, create or update through the available tracker, record returned identities and reconcile partial success before retrying. Search again when a retry might duplicate work.
9. Hand the accepted issue identity, scope, dependencies, acceptance and next action to delivery. Name whether completion means a draft, implemented change, landed candidate, release or verified availability. For asynchronous work identify the next owner, wake-up mechanism, durable record, bounded retry and visible terminal result. Keep changing evidence on the owning record.

## Evidence

Provide duplicate-search results, proposed or returned issue identities, source decision, outcomes/checks, dependency reasons and unresolved choices. A written draft has not changed GitHub. A created issue has not implemented or released its scope.

Return unresolved product behavior to its owner while continuing independent approved slices.

Keep routine work brief. A static copy edit may need only its intended meaning, exact surface and a rendered check under existing gates; do not turn each template field into a planning phase, test or reviewer requirement.

## References

- [Provenance](references/provenance.md) includes the original source and relevant MIT attribution for adapted decomposition methods.
