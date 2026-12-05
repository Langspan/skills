# LangSpan Skills

**Your app works. Keep it working as you add features.**

Practical engineering skills for people building software with AI. Give your coding agent the problem in front of you: a feature that breaks something else, code that is hard to change, a slow build, or a release that needs constant attention. These skills give it methods to investigate, make a useful repair, and show what works.

**Edition 0.3.1 · 28 skills · 10 packs.** Start with three skills and the agent you already use.

## Install, then bring your next problem

In your project's directory, run the command for your agent. This installer needs **Node.js 22.20 or newer**.

**Claude Code**

```sh
npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent claude-code
```

**Codex**

```sh
npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent codex
```

Start a fresh agent session in the project, then ask:

> Use engineering-brain. I want to keep adding features to this app without breaking what already works. Inspect the project, explain the most important obstacle in plain language, and recommend the first small fix. Base the recommendation on what you find.

The first result should explain what the agent found and the useful next step. An assessment can also find that your current setup is sufficient. When you ask for a repair, the agent should do the work and check the affected behavior. For a problem you already know, ask directly: “Use engineering-brain to fix this bug…”

See [using the skills with your agent](docs/use-with-your-agent.md) for invocation and discovery help, or [installation and updates](docs/install.md) for other hosts, packs and the Python installer. If you already installed these skills with our managed Python installer, use that updater; review existing copies before switching installers.

## What the three starting skills do

| Skill | What you can ask it to help with |
| --- | --- |
| [Engineering Brain](skills/engineering-brain/SKILL.md) | Find why a change breaks something, make code easier to work with, diagnose slow tests, or get a stalled change delivered. It selects the relevant method and explains the result at your level. |
| [Multi-Agent Readiness](skills/multi-agent-readiness/SKILL.md) | Assess whether your project can support the work you want multiple agents to do. Identify the limiting constraint and a practical repair before adding more workers. |
| [Technical Documentation](skills/technical-documentation/SKILL.md) | Bring a stale README or setup guide up to date, verify the examples, and help a new user reach a useful result. |

You can get value with one agent. A small edit should stay small; a slow build needs a measured bottleneck; concurrent work needs clear ownership. The skills adapt the work to the problem and preserve your project's existing rules and permissions.

The wider [catalog](docs/catalog.md) includes diagnosis, architecture, performance, test integrity, product discovery, design and delivery. Ten overlapping packs group the 28 skills by task. Install more when you need them; the three starting skills include self-contained methods and load further guidance selectively.

## Where this comes from

While building [LangSpan](https://github.com/Langspan/LangSpan.dev), we kept coming back to the same question: how do we turn more agent activity into useful changes with less supervision?

This collection brings together established engineering practices, methods shared by their original practitioners, and lessons from applying them in our own repository. We are sharing the working methods so other people can try them, improve them, and tell us where they fall short.

- **[Lauren Tan's engineering approach](https://www.youtube.com/watch?v=O_zcc6Xl12g)** informs our emphasis on clear code boundaries, safer APIs, checks that enforce important rules, and running the real behavior before expanding automation. See the [timestamped source synthesis](sources/lauren-tan.md).
- **[Matt Pocock's skills](https://github.com/mattpocock/skills)** inform selected approaches to diagnosis, review, planning and writing for agents. Adaptations, pinned sources and licenses are recorded in [upstream source decisions](knowledge/upstream-sources.md).
- **[Google's developer documentation guidance](https://developers.google.com/style)** informs the technical-writing skill: start with the reader's task, use clear language, and provide complete, accurate instructions. See [documentation provenance](skills/technical-documentation/references/provenance.md).

While applying these practices in LangSpan, we have [replaced four guessed waits with observed events](https://github.com/Langspan/LangSpan.dev/commit/ecf1eb30b876551202852253baebf059d227c0a4) and [fixed a startup-order failure with a launch gate and tests for both orders](https://github.com/Langspan/LangSpan.dev/commit/9ec48c03cfa6749442a5d1c24c1b11d19a8d0053). These specific repairs do not establish a general productivity gain or a promise of zero regressions.

The useful pattern is to turn a recurring mistake into a better interface, a clear owner or a focused check, then verify that it addresses the original failure. Keep concise guidance for decisions that still need judgment. [Source decisions](sources/README.md) and [Engineering Brain provenance](sources/engineering-brain.md) distinguish original sources, adaptations and our own observations.

## Use it with LangSpan, if it helps your work

The skills work independently. [LangSpan](https://github.com/Langspan/LangSpan.dev) is our free tool for working with coding agents, and we are refining it alongside this collection.

If you also use LangSpan, the [companion guide](skills/multi-agent-readiness/references/langspan.md) helps your agent inspect the installed version, relevant coordination behavior and recovery. Add the tool when it addresses a need in your project. Installing these skills does not install LangSpan or require you to use it.

## Keep ambitious goals ambitious

The collection also includes methods for pursuing [100x performance](skills/performance-engineering/references/100x-campaign.md), [deleting half the code](skills/architectural-simplification/references/delete-half-campaign.md), [preventing every historical bug](skills/regression-elimination/references/every-bug-campaign.md), and [finding implicit invariants](skills/invariants-and-concurrency/references/invariant-campaign.md).

These are execution methods, not promised results. Establish the baseline and acceptance first, try different approaches, retain failed experiments, and report the best verified result against the original target. Removing a feature or weakening a test cannot make the goal achieved.

## What we have checked

Packaging and installer tests check the collection's structure and tooling. A [first-use scenario](evals/results/2026-12-05-first-use/README.md) records a two-line repair to a disappearing-task filter, with the original acceptance tests preserved. [Readiness scenarios](evals/results/2026-12-05-readiness/README.md) exercise selected agent behavior, including a repair to a synthetic ownership helper. A [documentation scenario](evals/results/2026-12-05-documentation/README.md) records a README repair with working example commands and preserved limitations.

These are bounded observations. They do not show that the skills increase throughput or automatically work in every client. [Evaluation and evidence](docs/evaluation.md) explains how we separate structural checks, task results and controlled comparisons. The [Skill Evaluation](skills/skill-evaluation/SKILL.md) method helps test whether new guidance is worth its cost.

## Contribute and maintain

Bring a concrete task, a failure, or a useful improvement. Keep acceptance independent of the proposed fix and preserve counterevidence. Read [contributing](CONTRIBUTING.md) and [installation and updates](docs/install.md); updating this repository does not update copies already installed in another project.

To check a collection change:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Licensed under [Apache-2.0](LICENSE), with upstream attribution and additional notices in [NOTICE](NOTICE) and `licenses/`.
