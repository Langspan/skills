# Anonymous public installation — 2026-12-05

**Passed:** the actual Vercel `skills` CLI **1.10.1** installed the single `langspan-skills` package from published commit [`28dc856e`](https://github.com/Langspan/skills/commit/28dc856e1c65ce7c69b94b663ad02a60bbdc9a5a) into a fresh isolated Codex project without GitHub credentials.

The portable equivalent of the executed cached-CLI command is:

```sh
npx skills@1.10.1 add Langspan/skills@28dc856e1c65ce7c69b94b663ad02a60bbdc9a5a --skill langspan-skills --agent codex --yes --json
```

The [execution receipt](anonymous-install.json) records the exact `node` command and cached CLI path used, its output, and the authentication controls. One installation attempt was made; it exited **0** without a timeout. No native Codex session was started.

## Observed result

| Check | Result |
| --- | --- |
| Installed selection | Exactly one skill: `langspan-skills` |
| Destination | Project `.agents/skills/langspan-skills` |
| Install mode | Copy |
| Independent SHA-256 comparison | All eight files exactly match the expected source; no missing, changed, or extra package files |
| Source stability | The candidate's eight files stayed unchanged during the check |
| Installer inventory | One project-scoped, tracked skill; inventory command exited 0 |
| Lock source | `Langspan/skills`, `sourceType: github` |
| Lock `ref` and resolved `commit` | Both `28dc856e1c65ce7c69b94b663ad02a60bbdc9a5a` |
| Installer folder digest | `e584ac9873d9c8b0c1e1d0e67a5d9c04a2c1aefa6071a77e10905d30bc81dd48` |

The pre-fetch source manifest matched the earlier [local installation qualification](../install.md). The public install then matched that manifest independently, tying this result to the published candidate and its full eight-file package.

## Anonymous access controls

Only this command's environment changed. GitHub token variables were absent, the GitHub CLI used a new empty configuration directory, Git system/global configuration and credential helpers were disabled, and HTTP authentication headers were cleared. Interactive authentication and SSH fallback were disabled. No implicit netrc file was present; no credential content was read. `HOME` and `CODEX_HOME` were unchanged.

The exact controls are retained in the execution receipt. No authentication settings or permissions in a real user profile were changed, and no audit-bypass flag was used.

## Retained evidence

- [Expected source](expected-source.json): published candidate SHA and independently computed file hashes before retrieval.
- [Installation execution](anonymous-install.json): exact invocation, authentication controls, exit status, stdout, and stderr.
- [Inventory execution](inventory.json): the actual CLI inventory command and result.
- [Project lock](skills-lock.json): GitHub source, skill path, folder digest, and exact ref/commit.
- [Independent verification](verification.json): installed file hashes and every comparison result.

## Limits

This qualifies anonymous public retrieval, commit pinning, single-package selection, installation, and byte integrity in the tested Codex project layout. It does not establish native discovery, invocation of `$langspan-skills` or `/langspan-skills`, behavior of the entry's modes, or a productivity improvement. Native clients were not retried. The separate local-source check covers installation into both Claude Code and Codex directories; this public-source attempt used only the Codex destination.
