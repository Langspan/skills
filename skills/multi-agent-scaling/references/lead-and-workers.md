# Choose the lead's role

## Ordinary coordinating lead

Use an ordinary lead when the active agent must inspect source, integrate work or handle a small serial part. Give workers independent scopes. The lead can work one bounded slice, process arriving results and wait when a true dependency prevents useful progress.

Keep the task ledger and evidence outside conversational memory where the workflow requires recovery. Own integration and the authorized destination after workers finish. The lead may wait on a true dependency while handling messages or independent work; needless polling is not progress.

## Worker brief and result contract

Give each worker only the context its next decisions need. Use a short brief with the following fields where relevant:

```text
Outcome and authorized stopping point:
Starting evidence, exact input revision and environment:
Preserved behavior and shared interface assumptions:
Owned edit surfaces and excluded surfaces:
Scoped work and useful method:
Independent acceptance and required gates:
Budget, delivery owner and concrete blockers:
Return candidate identity, changed artifacts, actual checks and evidence paths,
failed attempts, uncertainty and next action. Do the authorized work.
```

Keep acceptance independent of the implementation. Use isolated workspaces or disjoint write ownership, and reconcile overlapping work before integrating. Check the combined candidate that will ship; passing worker branches on different bases do not establish that result. Use independent reviewers only when they address a real risk or satisfy the project's gates.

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

Before leaving a task asynchronous, record the actual next owner, durable state, wake-up mechanism, retry/lease bounds and visible terminal outcome. Verify that the host's event, service or queue will resume work after the expected interruption. A session cron or chat promise is not durable execution. If no mechanism is available, report the specific pending step and owner; do not claim that it remains actively handled.

When a worker stalls, distinguish absence of useful progress from quiet execution, a legitimate wait and a lost owner. Reconcile partial effects before retry or reassignment. Retry only when a changed condition can help, preserve attempts, and make exhaustion or cancellation visible. Additional workers cannot repair a missing owner, shared build lock or unreliable continuation mechanism by themselves.

The [historical LangSpan lead configuration](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/multi-agent-scaling/references/lead-and-workers.md) implements a particular Claude Code pattern and cites reported DeepSeek trials. Those reports do not establish a universally best lead role or a measured gain in this portable collection.

The 5 December 2026 revision incorporates the user-supplied Engineering Brain methods §§4 and 7 and its dated promotion case. Runtime capability and current repository policy still require inspection.
