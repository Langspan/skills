# Use LangSpan Skills

Make your codebase easier for AI agents to change safely, with less babysitting. After [installing the entry skill](install.md), tell your coding agent what you want to change. For example, you might want to add a view to a task board.

| Host | First message | Follow-up in the same conversation |
| --- | --- | --- |
| Claude Code | `/langspan-skills audit I want to add a view for overdue tasks.` | `/langspan-skills fix` |
| Codex CLI or IDE extension | `$langspan-skills audit I want to add a view for overdue tasks.` | `$langspan-skills fix` |

The audit tells you what works, gives up to three findings with evidence, and recommends the first repair and a way to check it. It flags anything important the agent couldn't verify. If the workflow already supports your change, the audit can end there. Otherwise, send the follow-up to apply the recommendation. The agent already has the target and completion check.

## Choose the work

Add a mode and, when useful, the problem you want to address:

| Mode | What it does | Changes files? |
| --- | --- | --- |
| No mode, or `start` | Reads the project and recommends the first useful improvement it can support with evidence. | No |
| `audit` | Assesses the part of the workflow your next change relies on. | No |
| `fix` | Applies the preceding recommendation or a repair you name, and checks the affected behavior. | Yes, within the authorized task |
| `docs` | Writes or updates the documentation you request against the actual product. | Yes, within the authorized task |
| `help` | Explains the entry and its modes. | No; does not start an audit |

You can also name a symptom directly, such as `/langspan-skills fix Completed tasks disappear when I switch filters.` To select the skill from a menu, use `/` in Claude Code or `/skills` in Codex.

The entry preserves the project's rules and your existing authorization. A requested repair should stay within its scope, keep required checks, and reach the delivery boundary you authorized. An assessment does not authorize unrelated edits, a blanket rewrite, a deployment, or installing LangSpan. More agents are useful only when the work and environment support them.

## Check the running product

Use the same `fix` action when the missing piece is a way to check what a user actually does:

```text
/langspan-skills fix Create and run a reusable check for adding a task, then confirming it is still there after reopening the app.
```

Use `$langspan-skills` in Codex. The agent first looks for an existing check. If a new procedure is needed, it belongs in your project and uses its actual commands. It covers setup, the correct app instance, the user action, evidence and cleanup. The agent must run the procedure before calling it verified; a missing browser, credential or environment remains an explicit gap.

To maintain it later:

```text
/langspan-skills fix Check whether our task-creation verification procedure still works. Update verification files if needed; leave product code unchanged.
```

The result may be a proven correction, no change needed, or a concrete blocker. If the product is broken, the agent preserves the failing check and reports the defect. It does not make the expectation match the bug. These requests do not schedule recurring work.

## If the command does not appear

Check that the installer lists the entry for your host:

```sh
npx skills@1.10.1 list --agent claude-code
```

Use `--agent codex` for Codex. Then check the host's native skill menu or session context. The installed directory should be `.claude/skills/langspan-skills` for Claude Code or `.agents/skills/langspan-skills` for Codex, relative to the project root. Refresh discovery or start a fresh session if needed. Preserve any active task before restarting.

An installer listing proves the files are installed; a native listing proves the host discovered them. A useful response to a real request establishes that the entry was used. Keep those results separate. If native discovery remains unavailable, explicitly asking the agent to read the installed `SKILL.md` is a fallback, not proof that the command works.

These invocation forms follow the official [Claude Code skill documentation](https://code.claude.com/docs/en/skills) and [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills). Claude Code accepts trailing request text as skill arguments. Codex supports explicit `$` mentions and its `/skills` selector; this collection does not register `/langspan-skills` as a Codex command. See [qualification evidence and limits](install.md#what-has-been-tested).

## Ask an existing agent to install it

If your agent is already working in the project, this short request is enough:

> Install the `langspan-skills` entry from `Langspan/skills` for this host using its installation guide. Preserve existing skill copies, project rules, and permissions. Confirm native discovery, then use the mode that matches the work I already authorized; if there is no active task, run `start` and recommend the first useful improvement.

For a PR preview, include its published full commit SHA and use the [pinned-source form](install.md#use-a-reviewed-revision-or-preview-a-pr). If installation needs a fresh session, the agent should say exactly what remains. This request has not been sent to your working agent simply because it is documented here.

The name `langspan-skills` keeps this entry separate from the LangSpan tool's existing `langspan` coordination skill. Preserve that tool guidance; see [existing installations and collisions](install.md#existing-installations-and-collisions).
