# LangSpan Skills

Prepare your repository for useful multi-agent work. These skills help coding agents assess the working environment, fix the mechanisms that slow delivery, write accurate documentation, and show what actually reached its destination.

**Private edition 0.3.0 · 28 portable skills.** Engineering Brain connects the methods; Multi-Agent Readiness provides an assessment and repair workflow that complements LangSpan.

## Install into a project

Use an account with access to this repository and Python 3.10 or newer:

```sh
git clone https://github.com/Langspan/skills.git langspan-skills
cd langspan-skills
python3 scripts/validate.py
python3 scripts/skills.py install --pack readiness --target ../your-project/.agents/skills --dry-run
python3 scripts/skills.py install --pack readiness --target ../your-project/.agents/skills
```

Choose the directory your coding host actually scans. The `.agents/skills` path is a convention, not a guarantee of discovery. Check the host's skill list or explicitly point it to the selected `SKILL.md`. See [installation and updates](docs/install.md).

The readiness pack installs twelve complementary skills. For a smaller start, install a single self-contained skill:

```sh
python3 scripts/skills.py install --skill multi-agent-readiness --target ../your-project/.agents/skills
```

The installer records content hashes and refuses to overwrite unmanaged skills or edited managed copies. It does not install LangSpan, start agents, change permissions or alter the project's rules.

## Give the agent an outcome

Once the host discovers the skills, normal requests are enough:

> Assess this repository for three coding agents delivering reviewed PRs. What can it support, what limits useful parallel work, and which repair should come first?

> Fix the promotion that stops unless I check on it. Preserve the existing gates and carry the authorized repair through delivery, retaining every attempt and intervention.

> Update this README against the released product. Give a new user a working quickstart, verify the commands, and keep development-only features separate.

A small copy edit still needs only the appropriate edit and check. These methods should reduce supervision, not turn every change into an audit.

## What you get

### A readiness assessment tied to real work

[Multi-Agent Readiness](skills/multi-agent-readiness/SKILL.md) examines task context, architecture, the execution environment, acceptance checks, concurrent work, recovery, authority and delivery economics.

Its [rubric](skills/multi-agent-readiness/references/rubric.md) gives a verdict for a specific task, concurrency, environment and destination: demonstrated within scope, ready for a bounded trial, blocked, or unknown. Strong documentation cannot average away a failed critical transition.

The output is a supported operating mode and a small prioritized repair queue. When remediation is authorized, the agent uses the relevant methods, completes the agreed delivery boundary and reassesses the affected evidence. Read [the companion design and user journey](docs/multi-agent-readiness.md).

### Engineering judgment and completed work

[Engineering Brain](skills/engineering-brain/SKILL.md) turns rough goals, agent updates and uncertain evidence into decisions and execution. It retrieves facts before asking questions, carries forward authorization, chooses a useful method and preserves independent acceptance.

Specialists cover diagnosis, architecture, performance, test integrity, concurrency and delivery. They are loaded selectively. The entry points include fallback methods, so a standalone install does not leave broken dependencies.

### Technical documentation people can use

[Technical Documentation](skills/technical-documentation/SKILL.md) writes and updates READMEs, setup guides, procedures, references, migration guides and release notes. It starts with the reader's task and the actual product version, then applies the project's conventions and Google's developer documentation guidance.

Success means the reader can reach the documented result. Correct commands, working links, clear prerequisites and honest availability matter more than a style score or a decorative template. The [source record](skills/technical-documentation/references/provenance.md) identifies the selected upstream practices and their licenses.

### A way to test the methods

[Skill Evaluation](skills/skill-evaluation/SKILL.md) separates packaging checks, fresh-agent scenarios and controlled comparisons. It fixes acceptance before the run, preserves failed attempts and tests whether added guidance helps enough to justify its cost.

[Recorded readiness scenarios](evals/results/2026-12-05-readiness/README.md) include a misleading green report, a project already ready for bounded supervised work, and an actual repair to a synthetic ownership helper. These are observed task behaviors, not proof that the skill increases throughput.

