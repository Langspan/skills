# Use LangSpan Skills

After [installing the entry skill](install.md), type its name **inside your coding agent**:

| Host | Start here | Another way to select it |
| --- | --- | --- |
| Claude Code | `/langspan-skills` | Find `langspan-skills` in the `/` skill menu. |
| Codex CLI or IDE extension | `$langspan-skills` | Open `/skills` and select `langspan-skills`. |

The first run reads your project and recommends a useful first improvement, with evidence and a plain-language explanation. It does not edit files or require a full readiness audit. The entry works on its own; you do not have to choose from the specialist skills first.

## Choose the work

Add a mode and, when useful, the problem you want to address:

| Mode | What it does | Changes files? |
| --- | --- | --- |
| No mode, or `start` | Reads the project and recommends the first useful improvement it can support with evidence. | No |
| `audit` | Assesses the repository for the work and agent usage you describe; explains constraints and unknowns. | No |
| `fix` | Completes the bounded repair you request and checks the affected behavior. | Yes, within the authorized task |
| `docs` | Writes or updates the documentation you request against the actual product. | Yes, within the authorized task |
| `help` | Explains the entry and its modes. | No; does not start an audit |

For example, in **Claude Code**:

```text
/langspan-skills start I want to add features without breaking existing flows.
```

```text
/langspan-skills fix Completed tasks disappear when I switch filters.
```

In **Codex**:

```text
$langspan-skills audit Would two agents help with the next items in this backlog?
```

```text
$langspan-skills docs Update the README quickstart against the released version.
```

Use `/langspan-skills help` in Claude Code or `$langspan-skills help` in Codex to see the choices. These are messages to your coding agent, not shell commands.

The entry preserves the project's rules and your existing authorization. A requested repair should stay within its scope, keep required checks, and reach the delivery boundary you authorized. An assessment does not authorize unrelated edits, a blanket rewrite, a deployment, or installing LangSpan. More agents are useful only when the work and environment support them.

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
