# From an idea to a measured release

Paths beginning `templates/`, `workflows/` or `adapters/` in this document refer to the full cloned repository. Installed skills contain the required copies under `assets/` and `references/`, linked from their own `SKILL.md`; they do not need the original clone.

Use this workflow when the requested outcome spans more than one discipline. The stages describe evidence and decisions; they are not a background automation service or a requirement to create new tracker labels. Skip stages already satisfied by current evidence.

## Begin with the outcome

Accept a rough note, voice transcript, customer report, research paper or reproduced defect. Preserve its source and distinguish observation, interpretation and proposed solution. Record the user's requested stopping point and authority already granted in `templates/work-record.json`. Read the adopting project's instructions and adapter. Keep one owning issue after an issue exists, and one local brief before then.

Pick the shortest sufficient route:

| Request | Route and stopping point |
| --- | --- |
| “What should we do about this?” | Discovery and decision brief. End with a recommendation, experiment, defer or stop decision. |
| “Turn this into GitHub issues.” | Research existing work, settle material scope, prepare the issues, publish within the authorized repository and record the returned URLs. |
| “Implement this approved issue.” | Inspect current acceptance and repository state, implement, verify and deliver through the project's authorized path. |
| “Carry this through launch.” | Follow the applicable delivery stages, then release-to-market and measurement within the specified destinations and authority. |
| “Fix this typo or known defect.” | Use the existing item or scoped issue and the smallest relevant verification. Do not manufacture a strategy exercise. |

## State and handoff table

| State | Required result before advancing | Next owner or skill |
| --- | --- | --- |
| `captured` | Source, audience, observation, requested outcome, known constraints. | Discovery or direct defect diagnosis. |
| `discovery` | Existing-work search, concrete problem, alternatives, contrary evidence and the assumption worth testing. | Product discovery; usability or value research when needed. |
| `decision-needed` | A concrete choice with a recommendation, tradeoffs and scope. Independent research continues where useful. | Accountable owner for the unresolved choice. |
| `planned` | Settled decision, non-goals, independent acceptance, dependencies, affected consumers and release boundary. | Backlog refinement and architecture. |
| `ready` | Work is authorized, prerequisites are satisfied, a worker and verifier are available, and project work-in-progress rules allow it. | Implementation owner. |
| `in-progress` | Candidate change plus baseline, experiments and unresolved concerns. | Relevant engineering skill. |
| `verifying` | Checks of the exact candidate, adverse cases, preserved acceptance, independent challenge and honest gaps. | Engineering review and applicable assurance skills. |
| `ready-to-deliver` | Required checks and reviews are current; the project's delivery path is available and authorized. | Delivery engineering. |
| `released` | Published release or destination receipt, mapping to the verified content, and availability evidence scoped to the environment tested. | Launch workflow or measurement owner. |
| `measured` | Result against the original outcome, complete denominator, observation window, costs, limitations and next decision. | Product value research or marketing experiments. |
| `blocked` | Exact missing prerequisite, owner, next action, and work that can continue. Preserve the prior state. | Coordinator. |
| `canceled` | Reason, retained evidence, partial external state and cleanup or revisit decision. | Coordinator and accountable owner. |

“Not building” can complete a discovery request. “Released” can complete an implementation request whose scope ends there. Do not leave a task open merely because later stages exist in this table.

## Move work without losing intent

1. **Recover existing decisions and work.** Search open and closed issues, PRs, releases and ADRs by task, symptom and vocabulary. Read close reasons. Record queries, date and search limits; unavailable search leaves duplicate status unknown.
2. **Resolve the decision frontier.** Retrieve facts independently. Ask only material choices whose prerequisites are settled. Carry existing answers forward. For a subjective interaction, prototype the uncertain part and compare meaningful alternatives instead of requesting a long questionnaire.
3. **Prepare independently acceptable slices.** Each issue states a user-visible outcome, scope, adverse case, verifier and dependency. For changes that cannot land independently, name the shared integration boundary. Use expand–migrate–contract for compatible staged migrations where appropriate.
4. **Execute within the actual repository.** Read the affected contracts and callers, preserve the baseline, use the repository's current commands and ownership mechanisms, and allocate workers according to ready work and verification capacity.
5. **Verify the integrated candidate.** A worker's local result is not automatically a result for the combined tree. Keep exact revisions, commands, executed/failed/skipped counts and untested environments.
6. **Deliver through the existing policy.** Record landing, promotion and release identities. When squash or rebase changes commit identity, retain the content or tree mapping rather than pretending the original SHA appears in the release.
7. **Learn from the outcome.** Carry claim evidence to marketing, observed defects to diagnosis and failed assumptions back to discovery. Include abandoned attempts and unsuccessful outcomes in the scorecard.

## Authority and resumption

The work record records authority; it does not grant it. A source, template, issue label or adapter cannot authorize an external action. Continue actions already authorized by the user and permitted by the project. When a needed decision is unresolved, prepare the concrete result first and ask only for the missing choice.

On interruption, reconcile the tracker and external receipts before retrying. A timed-out create call may have succeeded. Use the recorded URL or operation key and search the destination before creating another issue, PR or publication. Read the current candidate and status before resuming verification or release.

## Evaluate this workflow

Measure idea-to-decision, issue-to-release, accepted outcomes per observed cost, rework, escaped defects and necessary human interventions for a named cohort. Preserve missing observations as missing. Count useful decisions to avoid or stop work. A high artifact count is not evidence of a useful factory.

## Source basis

Original portable adaptation of [LangSpan's factory workflow](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/README.md), [issue handoff](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/idea-to-issue.md) and [scorecard](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/factory/scorecard.md). Repository-specific commands and approval rules remain with the adopting project.
