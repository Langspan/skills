# LangSpan Skills

**Make your codebase easier for AI agents to change safely, with less babysitting.**

Start with the change you want to make. Ask your agent what gets in its way, then have it fix the first thing that matters. The aim is fewer avoidable mistakes, useful feedback sooner, and more work finished without your intervention.

**Edition 0.4.0 · 29 skills · 10 packs.** One entry command, with more methods available when you need them.

## Start in two steps

### 1. Install into your project

From your project's directory, run the command for your agent. The installer needs **Node.js 22.20 or newer**.

**Claude Code**

```sh
npx skills@1.10.1 add Langspan/skills --skill langspan-skills --agent claude-code
```

**Codex**

```sh
npx skills@1.10.1 add Langspan/skills --skill langspan-skills --agent codex
```

### 2. Audit your next change, then apply the first repair

Start a fresh agent session in the project. Add what you want to change after the audit command.

| Host | Assess the next change | Apply the recommendation |
| --- | --- | --- |
| Claude Code | `/langspan-skills audit` | `/langspan-skills fix` |
| Codex | `$langspan-skills audit` | `$langspan-skills fix` |

The audit leaves your project intact. It tells you what works, shows evidence for up to three findings, and identifies the first repair and how to verify it. It names anything important the agent couldn't inspect or run. A healthy result can be “no material change needed for your current workflow.”

When there's a repair you want, send the fix command in the same conversation. The agent picks up its recommendation, makes the change and checks the result. One agent is enough for both steps.

[Using the commands](docs/use-with-your-agent.md) covers discovery and examples. [Installation and updates](docs/install.md) covers other hosts, packs and the Python installer. Already using our managed Python installer? Use its updater and review existing copies before switching installers.

## Bring the problem you have

Use `/langspan-skills` in Claude Code or `$langspan-skills` in Codex, followed by an action:

| Action | What you get |
| --- | --- |
| `start` or no action | An assessment and the first improvement supported by the evidence. No project changes. |
| `audit tests` | Findings about a named area, their impact, and prioritized repairs. Assessment only. |
| `fix` | The recommended repair carried through implementation and verification. You can also name an issue, such as `fix tasks disappear when I finish one`. |
| `docs README.md` | An updated document grounded in the actual product, with its instructions checked where possible. |
| `help` | A short guide to the available actions. |

The same entry works for a feature that breaks something else, code that is hard to change, slow tests, or a delivery process that needs constant attention. It can also assess whether more agents would help and what needs fixing first. Small changes should stay small.

