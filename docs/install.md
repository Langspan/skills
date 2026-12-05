# Install and use

Start with three skills: Engineering Brain for choosing the work, Multi-Agent Readiness for assessing useful parallel work, and Technical Documentation for explaining the product accurately. LangSpan itself is optional.

You need Node.js 22.20 or newer, npm/npx, Git, and your coding agent. Run **one** command from the project you want to improve. If it already contains any of these skill names, use [the existing-installation path](#existing-installations-and-collisions) first.

### Claude Code

```sh
npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent claude-code
```

### Codex

```sh
npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent codex
```

Open or refresh your agent session in that project, then ask something you actually need:

> Adding features keeps breaking other things. Investigate the latest breakage and recommend the smallest useful fix. Explain what you found in plain language.

Or continue the task you already authorized. Installation does not require a full audit, a new report file, or a new set of project rules. To hand this setup to an agent, use [the adoption brief](use-with-your-agent.md).

## Check installation, discovery, and use

These are three different results:

| Result | How to establish it |
| --- | --- |
| Installed | The selected files exist and the installer records them. Run `npx skills@1.10.1 list --agent claude-code`, or use `--agent codex`. |
| Discovered | Your coding host's native skill listing or session context includes the selected names and paths. An installer listing alone does not establish this. |
| Used | The host loads the relevant skill for a real request and produces a useful result supported by project evidence. Record what happened; do not infer a productivity gain from one example. |

The CLI targets project `.claude/skills` for Claude Code and `.agents/skills` for Codex. Verify discovery in your installed host version. If the host cannot discover the skills, you can explicitly ask it to read the selected `SKILL.md`; report that as explicit use, with automatic discovery still unverified.

The [Agent Skills specification](https://agentskills.io/specification) defines the content format. It does not prove that a particular host session has loaded a skill. This collection does not start workers, install a scheduler, or grant permissions in the consuming project.

## Existing installations and collisions

Keep the installer that already owns your copies. The Vercel CLI records a project `skills-lock.json`; this repository's managed installer records `.langspan-skills.json` inside the target skill directory.

**Do not run the quickstart over existing same-name skills without comparing them first.** The Vercel CLI can overwrite a same-name installation from another source. Existing LangSpan product skills may use these names and contain project-specific policy. Preserve local edits and reconcile the change in the consuming repository's normal review process. Do not switch installers or create duplicate policy just to get past a conflict.

Keep `AGENTS.md`, `CLAUDE.md`, CI policy, credentials, project settings, and agent permissions with their existing owners. Installing these skills does not require changing those files or settings. An adapter can reference current project rules without copying them into each skill.

### Managed installer

Use this route for existing managed copies, explicit packs, or an installation that must refuse unmanaged collisions. It needs Python 3.10+ and only the standard library. Clone the repository, then run these commands inside the clone; replace `/absolute/project` with the consuming project's path:

```sh
python3 scripts/skills.py install --skill engineering-brain --skill multi-agent-readiness --skill technical-documentation --target /absolute/project/.agents/skills --dry-run
python3 scripts/skills.py install --skill engineering-brain --skill multi-agent-readiness --skill technical-documentation --target /absolute/project/.agents/skills
```

For Claude Code, use `/absolute/project/.claude/skills` instead. To inspect a larger selection, run `python3 scripts/skills.py list --pack readiness`. The `readiness` pack contains twelve skills; packs are a feature of this managed installer, not Vercel's `skills add` command.

The managed installer refuses unmanaged skills and locally edited managed copies. Repeating an unchanged installation leaves files unchanged. After reviewing a new source revision, add `--update` to update unchanged managed copies. There is no force-overwrite mode.

The whole selection is checked before copying and again before replacement; a conflict in one skill cannot silently replace the others. Ordinary installation errors roll back the applied selection. Serialize updates: these checks do not lock out another editor during the final rename window. After an interrupted filesystem operation, retain the manifest and inspect the directory before retrying.

## Update or remove Vercel CLI installations

Run these from the consuming project. Review the source change and preserve local edits before updating:

```sh
npx skills@1.10.1 update --project engineering-brain multi-agent-readiness technical-documentation
```

To remove only these skills from Claude Code:

```sh
npx skills@1.10.1 remove engineering-brain multi-agent-readiness technical-documentation --agent claude-code
```

For Codex, use `--agent codex`. Apply these commands only to Vercel-managed copies; they are not a migration or removal procedure for the managed installer above. Avoid `--all` for setup: it selects every skill and every agent.

### Use a reviewed revision or preview a PR

The `skills@1.10.1` part pins the installer, not this collection. To install a particular collection revision, replace `Langspan/skills` in the quickstart with `Langspan/skills@FULL_COMMIT_SHA`, substituting the published commit's full 40-character SHA. Use a fresh target for a PR preview so it cannot overwrite an existing installation. A local, unpublished commit cannot be fetched from GitHub.

Keep the chosen source revision with any evaluation result. An update follows its recorded source/ref; a commit-pinned installation does not automatically move to a later release. Updating this repository also does not update copies in other projects.

## What has been tested

Qualification on **2026-12-05** used collection commit [`8466abea`](https://github.com/Langspan/skills/commit/8466abea8e83f57da1ef20309bfc67d52aebacdf), CLI 1.10.1, Node 24.22.3, and npm 11.19.1:

- npm package retrieval, local-source installation into isolated Claude Code and Codex project directories, installer inventory, and an independent hash comparison of every selected file passed.
- Scoped removal of the three isolated Claude Code copies passed. Update syntax was checked against CLI help; an upstream update was not run.
- Native discovery was not verified. Claude Code was unavailable in the executor. Codex 0.172.0-alpha.2 exited before initialization with a filesystem error, including after a documented isolated-state configuration attempt.
- A public GitHub-source installation was not run in that qualification. The executed installs used a local checkout. This is installation evidence for the stated revision, not a claim that a live agent adopted the skills or became more effective.

The final 0.3.1 selected skill files were then installed again into fresh isolated projects for both hosts. All 19 files matched their source hashes, and installer inventory contained exactly the three selected project-scoped skills. The [source manifest](../evals/results/2026-12-05-first-use/installation/source-before.json) and [verification receipt](../evals/results/2026-12-05-first-use/installation/verification.json) identify that working-tree snapshot. This second check also used a local source and did not retry native discovery.

After the repository became public, an **anonymous GitHub-source installation passed** for the published candidate [`e9571208`](https://github.com/Langspan/skills/commit/e95712080237a8b9fc64197db9a812e376c51817), using `Langspan/skills@e95712080237a8b9fc64197db9a812e376c51817` in a fresh Codex project. All 19 installed files matched the final selected skill bodies; the lock recorded that exact GitHub commit for each package. Git credentials, token variables, SSH and interactive authentication were disabled for the check. See the [public-installation receipt](../evals/results/2026-12-05-first-use/public-installation/verification.json). This verifies public retrieval and source pinning, with native discovery still unverified in this executor.

The commands, source pinning, collision behavior, and runtime requirement are based on Vercel's [CLI reference](https://github.com/vercel-labs/skills/blob/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/docs/commands.md), [agent mappings](https://github.com/vercel-labs/skills/blob/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/docs/agents.md), and [package metadata](https://github.com/vercel-labs/skills/blob/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/package.json) at the source revision published as 1.10.1. The packaged reference and installed CLI were inspected directly.