The [documentation scenario](evals/results/2026-12-05-documentation/README.md) records a completed README repair, working example commands and preserved performance counterevidence against an unchanged release contract.

## How this complements LangSpan

Use the [LangSpan companion guide](skills/multi-agent-readiness/references/langspan.md) to inspect the actual installed version, host discovery, workspace identity, applicable coordination behavior and recovery.

The skills assess and improve the repository and workflow around the tool. General readiness does not require LangSpan. Recommend it where a verified capability addresses an observed coordination need, then check that the real host invokes it. A successful installation alone proves neither coordination nor improved delivery.

Current commands, requirements, permissions and gates belong to the consuming repository. [Adapters](adapters/README.md) index those sources; the [LangSpan example](adapters/langspan.example.json) is a dated starting point to refresh before execution.

## Choose a pack

| Pack | Skills | Use |
| --- | ---: | --- |
| readiness | 12 | Assess a repository, repair constraints, document the result and evaluate the method |
| brain | 11 | Engineering decisions, readiness, documentation and delivery ownership |
| documentation | 3 | Accurate technical writing, source context and verification |
| starter | 6 | Route an idea, investigate, refine work and check evidence |
| engineering | 14 | Architecture, Rust, performance, defects, invariants, documentation and delivery |
| product | 5 | Discovery, strategy, backlog, usability and value research |
| design | 4 | Terminal and web interaction, usability and product narrative |
| marketing | 4 | Strategy, storytelling, experiments and measured value |
| improvement | 5 | Readiness, agent environment, skill evaluation, context and worker economics |
| factory | 28 | The complete collection, still loaded selectively |

Packs overlap and selections are deduplicated. Existing names and install paths remain supported. Inspect a pack with `python3 scripts/skills.py list --pack readiness`. [The catalog](docs/catalog.md) lists each responsibility; `catalog.json` is the machine-readable inventory.

## Keep ambitious goals ambitious

The collection includes execution methods for [100x performance](skills/performance-engineering/references/100x-campaign.md), [deleting half the code](skills/architectural-simplification/references/delete-half-campaign.md), [every historical bug](skills/regression-elimination/references/every-bug-campaign.md), and [implicit invariants](skills/invariants-and-concurrency/references/invariant-campaign.md).

Freeze the scope and acceptance, try materially different approaches, retain failed experiments and report the best validated result against the original target. A narrower benchmark or weaker check cannot make the goal achieved.

For asynchronous work, name the owner, actual wake-up mechanism, durable state, retry policy and terminal outcome. A chat timer cannot continue after its session ends. A review verdict or green build does not establish a release.

## Verify and update

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The validator checks packaging, metadata, references, provenance mappings and bundled copies. Tool tests cover installation, receipts and accounting. Behavioral scenarios test selected tasks. None alone establishes automatic client adoption or a causal productivity gain. See [evaluation and evidence](docs/evaluation.md).

After reviewing a newer collection revision, use `--update` to refresh unchanged managed copies. Updating this repository does not update installed copies in other projects. Keep canonical project policy in its owning repository.

## Sources and maintenance

The first edition adapted 19 LangSpan engineering skills and added six original methods. Version 0.2 added Engineering Brain; version 0.3 adds readiness and technical documentation.

The collection combines established engineering methods, attributed source material and selected observations from our own work. The preserved archive contains 73 supplied transcript sources, including 21 derivative clips. Repetition is not independent corroboration. Lauren Tan's supplied talk informs the emphasis on code/API design, executable constraints and useful verification before expanding automation; its reported throughput is not this collection's benchmark.

Read [source decisions](sources/README.md), [Engineering Brain provenance](sources/engineering-brain.md), [readiness provenance](skills/multi-agent-readiness/references/provenance.md), [the earlier overhaul](docs/engineering-brain-overhaul.md), and [contributing](CONTRIBUTING.md). Retire stale guidance when evidence contradicts it.

Apache-2.0 applies with upstream attribution and additional notices in [NOTICE](NOTICE) and `licenses/`. Private access does not replace source attribution or review before public redistribution.
