# LangSpan Skills

Engineering judgment and execution methods for agents working on real software. Bring a rough goal, a failed run, an agent update or an ambitious request. The collection helps the agent choose the right method, do the authorized work, and show what actually reached its destination.

**Private edition 0.2.0 · 26 portable skills.** The Engineering Brain entry point connects the specialist methods. The installer, evidence tools and evaluation cases keep the collection usable and reviewable.

Read [the overhaul decisions](docs/engineering-brain-overhaul.md) and [observed validation](evals/results/2026-12-05-overhaul/README.md) for what changed and what the checks establish.

## Start with the Engineering Brain

[Engineering Brain](skills/engineering-brain/SKILL.md) handles the decisions that sit between a request and effective work:

- Recover the intended outcome and current evidence before accepting a proposed fix.
- Give a firm recommendation and usable brief for advice; perform the work when execution is authorized.
- Carry forward decisions and permissions, and ask only consequential unanswered questions.
- Match verification to the risk. Keep a simple edit simple.
- Preserve ambitious targets, failed experiments and independent acceptance.
- Own handoffs, recovery and delivery through the requested destination.
- Explain progress in terms of useful outcomes, elapsed time and manual intervention.

It selects relevant methods rather than loading every skill. Its fallback methods are bundled, so installing the entry point alone does not leave broken local references. Specialist skills add depth when the host can discover them.

## Install into a project

Use your existing access to this private repository. Python 3.10 or newer is sufficient; repository tools use the standard library.

    git clone https://github.com/Langspan/skills.git langspan-skills
    cd langspan-skills
    python3 scripts/validate.py
    python3 scripts/skills.py list --pack brain
    python3 scripts/skills.py install --pack brain --target ../your-project/.agents/skills --dry-run
    python3 scripts/skills.py install --pack brain --target ../your-project/.agents/skills

For deeper implementation campaigns, add the engineering pack. Pack selection is deduplicated:

    python3 scripts/skills.py install --pack brain --pack engineering --target ../your-project/.agents/skills

Each folder includes its required references and assets. Installation records content hashes and refuses to overwrite unmanaged skills or edited managed copies. After reviewing a newer collection revision, use --update to refresh unchanged managed copies.

Choose the directory the actual host scans. The .agents/skills path is a convention, not a guarantee of discovery. Check the host's skill list or explicitly point it to a selected SKILL.md. Updating this repository does not update other projects or install background execution. See [installation and updates](docs/install.md).

## Give it the outcome

Normal requests are enough once the host discovers the skills:

> Review this agent update. Give me the CTO-level BLUF: what did we learn, what is fixed, what remains, and what should happen next?

> Make this 100x faster. Do the work. Measure the same complete operation, preserve its contracts, and retain failed experiments.

> Are we better off refactoring in place or replacing this component? Test the decisive architectural claim on a representative slice.

> Fix the promotion that stops unless I check on it. Carry the authorized change through delivery and show repeated genuine successes, including recovery evidence.

The four campaign references cover [100x performance](skills/performance-engineering/references/100x-campaign.md), [deleting half the code](skills/architectural-simplification/references/delete-half-campaign.md), [every historical bug](skills/regression-elimination/references/every-bug-campaign.md), and [implicit invariants](skills/invariants-and-concurrency/references/invariant-campaign.md). They preserve the literal objective while keeping behavior, denominators and proof obligations honest.

A plain static heading change still needs only the appropriate edit and check. The collection does not turn every request into a campaign.

## Choose a pack

| Pack | Skills | Use |
| --- | ---: | --- |
| brain | 9 | Engineering decisions, diagnosis, measured execution and delivery ownership |
| starter | 6 | Route an idea, investigate, refine work and check evidence |
| engineering | 13 | Architecture, Rust, performance, defects, invariants, verification and delivery |
| product | 5 | Discovery, strategy, backlog, usability and value research |
| design | 4 | Terminal and web interaction, usability and product narrative |
| marketing | 4 | Strategy, storytelling, experiments and measured value |
| improvement | 4 | Agent environment, skill evaluation, context and worker economics |
| factory | 26 | The complete collection, still loaded selectively |

Packs overlap. Existing names and installation paths remain supported. [The catalog](docs/catalog.md) lists every responsibility; catalog.json is the machine-readable inventory.

## Carry work through its destination

[Workflow orchestration](skills/workflow-orchestration/SKILL.md) connects product decisions, issue slices, implementation, verification and release when the task needs that span. [Delivery engineering](skills/delivery-engineering/SKILL.md) traces actual progress and repair.

For asynchronous work, name the owner, actual wake-up mechanism, durable state, bounded retry policy and terminal outcome. A timer inside an interactive session cannot continue after that session ends. A review verdict or green build does not establish a release.

Use the existing tracker as the system of record. The [work-record template](templates/work-record.json) can capture destination, attempts, interventions and continuation when there is no suitable existing record. It is a template, not a scheduler.

## Connect the real project

The consuming repository owns its requirements, architecture, commands, gates and authority. Use [the adapter guide](adapters/README.md) to index those current sources. The [LangSpan example](adapters/langspan.example.json) is a dated starting point; refresh it before execution.

Lauren Tan's talk informs the priority: improve code and APIs, encode dependable constraints, supply useful verification, and use prose for the remaining judgment. Keep useful rationale and legitimate deadlines. Another team's comment bans, token ratios or reported throughput are not universal policy. See [source interpretation](sources/lauren-tan.md) and [design principles](docs/design.md).

## Verify the collection and its results

    python3 scripts/validate.py
    python3 -m unittest discover -s tests -v

The validator checks packaging, UI metadata, local references, source mappings and bundled copies. Tool tests exercise installation, evidence recording and accounting. Fresh-context tasks test selected behavior. None alone establishes that skills improve delivery or guarantee host adoption.

For a real check, capture the command, candidate and raw logs outside the measured repository:

    python3 scripts/record_check.py --repo ../your-project --out ../receipts/build-001 --timeout 300 -- cargo check --locked

Summarize attempts without dropping failures:

    python3 scripts/eval_summary.py evals/examples/attempts.jsonl

Read [evaluation and evidence](docs/evaluation.md) and [behavioral scenarios](evals/README.md). Test prompts and inputs are separate from their grading rubric. Results retain failed attempts and limits; comparative efficacy remains unestablished without a controlled study.

## Sources and maintenance

The first edition adapted 19 LangSpan engineering skills and added six original methods. This edition adds Engineering Brain and revises the existing collection using the owner's working contract and demonstrated failure mechanisms. [Source decisions](sources/README.md), [Engineering Brain provenance](sources/engineering-brain.md), and [contributing](CONTRIBUTING.md) describe the scope.

The preserved archive contains 73 supplied transcript sources, including 21 derivative clips, plus dated engineering knowledge. Historical source snapshots are not automatically refreshed instructions. Preserve attribution, qualifications and counterevidence; retire stale active guidance instead of continually extending it.

Apache-2.0 applies with upstream attribution and additional notices in [NOTICE](NOTICE) and licenses/. Private access does not replace source attribution or a review before public redistribution.