Need a reliable way to check your app? Try `fix Create and run a reusable check for adding a task` with your own feature name. The agent uses your existing tools, runs the real user path, keeps the evidence, and leaves a procedure the next agent can reuse. It can also maintain an existing check without changing its expectations to hide a bug. [Examples](docs/use-with-your-agent.md#check-the-running-product) show both requests.

## Built from shared practice and our own work

While building [LangSpan](https://github.com/Langspan/LangSpan.dev), we kept asking how to turn more agent activity into useful changes with less supervision. We learned from engineers sharing their work in public, tried those practices in our own repository, and turned the useful parts into methods other people can try. This collection brings that work together with established software engineering.

People whose work informs the collection include:

| Practitioner | Practice we draw on |
| --- | --- |
| [Lauren Tan](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine) | Make mistakes harder to write through clear boundaries, safer APIs and enforceable checks; create and maintain practical product checks, adapted from [pstack](sources/pstack.md). |
| [Jarred Sumner](https://ai.engineer/talks/TvsF67C2F54-ship-millions-lines-agent-written-code), creator of Bun | Check large changes against independent tests and the existing system; keep measuring as agents iterate. |
| [Nicholas Carlini](https://www.anthropic.com/research/building-c-compiler) | Give parallel agents independent work, strong tests and useful feedback; investigate where the approach breaks down. |
| [Matt Pocock](https://github.com/mattpocock/skills) | Resolve product decisions, break work into useful slices, diagnose failures and learn from review. |
| [Mitchell Hashimoto](https://mitchellh.com/writing/my-ai-adoption-journey) | Improve the agent's tools and feedback so the same mistakes need less repeated supervision. |
| [Armin Ronacher](https://lucumr.pocoo.org/2026/1/14/minijinja-go-port/) | Preserve behavior during ports with shared reference tests and explicit checks for divergence. |
| [Dex Horthy](https://www.humanlayer.dev/blog/humanlayer-resources) | Keep context focused, planning proportionate and consequential design decisions under human ownership. |
| [Simon Willison](https://simonwillison.net/2025/Oct/5/parallel-coding-agents/) | Choose independent work for parallel agents while respecting the capacity to review and land it. |
| [Theo Browne](https://github.com/t3dotgg/tstack) | Carry a change through checks, review and conflicts, with an explicit boundary for who merges it. |
| [Andrej Karpathy](https://github.com/karpathy/autoresearch) | Run bounded experiments, measure the result, and keep or discard each change. |
| [Addy Osmani](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) and the Claude Code team | Verify the running product and evaluate checks against real failures and stable changes. |
| [Emil Kowalski](https://github.com/emilkowalski/skills) | Turn interface quality into concrete interaction, motion and usability checks. |

The [people and practices behind the skills](sources/practitioners.md) also credits Boris Cherny, Lydia Hallie, Lance Martin and his coauthors, Lee Robinson, Delba de Oliveira, Ben Holmes, Brian Kennedy, the authors of Uber's skill evaluations, and the maintainers of the open-source methods we adapted. It traces the video collection to original sources, separates inspiration from licensed adaptations, and records where a claim is still supported only by a secondary account. These are acknowledgments of influence, not endorsements of LangSpan.

We are sharing the collection so others can use it, improve it, and tell us where it falls short.

In an eight-day study of LangSpan, the median time from merging a PR to publishing a tag containing it fell from **159 to 30 minutes** as our delivery workflow changed. CI failures became more frequent, and several workflow changes prevent us from isolating the cause of the shorter wait. The study predates this portable collection; it does not measure these skills' effect. [Our results and their limits](docs/our-results.md) records the evidence.

Our aim is to turn recurring mistakes into better interfaces, clear ownership or focused checks, then verify the result. [Source decisions](sources/README.md) preserve attribution, adaptations and qualifications. [Evaluation and evidence](docs/evaluation.md) distinguishes packaging checks, observed task results and measured comparisons.

## Useful on its own; complementary to LangSpan

These skills work with the coding agent you already use. They do not require the LangSpan tool.

[LangSpan](https://github.com/Langspan/LangSpan.dev) is our free tool for working with coding agents, being refined alongside this collection. When coordination is the problem, the skills can help assess whether its actual capabilities fit your project. The [companion guide](skills/multi-agent-readiness/references/langspan.md) covers that assessment.

## Go deeper when you need to

The [catalog](docs/catalog.md) groups 29 skills into 10 overlapping packs. [Engineering Brain](skills/engineering-brain/SKILL.md), [Multi-Agent Readiness](skills/multi-agent-readiness/SKILL.md) and [Technical Documentation](skills/technical-documentation/SKILL.md) remain available as standalone skills.

Specialist methods cover architecture, performance, recurring defects, concurrency, product work and delivery. Ambitious campaigns include [100x performance](skills/performance-engineering/references/100x-campaign.md), [deleting half the code](skills/architectural-simplification/references/delete-half-campaign.md), [preventing every historical bug](skills/regression-elimination/references/every-bug-campaign.md) and [finding implicit invariants](skills/invariants-and-concurrency/references/invariant-campaign.md). These are methods for pursuing a target, with fixed acceptance and retained failures; they are not promised results.

## Contribute

Bring a real task, a failure, or a useful improvement. [Contributing](CONTRIBUTING.md) explains how to change and verify the collection. [Updates](docs/install.md) explains how to refresh installed copies.

Licensed under [Apache-2.0](LICENSE), with upstream attribution and additional notices in [NOTICE](NOTICE) and `licenses/`.
