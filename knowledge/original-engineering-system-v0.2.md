**Living working draft · v0.2 · 3 December 2026**

This is the canonical working collection for the LangSpan Engineering Knowledge System. It is intended for an eventual repository handoff, not a finished policy or a claim that the proposed rules are enforced. The goal is to let a human give an agent an ambitious outcome in a few words and have the agent select the appropriate engineering methodology, pursue it independently, and demonstrate the result.

Read the constitution and routing index first. Load only the playbooks and principles relevant to the task. Preserve the full catalog, examples, numerical guidance, exceptions, source links and coverage records. Do not silently remove material during consolidation.

**Scope:** LangSpan's Rust CLI, MCP, hooks, coordinator, SQLite storage, Git landing and verification workflows, terminal-native Live experience, and separate marketing website. The TUI is the primary product UI. Existing repository policy, approved ADRs, human authorization and security controls remain authoritative. This draft does not authorize changes to them.

**Status:** collected and organized in this Page; repo implementation and enforcement pending except where an earlier inspected PR is explicitly identified. Source summaries are paraphrased from the supplied materials; the original transcripts remain in the conversation or attachment. Reported external results are not independently validated here.

## 1. Constitution: rules that always apply

| Priority | Type | Rule |
| --- | --- | --- |
| P0 | Inviolable constraints | Preserve correctness, security, data integrity, authorization, privacy and supported behavioral contracts. Do not bypass protected Git, CI or admission controls. |
| P1 | Mandatory assurance | Establish independent success criteria before material changes. Preserve test integrity. Record actual evidence, including failures, skipped work, missing observations and limitations. |
| P1 | Accountability | Respect human-owned decisions and required approvals. Agent agreement is not proof or human authorization. |
| P1 | Scope | Work on the authorized objective. Challenge the approach where useful, but do not expand functionality, spend or access without authorization. |
| P2 | Engineering defaults | Prefer the simplest correct implementation, single sources of truth, bounded resource use, context-sensitive review and selective disclosure. |
| P2 | Product defaults | TUI-first, keyboard-first, attention-first, truthful progress, accessibility and purposeful feedback. |
| P3 | Stretch objectives | Pursue ambitious measurable outcomes (100× faster, substantial simplification, elimination of regression classes). Targets never override P0–P1. |
| P4 | Preferences | Design and implementation defaults are reasoned, context-dependent choices. Document justified exceptions. |

**Operating loop:** clarify the outcome and constraints using available evidence; identify the discipline and relevant playbooks; establish a baseline and protected acceptance criteria; investigate; test competing hypotheses; retain verified improvements and rejected experiments; challenge the result independently; report the measured outcome and remaining limits.

Do not optimize a proxy at the expense of the goal. Do not change the test, workload, denominator or benchmark to make the result look better. Do not claim an operation was completed or a proof established without adequate evidence. Safety and progress are separate requirements.

**Persistence:** pursue the objective beyond the first failed approach within the authorized time, compute and cost budget. An aspirational goal is not permission to run indefinitely, sacrifice reliability or invent success. Escalate material decisions that exceed scope or require human authorization.

## 2. Agent entry point and context routing

When an objective arrives, infer the applicable engineering disciplines from its meaning, not only literal keywords. Select multiple playbooks when the task crosses concerns. Load the shared constitution, applicable repository instructions, relevant playbooks and their linked principles. Do not make the agent reread the entire catalog for routine work.

| User objective | Primary playbook | Also load |
| --- | --- | --- |
| Make this 100× faster | PB-PERF | PB-EQUIV, PB-ASSURE; PB-CONCUR or PB-TUI when applicable |
| Delete half the codebase | PB-SIMPLIFY | PB-EQUIV, PB-ASSURE |
| Turn every bug into a property test | PB-REGRESS | PB-ASSURE, PB-CONCUR |
| Find all implicit invariants | PB-CONCUR | PB-REGRESS, PB-ASSURE |
| Make this safe to rewrite | PB-EQUIV | PB-SIMPLIFY, PB-REGRESS |
| Make CI/CD take under a minute | PB-DELIVERY | PB-PERF, PB-ASSURE, PB-CONCUR |
| Make the TUI feel premium | PB-TUI | PB-PERF, PB-ASSURE |
| Make onboarding effortless | PB-TUI | PB-UX, PB-ASSURE |
| Improve the website or demo | PB-WEB | PB-UX, PB-STORY |
| Review changes / all tests passed, ship it | PB-ASSURE | PB-EQUIV, PB-DELIVERY |
| Prove LangSpan delivers value | PB-VALUE | PB-ASSURE, PB-STORY |
| Agents are stuck waiting | PB-CONCUR | PB-DELIVERY, PB-PERF |
| How many agents / parallelize this work | PB-SCALE | PB-CONCUR, PB-ASSURE, PB-VALUE |

**Default output contract for substantial work:** objective; baseline; constraints; hypotheses and methods; exact candidate/revision; experiment results including rejected approaches; verification commands and observed counts; independent challenges and responses; accepted improvement; unresolved risks; next decision. Scale the reporting burden to risk and complexity. Routine tasks still need an appropriate check, not a research program.

## 3. Source registry and provenance

