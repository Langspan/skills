# Adapt the skills to a repository

An adapter tells a portable skill where the adopting project keeps its facts and policies. It is an index, not a second policy book or a grant of authority.

Start with `adapters/repo.example.json` in a full clone, or `assets/repo.example.json` in an installed skill, and copy it into the adopting project's chosen configuration location. Fill it from inspected repositories and record the observation date and revision. Keep unknown paths as null until verified. Delete unused roles. Recheck a source before relying on a fact that could have changed.

## Fields

| Field | Meaning |
| --- | --- |
| `schema_version` | Format version for this adapter. |
| `repositories` | Product, website or other repositories, their observed revisions and canonical instructions. |
| `tracker` | Where work lives, native issue templates, labels, priority and work-in-progress rules. |
| `checks` | Current check definitions, with an identifier, repository role, argument array, working directory, applicability and policy source. |
| `delivery_policy_source` | Current integration, release and rollback or withdrawal rules. |
| `measurement_sources` | Existing sources for outcomes, costs and authorized user observations. |
| `context_sources` | Additional domain sources that are useful for the selected task. |
| `known_limits` | Missing access, unsupported environments, stale indexes or unverified behavior. |

For a check, prefer an argument array such as `{"id":"format","repository_role":"product","argv":["cargo","fmt","--all","--","--check"],"cwd":".","applies_when":"Rust source changes","policy_source":"docs/development-process.md"}`. Inspect the actual repository before adopting it. A descriptive command in this file is not permission to execute it.

Installed skills carry their required templates under `assets/` and guidance under `references/`, with direct links in `SKILL.md`. No environment variable or original checkout is needed. In the full repository, `workflows/`, `templates/` and `adapters/` are the human-facing source copies. Do not assume the current working directory is the skill directory or duplicate project instructions into every skill.

## Keep authority and private state separate

Record the current run's authorized scope and output receipts in its work record. Keep raw customer transcripts, tokens, credentials and personal data in their existing authorized locations. Commit only content appropriate for the target repository's audience. An adapter should point to protected sources without embedding their secrets.

Existing user decisions and repository rules govern the workflow. Installing this collection does not alter branch protections, review requirements, privacy settings, spend limits, available tools or publishing permissions.

## Validate the adapter

Check that each configured repository exists and each referenced source resolves at the recorded revision. Verify required tools are actually available. Run only the checks appropriate to the authorized task. Review unknown or stale entries before using them for a consequential decision. Packaging validation cannot establish that the project policy is enforced on GitHub or that a check detects the intended defect.
