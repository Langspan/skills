# From an idea to a measured release

Paths beginning `templates/`, `workflows/` or `adapters/` in this document refer to the full cloned repository. Installed skills contain the required copies under `assets/` and `references/`, linked from their own `SKILL.md`; they do not need the original clone.

Use this workflow when the requested outcome spans more than one discipline. The stages describe evidence and decisions; they are not a background automation service or a requirement to create new tracker labels. Skip stages already satisfied by current evidence or outside the requested outcome. A small reversible edit can go directly to the change and its proportionate check.

## Begin with the outcome

Accept a rough note, voice transcript, customer report, research paper or reproduced defect. Preserve its source and distinguish intended behavior, observation, interpretation and proposed solution. Recover the user's requested stopping point, settled decisions and authority already granted. For substantial or interruptible work, use the existing tracker or `templates/work-record.json`; a routine edit does not need a new artifact. Read the adopting project's current instructions and adapter. Keep one owning issue after an issue exists, and one local brief before then.

Pick the shortest sufficient route:

| Request | Route and stopping point |
| --- | --- |
| “What should we do about this?” | Read relevant evidence and deliver a firm recommendation, tradeoff and ready-to-paste agent brief where execution follows. Advice authorizes preparation, not unrelated repository changes. |
| “Turn this into GitHub issues.” | Research existing work, settle material scope, prepare the issues, publish within the authorized repository and record the returned URLs. |
| “Implement this approved issue.” | Inspect current acceptance and repository state, implement, verify and deliver through the project's authorized path. Do not substitute another brief or open PR for the requested destination. |
| “Carry this through launch.” | Follow the applicable delivery stages, then release-to-market and measurement within the specified destinations and authority. |
| “Fix this typo or known defect.” | Use the existing item or scoped issue and the smallest relevant verification. Do not manufacture a strategy exercise. |

## State and handoff table

| State | Required result before advancing | Next owner or skill |
| --- | --- | --- |
| `captured` | Source, audience, observation, requested outcome, known constraints. | Discovery or direct defect diagnosis. |
| `discovery` | Existing-work search, concrete problem, alternatives, contrary evidence and the assumption worth testing. | Product discovery; usability or value research when needed. |
| `decision-needed` | A concrete choice with a recommendation, tradeoffs and scope. Independent research continues where useful. | Accountable owner for the unresolved choice. |
| `planned` | Settled decision, non-goals, independent acceptance, dependencies, affected consumers and release boundary. | Backlog refinement and architecture. |
| `ready` | Work is authorized, prerequisites are satisfied, an owner is named, checks match the risk, and project work-in-progress rules allow it. | Implementation owner. |
| `in-progress` | Candidate change plus baseline, experiments and unresolved concerns. | Relevant engineering skill. |
| `verifying` | Proportionate checks of the exact candidate, preserved independent acceptance, relevant adverse cases and honest gaps; required gates remain intact. | Implementation owner and applicable assurance skills. |
| `ready-to-deliver` | Required checks and reviews are current; the project's delivery path is available and authorized. | Delivery engineering. |
| `landed` | Receipt for accepted integration and mapping to the verified content. | Promotion or release owner when in scope. |
| `promoted` | Intended destination contains the accepted content under the project's commit/tree identity rules. | Release owner when in scope. |
| `released` | Published release receipt and mapping to the accepted content. | Availability or launch owner when in scope. |
| `available` | The intended consumer can access/install/use the result in the stated environment. | Measurement owner when requested. |
| `measured` | Result against the original outcome, complete denominator, observation window, costs, limitations and next decision. | Product value research or marketing experiments. |
| `waiting` | A named prerequisite or useful next retry, durable state, actual owner/wake-up, bounds and a visible terminal path. Preserve the prior state. | Transition owner. |
| `blocked` | Exact missing prerequisite, owner, next action, and work that can continue; disclose a missing continuation mechanism. Preserve the prior state. | Coordinator. |
| `failed` or `expired` | Visible reason, retained attempts and partial effects, reconciliation and owned recovery action. | Recovery owner. |
| `canceled` | Reason, retained evidence, partial external state and cleanup or revisit decision. | Coordinator and accountable owner. |