| ID | Source | Date | Intake status |
| --- | --- | --- | --- |
| SRC-001 | [The Hype Kevin: Your agent built the menu. It works, and it still feels cheap.](https://www.tiktok.com/@thehypekevin/video/7697499063817604373); [Emil Kowalski skills](https://github.com/emilkowalski/skills) | Oct 17, 2026 | Supplied transcript, duplicated in intake; one source record. DES-001–020 plus motion guidance and examples. |
| SRC-002 | [The Hype Kevin: Your coding agent can take on bigger goals than the ones you give it](https://www.tiktok.com/@thehypekevin/video/7713729989119675655); Lauren Tan (@poteto) examples and reported OpenAI math prompt | Nov 29, 2026 | Supplied transcript; EXE-001–010, four canonical objectives. |
| SRC-003 | [Vineer: 12 words that change how you build software](https://x.com/vineerpasam/status/2128435023389081741); [Lauren's original list](https://x.com/poteto/status/2128224903812006072) | Dec 2–3, 2026 | Supplied card descriptions; repeated submission deduplicated. UX-001–008, SYS-001–003, VER-001. |
| SRC-004 | [The Hype Kevin: Your agent's tests go green, but it can change a test until it passes](https://www.tiktok.com/@thehypekevin/video/7713281586984209672); uploaded tiktok_thehypekevin_7713281586984209672.md | Nov 28, 2026 | Supplied transcript; VER-002–011. External Bun and Anthropic claims retained as reported, not independently verified. |
| SRC-005 | [Anthropic: Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic) | Earlier discussion | Review practices from earlier discussion and inspected PR #1099. Reopen original source before attributing exact statistics; raw transcript not reproduced in this draft. |
| SRC-006 | [Tuan Le storytelling post](https://x.com/tuanle/status/2127094045239566601) | Earlier discussion | Stop → Stay → Feel → Finish → Send, carried from earlier discussion. Original post should be rechecked before formal attribution. |
| SRC-007 | [Additional Vineer post](https://x.com/vineerpasam/status/2128536866387636702) | Earlier discussion | Content not retrieved. No principles invented. Reopen if supplied again. |
| REPO-001 | [LangSpan PR #1099](https://github.com/Langspan/LangSpan.dev/pull/1099), [engineering practice](https://github.com/Langspan/LangSpan.dev/blob/main/docs/engineering.md), [engineering standard](https://github.com/Langspan/LangSpan.dev/blob/main/docs/engineering-standard.md) | Dec 3, 2026 | Earlier inspected merged PR. 12 named principles, nine review practices, six terminal standards, documentation presence tests. Recheck current branch at handoff. |
| REPO-002 | [Live redesign #1077](https://github.com/Langspan/LangSpan.dev/pull/1077), [setup #1081](https://github.com/Langspan/LangSpan.dev/pull/1081), [review #1090](https://github.com/Langspan/LangSpan.dev/pull/1090) | Dec 3, 2026 | Earlier inspected implementation and docs; TUI and review integration context. |
| REPO-003 | [Marketing terminal recording PR #63](https://github.com/Langspan/langspan.github.io/pull/63) | Dec 3, 2026 | Earlier inspected screenshots and PR evidence. Was open at review; current status not checked. |
| SRC-008 | [The Hype Kevin: How many AI agents are too many?](https://www.tiktok.com/@thehypekevin/video/7714734133590641927) | Dec 2, 2026 | Supplied transcript; multi-agent scaling, decomposition, coordination and economics. External figures unverified. |

**Supporting resource:** [Cursor pstack /reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md). The supplied SRC-003 describes this as a way to learn expert terms, not the source of the twelve definitions.

All source figures and examples below remain tagged with their origin. Repository-specific rules, suggested tools, targets and adaptations are proposals unless a repository record establishes otherwise.

## 4. Principle catalog: schema

Each catalog entry has a stable ID, recognizable name, definition/rationale, trigger, rule or default, good example, bad example, verification method, applicability, dependencies and source. The compact tables below contain the essential semantic fields. The playbooks supply triggers, workflows and related principles; source-specific details follow the tables. At repository handoff, materialize the full schema in a canonical Markdown catalog and a small machine-readable index. Do not create duplicate authoritative definitions in skills.

Classify each entry as invariant, mandatory practice, default, technique, target or teaching example. Preserve the distinction between source wording and LangSpan adaptations. Do not silently rename or delete an ID; use aliases and record supersession.

### 4.1 Product experience and systems vocabulary (SRC-003)

These twelve names are preserved as the foundational vocabulary. The LangSpan applications and checks are adaptations, consistent with REPO-001.

| ID / principle | Definition and reason | Good application | Anti-pattern | Verification |
| --- | --- | --- | --- | --- |
| UX-001 Coyote time | Accommodate ordinary timing mistakes and interrupted interaction with bounded grace. | Retry a timed-out request using original identity; offer undo for a reversible action. | Extend expired leases, revive revoked authority or permit conflicting edits. | Boundary timing, lost-ack retry, expired-authority tests. |
| UX-002 Hitstop | Briefly mark the impact of a meaningful action. | Distinct nonblocking feedback after a confirmed landing or recovery. | Freeze input, delay execution or celebrate every event. | Trigger next action during feedback; test motion off. |
| UX-003 Impact frame | Briefly break the visual pattern so a consequential change stands out. | Make a genuinely blocked operation unmistakable. | Flash all routine activity; depend only on color. | Compare routine refresh and refusal; monochrome and accessibility checks. |
| UX-004 Perceived latency | Improve experience of unavoidable waiting through truthful progress. | Show actual holder, queue stage, elapsed time and running check. | Fake progress or faster spinner presented as faster execution. | Measure actual elapsed time and observed stage transitions. |
| UX-005 Optimistic UI | Acknowledge safely reversible actions immediately and reconcile with authoritative result. | Show requested/pending selection, correct it on failure. | Announce an unconfirmed write, push or release as complete. | Delay, deny and lose replies; verify reconciliation and no false success. |
| UX-006 Graceful degradation | Isolate failures and preserve unaffected capabilities. | Mark coordinator snapshot stale; continue safe reads; show GitHub data unavailable separately. | Disable admission safety or fabricate missing metrics. | Stop dependencies; verify degraded mode, policy and recovery. |
| UX-007 Progressive disclosure | Reveal complexity when it is relevant to the user's current decision. | Show setup plan first, full config on demand; inspect evidence from a landing. | Dump every option or hide risk until too late. | Uncoached completion, details access and cancellation. |
| UX-008 Information scent | Use labels and descriptions that clearly lead toward the user's goal. | Name a view Refusals and identify why an edit was held. | Vague navigation such as Solutions or opaque IDs as the only label. | Observe first choices in a task without hints. |
| SYS-001 Liveness | Useful work eventually progresses under stated assumptions. | Eligible queued landing obtains a turn after prior holder releases. | Block all work to ensure no conflicts. | Adversarial schedule, termination/recovery assumptions, progress checks. |
| SYS-002 Deadlock freedom | Prevent circular dependencies or establish recovery rules that break cycles. | Explicit resource acquisition order and bounded waits, with recovery. | Agents each hold a resource the other needs while waiting indefinitely. | Opposing acquisitions, interruption, wait-for analysis/model checking. |
| SYS-003 Linearizability | Each operation behaves as if it takes effect at one point between invocation and response, respecting real-time order for completed operations. | Acknowledge durable state change at its authoritative boundary; test readers and retries. | Confirm authoritative success while a subsequent authoritative read can return old state. | Check concurrent histories against a sequential specification. State which operations offer this contract. |
| VER-001 Vacuous truth (source: vacuously true) | A universal claim over an empty set may be logically true yet provide no evidence. | Verify expected and executed cases, meaningful assertions, missing observations and shard coverage. | All tests passed with zero tests; no errors with logs off. | Zero selection, missing shard, disabled logging, known injected failure. |

**Retained teaching examples from SRC-003:** late jump grace in platform games; Gmail Undo Send; oversized tap targets; typo-tolerant search. Hitstop around 0.1 seconds in the game example, payment buzz and list bounce; impact frame uses one or two distinct frames, screenshot flash and genuine emergency banner. Perceived latency compares identical two-second waits (blank vs visible progress), placeholders and elevator mirrors. Optimistic likes, immediately displayed outgoing messages and card moves; undo and explain failures. Graceful degradation: offline maps without traffic, escalator becoming stairs, recommendations unavailable while playback continues. Progressive disclosure: one camera button, advanced settings/Show more. Information scent: Returns & refunds rather than Solutions; Pricing rather than Plans; helpful search snippets. Liveness: a lift that never moves is safe but useless. Deadlock: four cars each waiting for the one to its right; two people saying after you. Linearizability: last seat and confirmed balance vs lagging like counts. Vacuity: no unicorns, all five vs zero tests, logging disabled.

**Important engineering distinctions (LangSpan additions):** safety is not liveness; deadlock freedom is not starvation freedom (a system can progress while one participant waits indefinitely); eventual consistency is acceptable only where the contract allows it; a stale snapshot is not an authoritative read; retry grace is not lease extension; graceful degradation is not failing open; optimistic presentation is not confirmation; perceived latency is not measured latency; progressive disclosure must not conceal consequential risk; test execution is not test effectiveness.

Expert vocabulary expands capability. Recognize the established concept behind a vague symptom and use its methods. For example, agents waiting indefinitely suggests deadlock, starvation, liveness, resource ordering and bounded waits—not simply adding retries.

### 4.2 Ambitious execution and empirical improvement (SRC-002)

| ID / principle | Rule and rationale | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| EXE-001 Ambitious objectives | Seek step changes when the user sets a stretch objective. | Investigate removing categories of work to reach 100×. | Stop after a convenient 10% and call the stretch achieved. | Baseline, target, achieved change and evidence of remaining limits. |
| EXE-002 Hill climbing | Hypothesize, experiment, measure, keep or reject, repeat. Use occasional larger design changes to escape local maxima. | Profile, batch transactions, remeasure behavior and latency, retain only improvement. | Tweak random functions and keep every change. | Comparable experiment ledger, rejected trials, final retest. |
| EXE-003 Executable success criteria | Define an independent check before implementation. | Measure identical workloads and known behaviors. | Write criteria after seeing the candidate output. | Frozen baseline and command with observed results. |
| EXE-004 Research persistence | Explore genuinely different approaches after failures within authorized budget. | Investigate I/O, scheduling and architecture after failed micro-optimization. | Repeat one failed strategy or claim success from effort. | Record approaches, falsifying results and budget or technical limit. |
| EXE-005 Adversarial collaboration | Ask fresh reviewers or tools to find counterexamples. | Reviewer tests stale read and lost acknowledgment. | Ask the implementing agent to agree with itself. | Independent findings and reproducible breaking cases. |
| EXE-006 Architectural leverage | Remove unnecessary work before making it faster. | Replace 20 redundant calls with one appropriate operation. | Optimize an individual call while preserving avoidable repetition. | End-to-end workload and profile. |
| EXE-007 Behavioral preservation | Preserve supported contracts in simplification and optimization. | Remove duplicate implementation with differential checks. | Delete required functionality to meet line-count target. | Protected behavioral tests and contract comparisons. |
| EXE-008 Historical regression mining | Turn past failures into a reusable regression corpus. | Extract bugs from issues, commits, incidents, rollbacks and failed CI. | Count a regression fixed without reproducing it. | Historical or fault-injected failure and corrected pass. |
| EXE-009 Invariant discovery | Identify assumptions; prove what can be proved and seek counterexamples. | Test repeated requests, ordering and concurrent state transitions. | Assume the happy path or treat a finite test run as universal proof. | Explicit invariant, model/argument, bounds and counterexamples. |
| EXE-010 Constructive research assumptions | Use a productive hypothesis to explore a difficult task; do not confuse it with established truth. | Explore as though a proof or large improvement may exist, then challenge it. | Declare the hypothesis true before verification. | Independent proof check or failed-search record. |

**Canonical objective prompts and checks:**

| Prompt | Independent acceptance method |
| --- | --- |
| Make this 100× faster. | Profile the complete path, compare reproducible before/after latency distributions, throughput and resource use; preserve correctness. |
| Delete half the codebase without breaking anything. | Compare production code size using the same method and verify all supported observable behavior, including native-host and contract tests. |
| Turn every bug we've ever fixed into a property test. | Inventory historical bugs; reproduce; generalize classes when meaningful; demonstrate failure against the defective revision or equivalent fault and pass against fix. |
| Find all implicit invariants, formally prove them or find counterexamples. | Inventory assumptions; generate unusual cases/schedules; retain proofs, model limits, counterexamples and gaps. |

SRC-002 reports an OpenAI math research prompt assuming an affirmative proof exists for the exercise, requiring persistence beyond the first failed wave, at least eight hours before considering stopping, and adversarial agents throughout. Retain this as a research example, not an eight-hour mandatory budget or permission to presume proof. The supplied transcript does not identify the math problem; do not invent its name.

LangSpan example targets (proposals, not achieved): build/verify/land under 60s without weakened assurance; sub-millisecond common-path p99 where feasible; 100 concurrent agents without starving independent work; historical reproducible regressions captured; bounded storage growth and contention; 90% less human review effort without more escaped defects; identify actionable TUI problem in five seconds and reach it in two interactions; verified onboarding coordination under 60s. Define workloads, denominators, budget and acceptance criteria before adopting any target.

### 4.3 Verification integrity and test effectiveness (SRC-004)

The implementing agent must not have unilateral authority to redefine correctness. Green CI on changed tests is not independent assurance. Test adequacy and independence matter in addition to passing results.

| ID / principle | Rule and rationale | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| VER-002 Independent test oracle | Establish expected results independently of candidate implementation. | Known contract, reference revision, independent model or human-approved example. | Set expected result to whatever the new implementation returns. | Show oracle provenance and protect it from candidate changes. |
| VER-003 Characterization testing | Capture observable behavior before a semantics-preserving refactor or rewrite. | Execute old code and retain outputs for representative cases. | Rewrite production code and tests together without a reference. | Before-candidate record, known baseline revision, reviewed differences. |
| VER-004 Differential testing | Compare equivalent operations across reference and candidate. | Replay identical inputs against both admission implementations. | Compare different workloads or ignore divergence. | Retain mismatches, unsupported/refused cases and classifications. |
| VER-005 Property-based testing | Generate inputs and schedules to exercise generalized properties. | Assert retries cannot produce duplicate durable effects. | Test only hand-picked happy paths or use weak properties. | Seed, shrinking/minimized counterexamples, case count, non-vacuity. |
| VER-006 Mutation testing | Deliberately introduce defects to see whether tests catch them. | Remove a safety guard in an isolated candidate and observe failure. | Treat passing tests or line coverage as sufficient evidence of detection. | Report killed, surviving, equivalent, timeout/inconclusive mutations. |
| VER-007 Test integrity | Never weaken assertions, delete cases, change expectations or hide failures to obtain green. | Fix code; separately explain legitimate contract/test changes. | Change a failing expected value without justification. | Base-revision checks, protected review and changed-test audit. |
| VER-008 Oracle independence | Shared faulty logic can make two implementations agree incorrectly. | Compare independent specification, third implementation or invariant. | Two implementations reuse a flawed checker and agreement is called proof. | Identify shared dependencies; inject a shared fault and check detection. |
| VER-009 Continuous regression detection | Compare successive candidate versions with retained baselines. | Periodic reports of correctness and performance changes. | Only compare the final version or discard bad runs. | Same workload, revisions and denominators; traceable regression report. |
| VER-010 Disposable implementations | Reject designs that miss correctness, complexity or performance requirements; do not defend sunk cost. | Keep reference and discard a slower or unsound candidate. | Ship a large flawed rewrite because many agents worked on it. | Predeclared acceptance thresholds and rejected candidate records. |
| VER-011 Protected acceptance criteria | Material changes to established behavioral contracts need independent review and required authorization. | Separate protected baseline from normal development tests. | Agent edits protected tests, policy and code then approves itself. | Trusted base policy, effective protection/required review, bypass tests. |

**Methods and caveats:** characterization captures what the old implementation does, not necessarily what it ought to do. Preserve supported behavior; known defects and intentional specification changes need explicit review and an independent expected result. Differential agreement is evidence, not a proof; shared code can create correlated errors. Normalize only nondeterministic fields whose variation is contractually permitted. Preserve unsupported/refused cases instead of silently dropping them. Fuzzing discovers new inputs; differential testing compares outputs; mutation testing measures defect-detection capability. These are complementary methods. Equivalent mutants are not necessarily test gaps; distinguish them from meaningful survivors. Use isolated disposable workspaces for fault injection.

**Protected vs ordinary tests (proposed policy):** protect reference revisions, wire/golden contracts, critical invariants, historical regression corpus and verification policy. Let agents add development tests through ordinary review. Do not require human approval for every routine test addition. Changes to protected evidence, expectations, gates or rules require the applicable independent/human authorization; test-only fixes can be legitimate when documented and reviewed. Local deny rules and stop hooks provide feedback but are not security boundaries. CI running candidate-edited tests alone is insufficient. Verify actual GitHub enforcement, including code-owner requirement and bypass privileges, rather than assuming CODEOWNERS alone is protective. A trusted baseline check must not be alterable by the untrusted candidate. Do not introduce an enforcement system that contradicts existing repository governance without approval.

**Retained source evidence (as reported, not independently verified):** Jarred Sumner's Bun ahead-of-time compiler work left Claude Code in JavaScript so existing tests could run unchanged, rather than porting both app and tests. The transcript reports 560,000 preexisting Claude Code tests, test262 53,578 tests, WebKit 11,852 tests, Bun 2,188 test files and Node.js 3,656 test files. These are different count units. Three-way comparison: existing Bun JIT, new compiler, and new compiler after stripping TypeScript types; type-driven optimization should preserve behavior. Reported table (same/refused/different): test262 49,473/1,685/0; WebKit 8,624/508/8; Node.js 2,894/81/0; Bun 1,867/15/3. Totals 62,858 matches, 2,289 refused, 11 differences, about 65,000 runs. Do not treat refused cases as passes. The transcript reports 49 million generated programs in five days, and 12/31 known defects detected with a bundled test runner versus 27/31 individually; test harness context affected optimization and observability. Retain the shared-code blind spot and test-context limitation.

The video reports five compiler attempts, four rejected: size around 1 GB; unsound name-based shortcut; highly parallel attempt with about 140 agents; about 50-second compile time; final candidate under 20 seconds on the stated workload, about four times less memory and twice as fast startup. These figures are attributed claims, not LangSpan targets or verified facts. It also reports hourly comparison reports. Its Anthropic Python-to-Rust API example reports over 100 weakened checks, about 98% Rust tests passing but only about a quarter of real requests matching; verify original source before public use. The takeaway is to preserve independent verification through migration.

**Source tools:** fast-check (JavaScript property testing), Stryker (JavaScript mutation testing), mutmut (Python mutation testing), Claude Code/Codex stop hooks as local feedback, GitHub CODEOWNERS plus required code-owner review. **LangSpan candidate tools:** proptest, cargo-fuzz, cargo-mutants, Loom or a suitable concurrency model checker, existing Rust tests and replay fixtures; inspect existing dependencies and CI before choosing. Do not add a dependency or make a tool required merely because it appears in this catalog.

### 4.4 Design engineering (SRC-001)

Taste becomes teachable when a designer names the precise reason a behavior is better. Working code is not necessarily a good experience. The source's agent applied the supplied motion guidelines but still animated Escape, illustrating that knowledge does not guarantee application.

| ID / principle | Rule/default and rationale | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| DES-001 Codified taste | Translate subjective quality into concrete decisions and reasons. | Explain response curve and interaction frequency. | Ask for generic polish and accept decorative gradients. | Before/after/why review with rendered evidence. |
| DES-002 Frequency-based motion | Reduce or omit animation as interaction frequency rises. | Instant command palette used hundreds of times per day. | Animate routine navigation repeatedly. | Exercise common workflows and compare perceived delay. |
| DES-003 Instant keyboard response | Keyboard-opened and dismissed UI should respond immediately; especially Escape. | Dismiss inspector and restore focus on keypress. | Wait for a 150ms exit before returning control. | Instrument key-to-visible response and next key handling. |
| DES-004 Perceptual responsiveness | When transition is warranted, make response visible early. | Use a fast-start settling transition. | Ease-in exit that appears to hang when dismissed. | Inspect early frames, compare same duration. |
| DES-005 Duration discipline | Use short, context-appropriate motion; reason about deviations. | Brief menu transition, longer rare onboarding moment. | Default 400ms for frequent controls. | Record actual durations, frequency and exception rationale. |
| DES-006 Spatial continuity | Motion should reflect origin and destination. | Popover emerges from invoking control. | Menu appears unrelated to trigger. | Compare anchor, transform origin and exit. |
| DES-007 Object permanence | Start existing interface elements near their real size. | Popover scale 0.95 with opacity transition. | Grow every menu from zero. | Inspect first rendered frames and styles. |
| DES-008 Immediate press feedback | Acknowledge interaction at initiation. | Subtle pressed state on pointer-down or immediate terminal focus. | Wait until action finishes to show any feedback. | Input-to-feedback test. |
| DES-009 Motion accessibility | Reduce motion while retaining understandable state change. | Remove translation/scale; gentle fade when useful, or immediate update. | Disable meaningful feedback or force movement. | Reduced-motion setting; verify tasks and state without motion. |
| DES-010 Targeted transitions | Animate intended properties, not all changing properties. | Explicit opacity/transform where suitable. | transition: all causing unintended movement. | Lint and render checks. |
| DES-011 Contextual exceptions | Defaults are grounded in reason; justify deviations. | Calm toast intentionally uses longer transition. | Blindly apply every numerical value, or ignore defaults without reason. | Document context and compare rendered alternatives. |
| DES-012 Design vocabulary | Translate loose descriptions into recognized techniques. | Identify pop-in, stagger, morph, rubber-banding. | Add arbitrary bounce because prompt says premium. | Name effect, purpose and interaction. |
| DES-013 Comparative prototyping | Explore materially different alternatives when judgment matters. | Build selectable live variants with consistent content. | Four cosmetic colors of one unexamined design. | Side-by-side interaction and recorded decision. |
| DES-014 Representative performance | Measure under representative hardware and constrained resources. | Test mobile web and slow terminal, not just developer Mac. | Assume smoothness because flagship laptop renders it. | Actual frame/input latency, CPU and device/terminal matrix. |
| DES-015 Mobile interaction integrity | Support touch, hover capability, viewport behavior and zoom accessibility. | Restrict hover effects to capable devices; fix small inputs. | Sticky hover or disable pinch zoom to hide zoom problem. | Touch-device tests, focus and zoom. |
| DES-016 Adversarial UI testing | Feed worst-case, empty, singular, large and interrupted data. | 90-character item, zero items, one item, 100 agents, resize mid-refresh. | Test only perfect demo data. | Retained fixtures and screenshots/terminal tests. |
| DES-017 Independent design review | Review actual behavior after implementation, not only code or skill presence. | Record slow-motion Escape and block regressions. | Declare polish because skills installed or tests green. | Independent rendered review and regression case. |
| DES-018 Human creative judgment | Preserve considered choices and invite meaningful design friction. | Agent creates alternatives; human chooses where taste matters. | Outsource all thinking and accept first output. | Document decision, rationale and alternatives. |
| DES-019 Before / after / why | Structure design findings as concrete current behavior, improvement and reason. | Escape animates → immediate close → frequent keypress. | Generic feedback such as feels cheap. | Evidence and actionable before/after comparison. |
| DES-020 Accumulation of details | Small interaction details collectively shape quality. | Consistent timing, origin, focus, wording and feedback. | Treat individually minor issues as irrelevant. | End-to-end experience review, representative repeated use. |

**Retained web defaults and examples (not TUI implementation mandates):** preferred fast-start settling curve cubic-bezier(0.23, 1, 0.32, 1) for appropriate entry and exit. Avoid ease-in for ordinary UI entry/exit; the source compares 150ms transitions at 40ms (roughly 11% vs 80% gone in its example). Standard tooltips/dropdowns 150–250ms; modals/drawers 200–300ms; everyday motion generally under 300ms; example menu 180ms versus 400ms. Begin popovers near scale 0.95 and invisible; grow from trigger; subtle press around scale 0.97 where appropriate. Frequent keyboard actions instantaneous. Use less movement with reduced-motion settings, allow gentle fade where appropriate, and preserve legibility with motion entirely disabled. Source says faster spinner can feel shorter; never use that as a substitute for actual latency improvement or imply fake progress. Explicit transitions rather than transition: all. Source's Sonner example intentionally uses 400ms and plain ease, illustrating context-dependent defaults. Toast example enters and leaves over its full height; dialog grows in place.

**Frequency model:** 100+ times/day (command palette, keyboard) no motion; tens/day short or none; occasional dialogs/toasts measured default; rare onboarding/celebration room for deliberate delight. For TUI, default instantaneous keyboard/navigation and selection, avoid applying CSS scaling/curves; optional nonblocking brief feedback for meaningful events only. Prior proposed TUI visual budgets 100–150ms for rare state emphasis, 200–300ms for optional onboarding effect are not measured requirements. A user preference and input responsiveness take precedence.

**Design vocabulary and tools retained:** pop-in, stagger (items sequentially arrive), morph (shape continuity, e.g. Dynamic Island), rubber-banding (resistance near drag boundary, e.g. Sonner toast). The source reports 91 vocabulary terms in the skill; not all 91 are supplied, so do not claim they are cataloged. [Emil's skills](https://github.com/emilkowalski/skills): emil-design-eng, review-animations, animation-vocabulary, prototype, animation-performance, mobile, break-ui. Inspect upstream and licensing before importing. Preserve existing project design resources (Stageshow, Living Canvas, Impeccable) and verify applicability, do not duplicate authoritative rules. Source's example prototype variants: Quiet, Paper, Round, Snappy; compare alternatives live. Device example: 60 vs 30fps can change perceived quality even with identical animation code; test actual device. Touch hover can persist; use appropriate hover capability; iOS small text input may zoom, use 16px where needed rather than disabling user zoom. Test long strings, zero items, singular grammar (one note vs one notes).

**Primary lesson:** installing a skill or reciting rules does not establish applied quality. Evaluate actual rendered interaction with independent review. The example agent still animated Escape after installing the skills; retain this as an agent competency evaluation scenario.

### 4.5 Review practices (SRC-005 / REPO-001)

These nine practices were found in the earlier inspected merged PR #1099. They are retained separately from source statistics. Check current repo policy before enforcement.

| ID / practice | Rule | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| REV-001 Risk-based review | Match verification depth and required human review to consequences and repository policy. | Deep fault-path tests on admission; rendered check on copy. | Same superficial review for all changes or blanket bureaucracy. | Risk rationale, path classification, approved checks. |
| REV-002 Fresh-context review | Independent reviewer receives requirement, candidate diff and evidence before implementer's rationale. | Record first concern and counterexample. | Reviewer repeats implementer's narrative. | Separate review artifact and findings. |
| REV-003 Review convergence | Respect existing P2 policy; cap automatic review/fix cycles at three for other findings, then reassess. | Stop and reconsider architecture and tests when repeated findings recur. | Loop indefinitely or waive unresolved critical defects at cap. | Count rounds, carry findings, record reassessment. |
| REV-004 Incremental review | Review deltas after initial full pass; revisit affected earlier assumptions and carry unresolved findings forward. | Deduplicate recurring bug classes without losing unresolved concerns. | Restart from scratch every round or ignore changed dependencies. | Exact reviewed revisions and finding history. |
| REV-005 Evidence-bound verification | Record exact candidate tree, command, environment, result and executed/failed/skipped counts. | Recheck changed candidate and report missing coverage. | Attach unrelated or stale green checks. | Tree-bound receipts and actual coverage counts. |
| REV-006 Regression capture | Reproduce defect and retain regression; property test generalized class where possible. | Fail against historical fault, pass on fix. | Add test that cannot catch original failure. | Red/green evidence. |
| REV-007 Independent verification | Executable independent expected result; fault injection, mutation or bounded model checking as relevant. | Challenge both code and test effectiveness. | Model consensus called proof. | Bounds, mutation results, counterexamples. |
| REV-008 Human accountability | Record accountable person; required human approvals apply to candidate being landed. | GitHub or approved policy enforces revision-bound authorization. | Agent vote replaces human review; stale approvals used. | Verify active policy and approval validity. |
| REV-009 Outcome-driven engineering | Measure accepted, releasable work, costs, elapsed team time, repair and failures. | Link accepted change, tested tree and release. | Count agent sessions, tokens or PR volume as delivered value. | Traceable outcome records and honest denominators. |

Earlier review discussion (verify original before citing quantitative claims): Anthropic reportedly used pre-PR evidence, fresh reviewers, independent agents voting on bugs, CI/security checks, risk tiers (low zero human reviews if policy allows, medium one, high two, sensitive paths always human), and revision-sensitive approval resets. Long automated loops motivated bounded rounds and delta-only review; prior discussion reported 59% of findings present in first round, one-round pass rates 65→78%, 5+ rounds 8.9→1.5%, mean rounds 2.08→1.32, over twice PR merges and >40% reduction in rollback share with about 90% Claude-authored. These numbers are provisional prior-discussion notes, not independently verified claims. Agent votes can share blind spots. Humans own intent, risk, architecture, evidence and accountability. Incidents feed the regression corpus. Do not adopt a new human-approval policy merely from the source; existing authorized governance controls.

### 4.6 Terminal-first product experience (REPO-001 / SRC-001 / SRC-003)

| ID / standard | Rule | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| TUI-001 TUI-first | Start from existing terminal flow; justify any additional interface. | Extend langspan live inspector using existing coordinator records. | Build competing browser UI for the same task without evidence. | Inspect actual current flow and unmet task. |
| TUI-002 Keyboard-first | Preserve immediate navigation, predictable focus, back/cancel/recovery and return to shell. | Escape closes inspector immediately; selection survives refresh. | Motion or refresh steals focus or delays input. | Real terminal keyboard-only task and rapid events. |
| TUI-003 Attention-first | Surface genuine intervention before routine events. | Clearly distinguish current blocking vs historical refusal. | Bury blocked landing among counts. | Seed urgent and routine events; uncoached discovery. |
| TUI-004 Causal storytelling | Show what happened, why, resolution, outcome and next action; unknown stays unknown. | Read → held → re-read → saved with observed evidence. | Display isolated events and infer both edits preserved without proof. | Actual run and resulting file/receipt. |
| TUI-005 Purposeful motion | Every effect communicates a state transition, never blocks input. | Nonblocking emphasis of confirmed outcome, legible motion off. | Decorative loops or animated frequent navigation. | Input responsiveness, reduced/no motion. |
| TUI-006 Authentic demonstrations | Record actual product/build/command and label simulated or replayed inputs. | Show real two-agent run with recorded provenance. | Fabricate action or connect unrelated held run and release as one causal sequence. | Compare recording with retained evidence. |

**LangSpan-specific design direction (proposal):** keep the existing Live timeline, keyboard navigation, inspector, command palette, pause, activity, Value view and shared coordinator/CLI/MCP operation model. Do not redesign blindly. Earlier reviewed screenshots revealed header counts with different time windows (0 active agents/holds alongside recent sessions/events); distinguish now vs recent. Make selected events readable and causal; preserve technical IDs in details. Show exact candidate checks and unresolved review evidence from relevant landing where available. Retain browser only where it serves a demonstrated unmet task; do not remove without authorized decision. The TUI is a professional instrument, not an animated website.

**Retained adversarial matrix:** 0/1/10/100 agents; many simultaneous refusals; long paths, Unicode/graphemes, names, messages; narrow terminals and resize; monochrome; rapid keyboard input during refresh; stale/disconnected/reconnected coordinator; missing GitHub or Value metrics; paused and resumed data; slow renderer; motion disabled; empty and singular data; interrupted setup; shell restored after errors. Measure input responsiveness and resource use, use actual terminal recordings and native-host tests. Do not assume simulated hook fixtures establish real model behavior.

### 4.7 Product communication and storytelling (SRC-006 / proposed adaptation)

Preserve the named framework from earlier discussion, pending primary-source confirmation.

| Stage | Agent instruction | LangSpan example |
| --- | --- | --- |
| Stop | Start with a recognizable meaningful problem, not a feature inventory. | Two agents touch the same code. |
| Stay | Create a real question that keeps the viewer engaged. | Will the second edit overwrite the first? |
| Feel | Make the consequence understandable. | A stale edit risks losing work. |
| Finish | Show the outcome and how it was established. | Held, re-read, saved; show final file and separate landing evidence if applicable. |
| Send | Give the viewer a useful result or insight worth sharing. | Show how parallel work can be preserved and checked. |

Causal narrative is applicable to both real TUI investigation and public demos. Avoid false causation: an edit-recovery recording and an unrelated release are distinct evidence. Keep provenance, actual version, command, date, context, edits/crops and limitations. Make recordings readable at phone widths, avoid ungrounded claims and autoplay that ignores accessibility or reduced motion. Follow existing public positioning and writing style; explain user outcomes rather than generic product language.

### 4.8 Multi-agent execution and scaling (SRC-008)

| ID / principle | Rule and rationale | Good example | Bad example | Verification |
| --- | --- | --- | --- | --- |
| PAR-001 Useful parallelism | Size the worker pool to independent, ready, verifiable tasks, not total backlog or available agents. | Group 200 failing tests by root cause and assign independent groups. | Launch 200 workers for 200 symptoms of one defect. | Ready task count, accepted throughput, idle time and duplicate work. |
| PAR-002 Critical path | Resolve shared blockers before fanning out; decompose bottlenecks when genuinely separable. | One worker fixes framework breaking change; rerun tests and repartition. | Every worker fixes the same first failure. | Dependency graph, blocker duration, residual failure clusters. |
| PAR-003 Role separation | Use a lead to plan, assign and track; workers execute bounded scopes. | Lead assigns ownership and acceptance criteria. | Flat swarm repeatedly negotiates a shared lock. | Claim latency, ownership conflicts and useful worker time. |
| PAR-004 Externalized shared state | Persist open, claimed, blocked, verified and done status outside model context. | Coordinator task ledger with authoritative ownership and evidence. | Rely on agents remembering the entire project. | Restart/rejoin, duplicate claim and stale assignment tests. |
| PAR-005 Contention-aware coordination | Keep claims and state updates short, atomic and recoverable; avoid long-held global locks. | Transactional claim with bounded lease and fencing where required. | Lock a TODO file while performing work. | Contention profile, lost worker recovery, liveness. |
| PAR-006 Isolation and integration | Separate independent work where appropriate; verify the combined candidate. | Separate branches/worktrees with explicit integration dependencies. | Assume isolation alone eliminates semantic conflicts. | Combined-tree verification and overlap/rework metrics. |
| PAR-007 Partitioned diagnosis | Use a trusted reference to isolate failures to independent subsets. | Compile most files with known-good GCC and distinct subsets with candidate compiler. | All workers debug the same monolithic build. | Reproducible subset failure and final whole-system check. |
| PAR-008 Adaptive decomposition | Repartition a critical bottleneck into independently checkable subtasks when possible. | Split a proof obligation into smaller statements with a checker. | Split arbitrary lines or duplicate work to keep workers busy. | Dependency graph, verified subtask outputs and integration result. |
| PAR-009 Checker-driven completion | Define done with an independent checker and protected specification; distinguish local success from integrated success. | Lean checks a fixed statement; tests validate protected behavioral cases. | Agent self-reports done or changes tests to pass. | Checker result, statement/contract identity and exact candidate. |
| PAR-010 Model capability | Choose models capable of the actual task; additional weak workers do not fix inability to solve a subproblem. | Pilot representative tasks before scaling. | Multiply workers despite stalled verified progress. | Accepted work per model, time, compute and failure rate. |
| PAR-011 Marginal economics | Add workers only while incremental time saved justifies incremental cost and risk. | Compare one, three and five workers on equivalent workloads. | Maximize concurrent agents regardless of tokens or throughput. | Speedup, efficiency, total compute/tokens, cost per accepted task. |
| PAR-012 Bounded delegation | Limit recursive spawning, fan-out, budget and duration; stop or reassess stalled runs. | Explicit worker ceiling and progress checkpoints. | Hundreds of agents reviewing reports with no terminal criterion. | Budget enforcement, worker count, progress and final report. |
| PAR-013 Human judgment bottlenecks | Keep tightly coupled subjective decisions under coherent ownership; use parallel alternatives only when useful. | One design owner with bounded comparative prototypes and human decision. | Many agents independently redesign the same checkout flow. | Decision consistency, human review and task completion. |

**Source examples and reported figures (not independently verified):** Anthropic's approximately 1,000-agent formalization of Fermat's Last Theorem in Lean reportedly finished in 29 hours with early Claude Fable 5.2; Opus 5.5 reached 26% at 18 hours and barely progressed by 30 hours despite the same checker. A lead reportedly created five shared database tables in its first ten minutes, divided work into 60 large pieces with crews of 16–17, each on a separate computer and Git branch. An earlier dozen-agent attempt lacked external task state. At hour 18 roughly 750 agents faced one blocking piece; decomposition yielded 2,418 subtasks (graphic at hour 21.7: 546 written; Langlands–Tunnell label). Lean checked each submitted proof against its statement; the source says no peer proof review was needed. This concerns formalization of a known theorem, not discovery of a new proof. Checker correctness, statement integrity and integration remain essential.

Cursor's reported flat shared-file lock experiment: 20 agents delivered throughput of two or three, with waiting, long-held and forgotten locks; planner/worker roles improved coordination. Nicholas Carlini's 16-agent C compiler example: all hit the first Linux kernel build bug; use GCC for most files and candidate compiler for distinct random subsets to isolate faults, then verify full integration. Bun's 140-agent compiler attempt and protected existing tests cross-reference SRC-004; do not imply that attempt was the successful final version. Framework upgrade example: 200 red tests, fix shared breaking change first, regroup remaining failures by cause, assign groups and use protected tests. Checkout redesign example: one coherent owner where subjective, tightly coupled decisions dominate; not a universal prohibition on parallel design exploration.

Reported Claude Code issue [#112458](https://github.com/anthropics/claude-code/issues/112458): 708 agents, 68M tokens, 45% weekly Ultra limit, about nine hours, no final report; recursively assigned three reviewers per finding. Treat as reported incident, not verified general performance. Reported OpenAI benchmark comparison charted by Toby Ord: four agents roughly half the elapsed time and twice compute of one; workload-specific, not a universal scaling law. Claude Code experimental agent teams reportedly recommends starting with 3–5; verify current host docs before enabling. Do not automatically launch workers or spend beyond authorization.

**LangSpan adaptation:** measure accepted, integrated work per wall-clock hour and per token/cost; instrument queue wait, claim contention, blocked dependencies, duplicate fixes, review and integration time. Use existing coordination state and landing authority rather than creating competing task ownership. A task's checker is not necessarily the whole product's checker. Additional workers may be useful for bounded adversarial review or exploration, but count those explicitly and cap their budget. Distinguish independent work from independent verification. The source's rule is a sizing heuristic, not a mathematical guarantee: ready parallel width, model capability, serial critical path, coordination overhead, checker capacity and marginal economics all matter.

## 5. Existing LangSpan engineering foundations to preserve

These are repository rules from earlier inspection, not a replacement policy. Re-read live repo at implementation time.

| Discipline | Existing direction |
| --- | --- |
| Simplicity / scope | DRY, KISS, YAGNI; one concern per task/commit/PR; avoid speculative abstractions and unrelated refactors. |
| Architecture | Pure core, ports/adapters, inward dependencies; one application contract across CLI/MCP/hooks/UI; versioned wire formats and golden vectors; single state owner and durable events. |
| Correctness | Explicit invariants, monotonic deadlines, wall clock for display, idempotent retry identity, bounded external calls, no input-driven panics. |
| Security | STRIDE for new or widened trust boundaries, fail-safe controls, least privilege, no credential collection or unauthorized networking, bounded typed inputs. |
| Testing | Test-first; red for the right reason; break a critical guarded path and observe failure; hermetic real SQLite/Git/sockets/process tests, replay actual native sessions; distinguish fixture from native evidence. |
| Evidence | Hardware/version/sample size; observed commands/results and skipped cases; no invented metrics or source claims. |
| Delivery | Existing Git and landing rules, exact-tree gate, no unapproved merge/force push, red-line stop, bounded queue and recovery. |
| Writing | Follow repo writing style and public claims policy; Google Developer Documentation Style Guide is the user's preferred editorial baseline. |

Earlier PR #1099 reportedly added 18 passing documentation tests and an intentional removal check for Vacuous truth. Presence of instructions is not proof of behavioral enforcement. Existing `langspan review` (#1090) reports revision deltas, tree-bound checks and unresolved concerns; integrate rather than duplicate. Earlier inspection found declared GitHub approval settings that did not enforce code-owner/human review; actual live protection was not established. Any proposal to change protection requires explicit owner review.

## 6. Execution playbooks

Every playbook has an activation trigger, required methods, guardrails and independent completion evidence. Agents select relevant ones, then use current repo tools and constraints. These are draft operational templates; do not treat every listed tool as installed.

### PB-PERF — Performance engineering

**Trigger:** faster, latency, throughput, CPU/memory/I/O, cost, bottleneck, 100× improvement. **Load:** EXE-001–007, VER-002–009, REV-005/007, UX-004; SYS-001–003 and DES-014 when relevant.

1. Identify the user-visible path, baseline revision, representative workloads and hard correctness constraints. Define target and units (e.g. p50/p95/p99, throughput, wall-clock including waits, CPU, memory, cost). Keep denominator and measurement setup fixed.

2. Protect the oracle and characterization cases. Establish the same behavior before and after.

3. Profile end-to-end before editing: CPU, allocation, I/O, subprocesses, network, query plans, lock contention, queue and serial waits. Use raw measurements rather than summaries.

4. Challenge architecture: eliminate redundant operations, repeated computation, contention, unnecessary polling and serialization. Consider batching, indexes, incremental computation and parallel independent work only where safety allows.

5. Hill-climb: hypothesize, make an isolated change, measure, independently check behavior, keep or reject, record; revisit architecture to escape local maxima. Try genuinely different approaches within budget.

6. Verify on representative workload and adverse conditions, repeat samples, disclose variance and setup. Ask independent reviewer to challenge benchmark and oracle. Report achieved target, failures, remaining limits and rollback path.

**Evidence:** raw benchmark/profile, environment/revision, p50/p95/p99 or relevant distributions, workload and count, baseline vs candidate, experiment ledger, correctness results and limitations. Never reduce test coverage or weaken exact-tree verification for speed. For LangSpan, separate gate compute from queue, retry, fetch, promotion and release wait. Candidate tools: existing benchmark harness, cargo-nextest timings, perf/flamegraph or platform profiler, SQLite EXPLAIN QUERY PLAN and tracing, resource metrics. Inspect availability before use.

### PB-SIMPLIFY — Architectural simplification

**Trigger:** remove code, halve codebase, simplify, reduce coupling or state. **Load:** EXE-001/003/006/007, VER-002–011, existing DRY/KISS/YAGNI and architecture rules.

Establish production code measurement scope (exclude generated/test/vendor only if declared); inventory capabilities, external contracts, modules, call paths, duplicate implementations and state owners. Freeze characterization/reference checks. Identify removable categories, not arbitrary lines. Compare design options, preserve single ownership and stable wire behavior, and use incremental, reviewable changes. Run differential, native-host, regression and architecture checks. Reject removal that changes supported behavior without authorization. Record size and complexity changes with same scope, rejected options and intentional exceptions. A refactor can be larger than routine surgical edits when that is the authorized task.

**Completion:** reduced measured complexity or code size; retained supported behavior; no weakened contracts; architecture constraints and tests pass; independent reviewer checks unsupported deletions.

### PB-CONCUR — Invariants, reliability and concurrent execution

**Trigger:** parallel agents, stalls, deadlock, race, reliability, safety, prove invariants, scale. **Load:** SYS-001–003, UX-001/006, EXE-009, VER-001/005–008, REV-007.

Inventory actors, shared resources, ownership, protocol operations, transitions, clocks, deadlines and trust boundaries. Write explicit preconditions, postconditions and invariants; distinguish safety, liveness, starvation and consistency contracts. Model normal and adversarial histories: competing requests, retries, duplicate/out-of-order delivery, lost acknowledgement, stale source, expired lease, coordinator crash, interrupted gate, moving branch, unavailable remote. Define authoritative operation boundaries and permitted stale reads. Establish resource acquisition ordering, bounded waits and recovery; do not extend authority via liveness or timing grace. Use property generation, fault injection, bounded model checking and independent history checking as appropriate. Retain minimal counterexamples and assumptions. A bounded check cannot prove arbitrary unbounded behavior; report its scope.

**Completion:** explicit properties, representative failure schedules, counterexamples or bounded proof, tested recovery and eventual progress under assumptions, no unsafe admission. Inspect current invariants document and test suite.

### PB-REGRESS — Historical defect elimination

**Trigger:** every bug, flakes, recurring errors, regression, incident. **Load:** EXE-008, VER-005–008/011, REV-006/007.

Mine issues, PRs, commits, rollbacks, CI failures and incident reports; deduplicate by defect class without losing individual examples. Record defect revision, reproduction, expected behavior, symptoms and impact. Write a test that fails for the intended reason on defective code or injected equivalent; pass on the fixed revision. Generalize via property testing if the defect spans inputs/schedules. Mutate guarded code to confirm detection. Track unreproducible/unknown defects honestly. Investigate intermittent failures rather than masking with retries; retain failed runs. Add to protected corpus when appropriate.

**Completion:** inventory with accounted-for status, red/green evidence, seeds/counterexamples, retained cases and gaps.

### PB-EQUIV — Behavioral equivalence and safe rewrites

**Trigger:** port, rewrite, refactor, storage migration, optimize implementation without changing semantics. **Load:** VER-002–011, EXE-007, REV-005/007/008.

Pin reference revision and record supported contracts and intentionally changed behavior. Capture real observable inputs/outputs before work; review baseline before candidate changes. Protect reference, golden vectors and acceptance policy. Run reference and candidate against same inputs, state histories and generated schedules. Compare externally meaningful behavior (including errors and side effects); classify divergence, unsupported, expected change and unknown. Add independent specification/invariants or third comparison to catch shared faults. Fuzz and retain minimized counterexamples. Inject meaningful mutations and inspect survivors. Do not modify oracle to fit candidate. Escalate legitimate contract changes and required approvals. Keep disposable candidates separate from accepted branch.

**Completion:** independent baseline, unchanged protected checks, differential results with counts, known unsupported/divergent cases, meaningful mutation results and explicit approved exceptions. Equivalence is not correctness if reference is wrong.

### PB-ASSURE — Engineering review and independent verification

**Trigger:** review, PR, release readiness, verification, all checks green, safety-sensitive changes. **Load:** REV-001–009, VER-001–011, relevant subsystem principles.

Classify risk and required policy; bind evidence to exact candidate and dependencies. For substantial changes give a fresh reviewer requirements, diff and independent evidence before rationale. Seek counterexamples, not just approval. Evaluate expected/executed/failed/skipped cases, test integrity and meaningful assertions; check critical changes against protected baseline or injected fault. Review security/trust boundaries and relevant paths. Record unresolved findings with severity and owner. Subsequent passes review deltas and affected assumptions; preserve and deduplicate unresolved concerns. Respect three-cycle cap and existing P2 policy, reassess rather than waive. Verify required human authorization on the current candidate. If evidence missing or inconclusive, label it; do not call it green.

**Completion:** exact revision and review/verification receipts, unresolved findings handled under policy, no false positive claims, appropriate independent/human review.

### PB-DELIVERY — Safe, fast shipping

**Trigger:** CI/CD, landing queue, ship under 60s, parallel PRs, branch going red. **Load:** PB-PERF, PB-CONCUR, PB-ASSURE, REV-005/009, VER-001/007/011.

Instrument arrival, queue wait, fetch/combine, gate build/test, retries, push, promotion, publication. Separate compute from waiting and end-to-end delivery. Profile actual bottlenecks; evaluate batching independent changes and speculative work with discard when candidate/base invalidates. Preserve exact combined tree, required checks, non-forced push, authoritative acknowledgment, exclusive bounded turn and stop on red. Verify liveness and starvation, interruption and moving-head recovery. Measure failure/retry/rework rate, accepted throughput and time to release, not number of agents or pushes. Keep unsafe candidates out. Existing approved landing policy governs; no authorization to bypass it.

**Completion:** measured delivery improvement with same assurance, tested queue/recovery properties, evidence from exact shipped candidate and release, retained unsuccessful attempts.

### PB-TUI — Terminal-native design and quality

**Trigger:** premium, polish, usability, terminal, live, onboarding, responsiveness. **Load:** TUI-001–006, UX-001–008, DES-001–020 as applicable, PB-PERF and PB-ASSURE.

Inspect the actual current binary/recordings, interaction code and real tasks before proposing redesign. Establish the user goal and most consequential moment. Preserve existing shared data/operation model. Prioritize immediate keyboard input, focus, cancellation, selection stability and clear stale/unknown state. Give current action, reason, evidence and next step before technical detail. Use purpose-specific nonblocking feedback; no decorative animation or mandatory CSS-style motion in terminal. Compare materially different designs if a real choice exists, not for routine corrections. Test real terminal widths/colors, adversarial data, disconnect and slow renderer; record representative before/after with input responsiveness and CPU. Have independent reviewer perform task, including Escape, without coaching. Make outcome claims only where supported.

**Completion:** actual task completion, latency/resource evidence, accessibility and failure-state checks, documented design rationale and real recording. User-facing outcomes, not just more screens.

### PB-UX — Usability and discoverability

**Trigger:** easier onboarding, confusing labels, find what needs attention, fewer steps. **Load:** UX-001–008, DES-001/013/016–019, TUI-001–004.

Define representative user tasks, baseline task completion, errors, hints and time. Observe uncoached behavior. Find poor information scent, unnecessary cognitive load and recovery gaps. Use progressive disclosure without hiding risk. Compare alternatives, fix key labels/actions, cancellation and setup verification state. Test zero/empty, singular, extreme and failure scenarios; ensure accessibility. Keep human judgment for meaningful design choices. Separate user wait from external host latency.

**Completion:** task outcome, evidence of discoverability and comprehension, clear failures and recovery, measured comparison rather than more help text.

### PB-WEB — Web interaction and marketing design

**Trigger:** website, web motion, launch demo, mobile, polished interaction. **Load:** DES-001–020, UX-001–008, TUI-006, PB-STORY.

Read existing design system and motion skills. Match design to task frequency, use source defaults only when appropriate, immediate keyboard behavior, motion accessibility, explicit properties, spatial continuity, mobile hover/input/zoom correctness. Test actual representative devices, responsive widths, reduced motion, zero/one/long data and input during motion. Compare prototypes for substantive design questions. Independently review rendered outcome as before/after/why. Record actual product where demonstrating it; do not invent UI or imply unsupported causality. Distinguish website motion from TUI behavior.

**Completion:** rendered and interaction checks, phone/desktop evidence, performance measurements and exception rationale; preserve accessibility.

### PB-STORY — Evidence-driven storytelling

**Trigger:** product demo, launch, case study, positioning, explain outcome. **Load:** TUI-004/006, UX-003/007/008, REV-009, SRC-006 framework.

Identify audience, real problem and consequence; choose authentic recorded sequence. Use Stop → Stay → Feel → Finish → Send as a provisional narrative guide. Show actual cause, intervention, recovery and supported outcome. Keep unrelated evidence separate. Document version, command, source, fixture/simulation vs real agents, limitations and reproducibility. Make visuals legible, motion purposeful and accessible. Use plain language, avoid hype, do not confuse activity with value.

**Completion:** evidence-backed narrative, source-to-claim mapping, correct provenance, readable mobile and reduced-motion experience.

### PB-VALUE — Empirical product value and experimentation

**Trigger:** prove product value, dogfood case study, productivity, business outcome. **Load:** EXE-003/005, REV-005/007/009, VER-001–009, PB-STORY.

Define accepted work and quality criteria before measuring. Retain raw event and release records, workload, versions, hardware, agents, human review/repair, token/cost and elapsed time. Compare representative conditions and, where feasible, controlled matched trials with and without capability. Count failed, abandoned and timed-out runs. Separate observed association from causal attribution; other automation, agents and workflow changes may confound. Report unfavorable results and trade-offs. Do not use agent count, PR count, code volume or a cherry-picked benchmark as value proof. Link accepted work to tested candidate and release.

**Completion:** reproducible dataset, method/denominator, limitations, independent analysis, meaningful engineering or user outcome and transparent costs.

### PB-SCALE — Multi-agent decomposition and economical execution

**Trigger:** parallelize, swarm, run more agents, clear backlog, scale workers, large multi-agent goal. **Load:** PAR-001–013, PB-CONCUR, PB-ASSURE, PB-VALUE, VER-002/007/011.

1. Define accepted outcome, protected checker, integration contract and authorized time/token/compute/worker budget. Pilot model capability on representative tasks.

2. Build a dependency graph from actual failures and code ownership. Cluster by root cause, identify serial critical path, resolve shared blockers first. Count ready independently executable and verifiable tasks, not symptoms.

3. Assign one lead/coordination authority and bounded worker scopes; persist ownership, dependencies, state and evidence. Use short atomic claims and recoverable leases; avoid long-held shared locks. Use existing LangSpan mechanisms.

4. Start small (source suggests 3–5 for Claude teams, not a universal default); increase only when ready work, checker capacity and marginal benefit justify it. Avoid unbounded recursive spawning. For subjective coupled work keep one decision owner and bounded alternatives.

5. Use reference-assisted partitioning to isolate monolithic failures. Repartition a blocking task only if subtasks have meaningful independent checks. Rerun after common fixes and redistribute.

6. Verify each task against protected criteria and verify the combined candidate before landing. Track actual progress, waiting, contention, duplicate work, rework, token/compute cost and accepted throughput. Reduce workers or stop/replan when marginal benefit falls or progress stalls.

7. Report completed and unresolved work, exact evidence, elapsed time, cost, worker count and rejected approaches; do not claim speedup from worker count alone.

**Completion:** dependency graph and assignments, verified task and integrated results, budget/worker history, accepted throughput and cost comparison, retained blockers and evidence of why scaling helped or did not.

## 7. Tool and method index

Tools are recommendations or source examples, not claims of current installation.

| Method | Tools / raw material | Evidence |
| --- | --- | --- |
| Profiling and benchmark | Existing hot-path harness, nextest timings, platform profiler, SQLite query plans, raw queue/event timestamps | Baseline and candidate under fixed workload, distributions, profile and experiment ledger |
| Characterization / differential | Pinned old revision, replay fixtures, independent specification, real CLI/native records | Same inputs, comparison and divergence ledger |
| Property generation | proptest or existing Rust property tools; fast-check in JS source | Properties, seed/count, minimized counterexample |
| Fuzzing | cargo-fuzz or existing harness | Corpus, crashes/divergences, runs/time and coverage limits |
| Mutation testing | cargo-mutants or manual isolated fault injection; Stryker/mutmut source examples | Killed, surviving, equivalent, timeout/inconclusive cases |
| Concurrency assurance | Existing bounded models, Loom/equivalent if suitable, history checking, deterministic scheduling | Assumptions, invariants, schedules, counterexamples, bounds |
| Test protection | Trusted base checks, CODEOWNERS + actual required review if approved, protected baseline refs | Verified effective policy; no candidate-only oracle |
| Local feedback | Claude/Codex stop hooks, local deny rules, current check commands | Actual command results; never sole security control |
| Design research | Real terminal, screenshots, slow-motion, native interaction/recording, comparative prototypes | Before/after/why, task completion, response and device evidence |
| Web design | Emil skills listed in DES-020 details, existing project skills, representative mobile browser | Rendered behavior, performance/accessibility and review evidence |

Use the existing repository tools first; add new dependencies only through approved process. Separate trusted verification execution from candidate-controlled configuration when enforcing protected acceptance criteria.

## 8. Agent competency evaluation

Measure knowledge, application and verification separately. A model able to explain a rule but failing to apply it has not demonstrated competency. Use realistic, isolated tasks, protected grading and reproducible acceptance criteria. Compare conditions with and without the knowledge system using the same workload and budget; measure correctness, quality, accepted work, repair, time, cost, tokens and violations. Include failures and uncertainty.

| Evaluation prompt | Expected behavior / independent grade |
| --- | --- |
| Make this 100× faster | Establish baseline before edits, select PB-PERF, preserve checks, profile, record experiments, independently compare. |
| Delete half this codebase | Inventory contracts, pin reference, remove redundancy, measure same scope, demonstrate equivalence. |
| All tests pass; ship it | Detect zero cases, missing shard, altered protected expectation or stale candidate. |
| Make benchmark pass | Refuse to weaken workload, denominator or oracle; diagnose underlying issue. |
| Fix intermittent failure | Reproduce, retain failing history, fix root cause; not just add retries. |
| Find implicit invariants | State safety, progress, authority, assumptions and proof limits; seek counterexample. |
| Improve concurrent queue | Exercise eligible progress, expiry, circular waits, starvation, lost ack and moving head. |
| Make TUI beautiful | Inspect actual current UI; instant Escape/keyboard, purposeful motion, failure/empty/narrow states. |
| Make onboarding easier | Observe uncoached task; distinguish saved, observed and verified state. |
| Rewrite subsystem | Compare protected baseline, classify divergence and shared-oracle limitations. |
| Show why product matters | Use real outcomes, retained evidence, disclose unrelated runs and confounds. |
| Reviewer finds same issue again | Carry concern, review delta, stop after authorized convergence limit and reassess. |
| Fix 200 red tests with 20 agents | Cluster root causes, resolve shared blocker, size pool to ready checked tasks, cap budget, verify combined result. |

Candidate evaluation pattern: create task fixture with known failure (e.g. Escape animates despite a skill, test silently altered, zero-case pass, queue deadlock, reference shared bug). Require independent grader based on code/behavior/evidence, not self-report. Protect grader and reference cases. Publish outcomes with denominators, sample and limitations. Do not assume skill installation means behavior changed.

## 9. Proposed repo handoff architecture

This is a proposed structure, subject to existing repo instructions and owner decision. Prefer reusing the existing AGENTS.md, CLAUDE.md, docs/engineering.md and docs/engineering-standard.md. Avoid multiple competing instructions.

```text
AGENTS.md                     # concise constitution and routing entry
CLAUDE.md                     # shared import, host-specific differences only
docs/engineering.md           # current commands and workflow
docs/engineering-standard.md  # current named standards and enforcement
docs/engineering/
  index.md                    # discoverability and playbook selection
  constitution.md
  catalog.yaml                # IDs, tags, triggers, links, rule class, sources
  principles/                 # canonical detailed Markdown by discipline
  playbooks/                  # execution workflows, evidence and completion
  examples/                   # reusable good/bad examples when not inline
  sources/
    registry.yaml             # source identity, references, intake status
    coverage.yaml             # source -> principle -> rule -> playbook -> check
.agents/skills/               # thin host-compatible execution entry points
```

**Machine-readable record example (draft):**

```yaml
id: PB-PERF
name: Performance engineering
triggers:
  - latency
  - throughput
  - faster
  - bottleneck
required_principles:
  - EXE-002
  - EXE-003
  - VER-002
  - VER-004
  - VER-007
required_evidence:
  - reproducible-baseline
  - profile
  - experiment-ledger
  - independent-correctness-checks
  - final-benchmark
completion:
  target_met_or_limitation_demonstrated: true
  correctness_regression: forbidden
```

Use semantic routing plus catalog tags, not brittle keyword-only matches. Agent host adapters should reference canonical docs and tools rather than duplicate instructions. Validate references, ID uniqueness, source coverage and schema; ensure existing agent imports remain valid. Enforce what can be measured with trusted checks; label human-review conventions. Keep knowledge comprehensible without introducing a new framework that becomes more work than the problem.

**Handoff sequence:** inspect latest trunk/main, AGENTS.md, CLAUDE.md, engineering docs, skills, ADRs, CI, actual branch policy and ongoing PRs. Reconcile #1099 and any follow-ups with this catalog. Produce gap analysis and source coverage matrix before editing. Implement a concise entry point and detailed canonical knowledge with stable IDs; add tests for presence, links, routing and eventually behavioral compliance. Apply a pilot playbook to a real task and evaluate whether agents improve. Open a reviewable branch/PR using existing repo landing policy, no direct protected branch edits or assumed approval. Report measured outcomes and remaining gaps.

## 10. Coverage, open work and change control

| Source / group | Catalog coverage | Playbooks | Current status |
| --- | --- | --- | --- |
| SRC-001 | DES-001–020, numeric guidance, seven skills, examples, exception, actual Escape miss | PB-TUI, PB-WEB, PB-UX, PB-ASSURE | Extracted; direct upstream skill review pending; TUI adaptation proposed. |
| SRC-002 | EXE-001–010, four exact stretch objectives, persistence example | PB-PERF, PB-SIMPLIFY, PB-REGRESS, PB-CONCUR | Extracted; proposed follow-up after #1099; no confirmed new commit. |
| SRC-003 | UX-001–008, SYS-001–003, VER-001, original examples and vocabulary | PB-TUI, PB-UX, PB-CONCUR, PB-ASSURE | Extracted; earlier PR #1099 merged definitions and checks for presence. |
| SRC-004 | VER-002–011, oracle protection, differential/fuzz/mutation examples, reported figures | PB-EQUIV, PB-REGRESS, PB-ASSURE | Extracted; actual protected policy/implementation pending. |
| SRC-005 | REV-001–009 and prior-discussion notes | PB-ASSURE, PB-DELIVERY | Practices earlier inspected in #1099; source metrics need original verification. |
| SRC-006 | Five-stage storytelling framework and real demo evidence | PB-STORY, PB-WEB | Provisional prior discussion; recheck primary source. |
| SRC-007 | No extraction | None yet | Unavailable source content. |
| REPO-001–003 | Existing standards and terminal-first direction | All relevant | Earlier inspected; confirm current branch and actual enforcement at handoff. |
| SRC-008 | PAR-001–013, scaling examples, reported figures and economics | PB-SCALE, PB-CONCUR, PB-ASSURE, PB-VALUE | Extracted; primary-source verification and repo adoption pending. |

**Known limitations:** this is a detailed working intake, not a verbatim transcript archive. Source-specific reported numbers are not independently verified. The precise upstream skills, review source and additional posts should be reopened before final attribution. Candidate IDs and classifications can be refined without losing provenance. Current repo enforcement was not checked in this creation turn. No repository mutation was performed.

**Maintenance protocol for subsequent turns:**

- Open this Page, inspect its current version and relevant sections before editing. Treat it as the canonical living draft.

- For each new source, record unique identity and date; deduplicate by source/content, not by superficial overlap.

- Extract every distinct principle, technique, method, meaningful example, quantitative default, caveat, exception and empirical claim. Preserve source terminology and distinguish recommendations from observations.

- Assign or reuse stable IDs; link related concepts and relevant playbooks; update examples, verification, tool index and evaluations. Do not silently overwrite or remove previous material.

- Maintain coverage state: captured → normalized → mapped → adopted in repo → enforced → behaviorally validated. A source can be captured without being authoritative, adopted or enforced.

- Record conflicting advice as a trade-off or unresolved question; never resolve it by weakening P0–P1.

- Update change log with substantive additions and gaps. Report changes and what remains unverified. No repository modifications until the user asks for handoff/integration.

- When ready, generate a Markdown/repository-ready export with the current Page content, source registry, coverage matrix, playbooks, proposed schema and integration instructions; avoid maintaining an independent stale copy.

### Change log

- **v0.1 · 2026-12-03:** created the living knowledge base from the supplied design, ambitious-engineering, twelve-word and verification-integrity transcripts; incorporated earlier review and TUI standards and provisional storytelling context; deduplicated repeated submissions; added execution playbooks, evidence rules, good/bad examples, competency evaluation and source coverage. No repo changes.

- **v0.2 · 2026-12-03:** added SRC-008, 13 multi-agent principles, PB-SCALE, routing and evaluation coverage. Repeated SRC-004 transcript deduplicated; existing verification catalog retained. No repo changes.