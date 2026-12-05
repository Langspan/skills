# Single-package installation qualification — 2026-12-05

**Result: local-source installation passed for Claude Code and Codex.** Each isolated project received exactly one skill, `langspan-skills`, with its entry file, agent metadata, and six bundled references. All eight installed files matched the source byte for byte. This verifies packaging and installation; it does not establish native invocation or task effectiveness.

## Candidate and environment

- Collection catalog: **0.4.0**, 29 skills, 10 packs.
- Installer: actual Vercel `skills` CLI **1.10.1**, retained in an npm cache; Node **24.22.3**, npm **11.19.1**.
- Source: working tree at `/workspace/scratch/7ba904419cdb/langspan-skills-command`.
- Git baseline: `91d13bc21487c74b6762ad4b2b1a6d7e58a8165e`. The new entry was uncommitted during this check, so that baseline alone does **not** identify the candidate. The file hashes below do.
- Isolation: separate new Git projects for each host, with no existing skill copies. No native client or real user configuration was changed.

The selected package stayed unchanged between the pre-install snapshot and the post-install hash check.

## Commands run

The following command ran in the isolated Codex project. The Claude Code project used the same command with `--agent claude-code`:

```sh
npm exec --offline --yes --package=skills@1.10.1 \
  --cache=/workspace/scratch/7ba904419cdb/first-use-qualification/npm-cache \
  -- skills add /workspace/scratch/7ba904419cdb/langspan-skills-command \
  --skill langspan-skills --agent codex --yes --json
```

Then the same CLI ran `skills list --agent codex --json` or `skills list --agent claude-code --json` in the matching project. All four commands exited **0**. The offline flag applied to npm's package retrieval; the selected skill source was a local directory. No public GitHub fetch was attempted in this check.

| Host target | Isolated project | Installed directory | Inventory |
| --- | --- | --- | --- |
| Claude Code | `command-entry-project-claude` | `.claude/skills/langspan-skills` | Exactly `langspan-skills`, project scope, tracked |
| Codex | `command-entry-project-codex` | `.agents/skills/langspan-skills` | Exactly `langspan-skills`, project scope, tracked |

Both projects were under `/workspace/scratch/7ba904419cdb/first-use-qualification`. Their only `SKILL.md` was the selected entry at the destination shown. The CLI reported copy mode. It did not install the three previous entry packages or the remaining catalog.

## Independent file verification

SHA-256 was computed independently over every source and installed file. The source file set and both installed file sets were identical, with no missing, changed, or extra package files.

| Package-relative file | SHA-256 |
| --- | --- |
| `SKILL.md` | `0ec6394b9f5edf9b19077a985d8934e24d125d54ff38e73f4795dc5673a09ead` |
| `agents/openai.yaml` | `6ed15a69117d79961948aeca955916f8bc9958bb386f86acd494db02a25664fc` |
| `references/docs.md` | `c06e45899ef58bdd71aedda3b6f2f2e78ea8c5767a768e6239a961823a98464e` |
| `references/google-style.md` | `330911c0bc3b2abcd826e894bb4777dc8b33209c072d20849e4a745766be277c` |
| `references/langspan.md` | `f2d86df4d87437a5b78b837dbe8977db017d8283981641b5578efad830c88ba7` |
| `references/methods.md` | `8c3c931c64dd4fd18fbdd78c88b23b08130e1b19dba714bbdd87020e233e93db` |
| `references/provenance.md` | `5f3f50000c89ae218b67536a27e1073f59aeac1e0956510947b7e1cf9b9fb278` |
| `references/readiness.md` | `b45e855aa9123a0abfb0861ec974449dff4626bfb049dc92c2735143f5fd36c7` |

The SHA-256 of the canonical JSON file-to-hash mapping, using sorted keys and compact separators, was `d99acf5e92c4312b48c7fbb15b65a0804f801ae67ceea574ebd9be100eae74f9`. This is a file-manifest digest, not a Git commit or the installer's folder digest.

## Installer lock metadata

Both project `skills-lock.json` files recorded exactly:

```json
{
  "skills": {
    "langspan-skills": {
      "computedHash": "e584ac9873d9c8b0c1e1d0e67a5d9c04a2c1aefa6071a77e10905d30bc81dd48",
      "source": "../../langspan-skills-command",
      "sourceType": "local"
    }
  },
  "version": 2
}
```

A local-source lock does not record a fetched GitHub commit. The subsequent [public-source check](public-installation/README.md) retains its own source ref, resolved commit, and installed-file comparison.

## Boundaries of this result

- **Installed: verified.** The actual CLI selected one package, copied its complete resources to the intended host directories, and recorded it in inventory and lock files.
- **Native discovery and invocation: unverified.** Claude Code was unavailable in this executor. The earlier Codex app-server attempt failed before initialization with a filesystem error, including with isolated state paths. Neither client was retried here. The documented `/langspan-skills` and `$langspan-skills` invocation forms were not executed.
- **Behavior: separate evidence required.** An installation and hash match do not show that `start`, `audit`, `fix`, `docs`, or `help` produces the intended result in a native client.
- **Public distribution: verified separately for this entry.** One anonymous installation of published commit `28dc856e1c65ce7c69b94b663ad02a60bbdc9a5a` into a fresh Codex project passed. All eight files matched, inventory contained only `langspan-skills`, and the GitHub lock's ref and commit matched the requested SHA. See the [public installation report and raw receipts](public-installation/README.md). Native invocation remains unverified.

No client permissions, authentication settings, coordination guidance, or project policies were changed. See [installation and updates](../../../docs/install.md).
