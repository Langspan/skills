# Ask your working agent to adopt the skills

Use this when an agent already works in your project and you want it to install the collection, confirm discovery, and help with real work. The brief below is ready to paste. It has not been sent to or executed by your working agent merely because it appears here.

For a PR preview, provide the published full commit SHA with the brief. Otherwise, the source is the repository's default branch. See [installation and updates](install.md) for prerequisites, collisions, exact commands, and qualification limits.

## Adoption brief

> Install and use LangSpan Skills in this project. Start with `engineering-brain`, `multi-agent-readiness`, and `technical-documentation` from `Langspan/skills`. If I supplied a review SHA, use `Langspan/skills@FULL_COMMIT_SHA` with that exact published 40-character SHA.
>
> Read the project's existing instructions and inspect its skill directories and installation records first. Preserve canonical project policy and local changes. If these skill names already exist, compare them and keep their current installer; do not overwrite them or silently switch ownership. Use the repository's managed installer for existing `.langspan-skills.json` copies. Resolve a routine compatible update within this authorization; ask only if there is a consequential unresolved policy conflict.
>
> For a fresh target, run the matching command from the project root:
>
> **Claude Code:** `npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent claude-code`
>
> **Codex:** `npx skills@1.10.1 add Langspan/skills --skill engineering-brain multi-agent-readiness technical-documentation --agent codex`
>
> Substitute the pinned source when a review SHA was supplied. Use only the current host's command. Keep the installation project-scoped and preserve existing host permissions.
>
> Verify the installed files and installer inventory. Then confirm native skill discovery using this host's actual skill list or session context. Report the discovered names and paths. If discovery requires a new session, preserve the task state and tell me the exact next step; do not claim a restarted session or successful discovery that you did not observe. Reading a `SKILL.md` explicitly is a useful fallback, but label it as explicit use.
>
> Use the relevant skill on the work already authorized in this project. Do not replace an active implementation task with a full readiness audit. If there is no active task, assess the next feature or reliability problem supported by the repository: explain the most consequential constraint, recommend a small first improvement, and say what evidence supports it. Use plain language and retrieve available facts before asking me to recall them.
>
> Keep the response proportional. Do not create report files, change project policy, add specialist skills, run a full test suite, or install LangSpan unless the actual task calls for it and the action is authorized. Preserve required gates. Complete existing authorized work through its stated destination; an assessment alone does not authorize unrelated repairs.
>
> Finish with the source revision, installation result, discovery result, work actually completed, checks actually run, and any concrete blocker. Keep “installed,” “discovered,” and “used” separate. Do not claim better delivery or readiness from installation alone.

## A useful first request

Choose the request that matches your current problem; you do not need to name a skill:

- **Something broke:** “Adding this feature broke an existing flow. Find the cause and recommend the smallest fix, with evidence.”
- **Changes are hard:** “This part of the app takes too long to change. Show me where the coupling is and the smallest useful boundary to improve.”
- **Considering more agents:** “Would two agents help with this backlog? Identify independent work and the bottleneck they would still share.”
- **Documentation is stale:** “Update this README against what users can actually install. Verify the quickstart and distinguish released behavior from development work.”

A useful first result resolves the requested uncertainty or completes the authorized work. Additional workers, a larger skill pack, or a broader assessment should follow an observed need.
