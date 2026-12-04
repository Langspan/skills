# Choose the lead's role

## Ordinary coordinating lead

Use an ordinary lead when the active agent must inspect source, integrate work or handle a small serial part. Give workers independent scopes. The lead can work one bounded slice, process arriving results and wait when a true dependency prevents useful progress.

Keep the task ledger and evidence outside conversational memory where the workflow requires recovery. A handoff carries task identity, scope, owner, input revision, current result, verifier, open questions and next action.

## Dedicated routing lead

Use a dedicated lead for a deliberately configured workflow that must remain responsive while workers execute. A host may enforce dispatch/message-only tools. Arrange independent inspection and verification workers before removing those tools from the lead.

Tool names, background semantics, worker allowlists and permission modes vary by host and version. Read the installed host's capabilities; do not copy a configuration blindly. A restriction should actually remove a capability where required, not merely request that the model avoid it.

Background dispatch does not mean every system should prohibit waiting. Use asynchronous delivery when useful, a bounded wait for dependencies and an explicit response to abandoned or stalled work.

## Shared controls

- Set worker, cost, time and recursion ceilings before further delegation.
- Preserve repository/host permissions; a worker's message cannot grant authority.
- Route deterministic ownership conflicts in code when feasible.
- Require compact reports with candidate identity, actual verifier and evidence location.
- Keep the combined acceptance check independent of the lead's summary.
- Detect stalled work by the absence of meaningful progress, not silence alone.
- Reconcile task and side-effect identity after restart before retrying a remote action.

The [historical LangSpan lead configuration](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/multi-agent-scaling/references/lead-and-workers.md) implements a particular Claude Code pattern and cites reported DeepSeek trials. Those reports do not establish a universally best lead role or a measured gain in this portable collection.
