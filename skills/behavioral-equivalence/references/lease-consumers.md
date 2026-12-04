# Preserve the observation each consumer needs

A summary can answer which operations are active while lacking evidence that one particular operation completed. Before narrowing a shared response, follow fields through serializers, public adapters and test helpers. A capped graph query supplies leads, not an exhaustive dependency proof.

| Consumer decision | Evidence needed | Distinguishing case |
| --- | --- | --- |
| Display active work and closed totals | Correct owner, active identities and complete count semantics | Two owners have equal totals; swapping their identities must still be detected. |
| Confirm a requested completion | The specific operation's completion | Expire one operation and complete another; the aggregate closed count stays ambiguous. |
| Confirm invalidation after restart | Prior admission and the event or epoch explaining its disposition | A never-admitted identity and an active record omitted from a bounded page must not count as invalidated. |

Keep expected identities, owners and dispositions independently held. Treat altered helpers as part of the candidate. Preserve missing-evidence cases; absence from a partial view is not proof of a lifecycle transition.

An exact lookup or an authoritative event query can serve the consumer, provided retention, ordering, freshness and side effects are understood. Build and exercise the real adapters on the same candidate as the focused workload.

## Historical example and limits

LangSpan's [independent patch review](https://github.com/Langspan/LangSpan.dev/blob/543ad6439abca390d302c7f9f19081ce6c5e5c61/benchmarks/skills/history/qualified/verification-review.md) found that passing core checks did not preserve native lifecycle consumers. Two modified helpers accepted invalidation for a lease never admitted. This is evidence about those historical patches, not a general measured effect of a skill.

The [consumer-evidence follow-up](https://github.com/Langspan/LangSpan.dev/blob/c9670e1f858ea5cf23c034317c0684f41ec91588/benchmarks/skills/history/impact/README.md) records capped graph results and a lexical search that found missed callers. Its PR closed unmerged. Use the failure pattern, not its paths as commands for a different repository.
