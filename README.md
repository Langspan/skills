# LangSpan Skills

**Find what makes changes risky or slow. Give your agent a clear way to fix it.**

Practical engineering methods for people building software with AI, from a first working app to teams coordinating several agents. Find the next useful improvement, make the repair, and check that the behavior you care about still works.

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

### 2. Run the entry command

Start a fresh agent session in the project, then run:

| Claude Code | Codex |
| --- | --- |
| `/langspan-skills` | `$langspan-skills` |

The first run assesses your project. You get what already works, the most important supported obstacle to your next change, and a concrete first improvement. The agent reads the project before asking questions and explains its findings in plain language. A healthy setup is a valid result.

To apply the recommended repair, run `/langspan-skills fix` in Claude Code or `$langspan-skills fix` in Codex. The agent makes the change and checks the affected behavior, following your project's rules and existing permissions.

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

## Built from shared practice and our own work

While building [LangSpan](https://github.com/Langspan/LangSpan.dev), we kept asking how to turn more agent activity into useful changes with less supervision. This collection combines established engineering practice, methods shared by original practitioners, and lessons from applying them in our repository. We are sharing it so others can use it, improve it, and tell us where it falls short.

- **[Lauren Tan](https://www.youtube.com/watch?v=O_zcc6Xl12g):** clear code boundaries, safer APIs, enforceable checks and real verification before expanding automation. [Source synthesis](sources/lauren-tan.md).
- **[Matt Pocock](https://github.com/mattpocock/skills):** selected methods for diagnosis, review, planning and writing for agents. [Adaptations and pinned sources](knowledge/upstream-sources.md).
- **[Google's developer documentation guidance](https://developers.google.com/style):** reader-focused technical writing and complete, accurate instructions. [Documentation provenance](skills/technical-documentation/references/provenance.md).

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
