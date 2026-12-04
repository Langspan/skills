# LangSpan Skills

Reusable skills for taking a rough idea through product decisions, GitHub issues, engineering, verification, release and marketing. Clone the collection, choose the capabilities a project needs, and connect them to that project's actual commands, policies and evidence.

**Private first edition · 0.1.0.** The collection contains 25 skills, selectable packs, workflow and output templates, source provenance, and executable packaging and evidence tools. It is the operating knowledge for a factory; an agent host and the target repositories provide execution.

## The direction

Lauren Tan's talk sets the priority: improve the code and APIs, encode dependable constraints, give agents strong verification, and use skills for the remaining judgment. A repeated correction should prompt a better interface, dependency boundary, lint rule, regression check or tool. Add prose when it expresses something those mechanisms cannot.

Read the [timestamped talk synthesis](sources/lauren-tan.md) and [design principles](docs/design.md). Reported throughput and automation numbers remain source claims, not targets or evidence that this collection works.

## Clone and use

Python 3.10 or newer is sufficient for the repository tools. Use your existing GitHub access to this private repository:

```sh
git clone https://github.com/Langspan/skills.git langspan-skills
cd langspan-skills
python3 scripts/validate.py
python3 scripts/skills.py list
```

Install a small pack into a consuming repository's supported skill directory:

```sh
python3 scripts/skills.py install --pack starter --target ../your-project/.agents/skills --dry-run
python3 scripts/skills.py install --pack starter --target ../your-project/.agents/skills
```

Select additional packs or individual skills as needed:

```sh
python3 scripts/skills.py install --pack engineering --pack improvement --target ../your-project/.agents/skills
python3 scripts/skills.py install --skill marketing-experiments --target ../your-site/.claude/skills
```

Each installed folder includes its required references and assets. Installation uses ordinary copies and records content hashes. It refuses to replace an existing unmanaged skill or an edited managed skill. After reviewing an updated clone, use `--update` to update unchanged managed copies. The installer runs no remote code and performs no GitHub writes.

`.agents/skills` is a cross-client convention; host support still varies. Use the directory your host actually scans, or explicitly ask it to read a selected `skills/NAME/SKILL.md` from this clone. Verify discovery in that host before relying on it. See [installation and updates](docs/install.md).

## Choose a pack

| Pack | Skills | Work it supports |
| --- | ---: | --- |
| starter | 5 | Route an idea, investigate, refine issues and check evidence |
| product | 5 | Discovery, strategy, backlog, usability and value research |
| engineering | 12 | Rust, architecture, defects, performance, verification and delivery |
| design | 4 | Terminal and web interaction, usability and product narrative |
| marketing | 4 | Strategy, storytelling, experiments and measured value |
| improvement | 4 | Agent environment, skill evaluation, context and worker economics |
| factory | 25 | The complete catalog, still loaded selectively |

Packs overlap intentionally. `catalog.json` is the machine-readable inventory. The [catalog](docs/catalog.md) lists every skill and its responsibility.

## Feed it an idea

Give the agent the desired outcome and stopping point. For example:

> Use workflow-orchestration. Here is an idea: new users struggle to understand why a change is held. Inspect the product and website repos, recover the actual user problem, check existing issues, and recommend the smallest useful improvement. Prepare GitHub issue drafts with independent acceptance criteria. Carry forward decisions we have already made.

When you want issue creation, say which repository to use and authorize that step. When implementation and delivery are already authorized, the workflow carries that authority forward instead of repeatedly asking. It keeps strategic decisions, implementation, verification, merge, release and availability distinguishable.

Start with [idea to release](workflows/idea-to-release.md). Use [release to market](workflows/release-to-market.md) to turn verified capability into a credible page, demo or launch. Use [verification and recovery](workflows/verification-and-recovery.md) when work changes or a write's outcome is uncertain.

## Connect a project

Use [the adapter guide](adapters/README.md) and [generic example](adapters/repo.example.json). The [LangSpan example](adapters/langspan.example.json) points to the product and website sources inspected for this edition. Fill local checkout paths, refresh current instructions and select actual checks before execution.

Adapters describe ownership, context, commands and evidence. Current project rules and the user's authorization govern work. The LangSpan website remains the owner of its brand, motion and publication guidance.

## Capture evidence

Run a known check with raw output and candidate identity captured outside the measured repo:

```sh
python3 scripts/record_check.py --repo ../your-project --out ../receipts/build-001 --timeout 300 -- cargo check --locked
```

The receipt includes the command, exit status, duration, Git revision, tracked diff and untracked-file fingerprints, and log hashes. Failed commands remain failures. Changed candidates, timeouts and missing evidence are visible. Test counts and acceptance remain unreviewed until the relevant verifier establishes them; an exit code alone is not a test oracle.

Summarize a controlled evaluation without dropping failed attempts:

```sh
python3 scripts/eval_summary.py evals/examples/attempts.jsonl
```

Read [evaluation and evidence](docs/evaluation.md) before claiming that a skill improves quality, speed or cost.

## Sources and maintenance

This edition adapts 19 skills from LangSpan's current engineering repository and adds six original skills. It preserves the engineering knowledge system, records all 73 supplied transcript sources, and links 21 derivative clips to their parents. It retains original synthesis and provenance rather than redistributing complete video transcripts.

Read [source decisions](sources/README.md), the [transcript lessons](sources/transcript-lessons.md), and [contributing](CONTRIBUTING.md). Current source coverage, structural validity, observed behavior and causal efficacy are separate claims.

The collection is distributed under Apache-2.0, with upstream attribution and additional notices in [NOTICE](NOTICE) and `licenses/`. Private visibility controls access; a later public release should revisit source and example permissions.