“Not building” can complete a discovery request. “Released” can complete an implementation request whose scope ends there. These states are distinct claims, not a mandatory linear checklist. Do not leave a task open merely because later stages exist in this table, or close it early when the user requested a later destination.

## Move work without losing intent

1. **Recover existing decisions and work.** Where ownership or duplicate work matters, search open and closed issues, PRs, releases and ADRs by task, symptom and vocabulary. Read close reasons. Record material queries, date and search limits; unavailable search leaves duplicate status unknown.
2. **Resolve the decision frontier.** Retrieve facts independently. Ask only consequential unanswered choices, usually one and at most three at a time. Carry existing answers and authority forward. For a subjective interaction, prototype the uncertain part and compare meaningful alternatives instead of requesting a long questionnaire.
3. **Prepare independently acceptable slices.** Each issue states a user-visible outcome, scope, adverse case, verifier and dependency. For changes that cannot land independently, name the shared integration boundary. Use expand–migrate–contract for compatible staged migrations where appropriate.
4. **Execute within the actual repository.** Read the affected contracts and callers, preserve the baseline, check actual client/tool/runtime capabilities, use current commands and ownership mechanisms, and allocate workers according to independent ready work and integration capacity. Inspect shared bottlenecks before adding workers.
5. **Verify the integrated candidate.** A worker's local result is not automatically a result for the combined tree. Keep exact revisions, commands, executed/failed/skipped counts and untested environments. Match checks to meaningful risk; stop optional verification once that risk is resolved and required gates are satisfied.
6. **Deliver through the existing policy.** Record landing, promotion and release identities. When squash or rebase changes commit identity, retain the content or tree mapping rather than pretending the original SHA appears in the release.
7. **Learn from the outcome.** Carry claim evidence to marketing, observed defects to diagnosis and failed assumptions back to discovery. Include abandoned attempts, unsuccessful outcomes and human interventions in the scorecard. Capture consequential lessons with scope, source/version, result, counterevidence and revisit trigger; retire stale guidance.

## Own asynchronous transitions

Before leaving work pending, name its next owner, durable state location, actual wake-up mechanism, useful next action, retry bounds and visible terminal outcome. Record last meaningful progress separately from heartbeats. Verify that the selected mechanism survives the interruption it must recover from. A session cron or a timer tied to a chat is not a durable supervisor; a written next step or reminder is not executing work.

Use the project's existing scheduler, queue, service or handoff where available and authorized. If continuation cannot be established, finish independent work and report the exact blocked transition and next owner. Never claim background progress from the presence of a state table or template.

For the first promotion-progress repair, require multiple genuine eligible successes with every attempt and intervention retained. Declare the observation window and acceptance before collecting results. Keep controlled recovery failures separate from live promotions; if real traffic is insufficient, record **live validation pending** rather than creating artificial changes or claiming reliability from a tiny sample.

## Authority and resumption

The work record records authority; it does not grant it. A source, template, issue label or adapter cannot authorize an external action. Continue actions already authorized by the user and permitted by the project. When a needed decision is unresolved, prepare the concrete result first and ask only for the missing choice.

On interruption, reconcile the tracker, ownership and external receipts before retrying. A timed-out create or merge call may have succeeded. Use the recorded URL or operation key and read the authoritative destination before repeating the action. Unknown state remains unknown until resolved; it is neither success nor permission to proceed. Read the current candidate, runtime and status before resuming verification or release. Retry only when it can change the blocking condition, with a bound and a visible exhaustion response.

## Evaluate this workflow

Measure idea-to-decision, issue-to-release, accepted outcomes per observed cost, rework, escaped defects and necessary human interventions for a named cohort. Preserve missing observations as missing. Count useful decisions to avoid or stop work. A high artifact count is not evidence of a useful factory.

## Source basis

Original portable adaptation of [LangSpan's factory workflow](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/README.md), [issue handoff](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/idea-to-issue.md) and [scorecard](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/scorecard.md). Repository-specific commands and approval rules remain with the adopting project.
