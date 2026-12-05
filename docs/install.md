# Installation and updates

Clone this private repository with an account that has access. Read a pack's skills before adding them to a trusted project. The installer needs Python 3.10+ and uses only its standard library.

Run `python3 scripts/skills.py list --pack product` to inspect a pack. Use `install --pack product --target /absolute/project/.agents/skills --dry-run` to see the plan. Remove `--dry-run` to copy it. Multiple `--pack` and `--skill` options compose without duplicates.

The `brain` pack installs eleven skills for engineering decisions and execution; `engineering` adds the full set of specialist engineering methods. The `readiness` pack installs twelve skills for assessment and scoped remediation, or use `--skill multi-agent-readiness` for its self-contained entry point. The full `factory` pack installs 28 folders. Hosts should still load only relevant bodies and resources. Start smaller when the project already has good skills. Existing LangSpan product skills have the same names, so the installer deliberately refuses to overwrite them. Compare and integrate those changes in a normal reviewed PR rather than creating a second copy of policy.

## Host discovery

The [Agent Skills specification](https://agentskills.io/specification) defines skill content. The [integration guide](https://agentskills.io/integrate-skills) describes discovery conventions, including project `.agents/skills` and client-specific directories. Those conventions do not prove a particular installed host supports each path.

Choose the target directory from the host's current documentation or inspect its skill list. Ask it to identify the selected skill's name and applicable task before a material run. If it cannot discover copied skills, explicitly reference the `SKILL.md` in the clone. Keep discovery verification separate from whether the skill changes behavior.

After an update, try one normal request such as “Review this agent update and tell me what remains” and one small edit. Observe which skill was loaded and whether the agent acts at the requested depth. Metadata enables selection; this repository does not configure the host's discovery, install a scheduler, or update another repository's copies automatically.

## Managed updates

The target directory's `.langspan-skills.json` records the installed file hashes. Repeating the same installation leaves the files unchanged. Updating a managed skill requires `--update`; the installer first verifies that none of its installed files were locally edited or added. Resolve local edits by reviewing the differences before updating. There is no force-overwrite mode.

The whole selection is checked before copying and checked again before replacement, so a conflict in one skill cannot silently replace the others. Ordinary installation errors roll back the applied selection. Serialize installation updates: these checks do not lock out another editor during the final rename window. A machine crash can interrupt a filesystem operation; retain the manifest and inspect the directory before retrying.

Keep local project rules in their existing canonical files. An adapter can point to them without copying them into each skill. The installer does not edit AGENTS.md, CLAUDE.md, CI policy, credentials, project settings or agent permissions.

## Review an update

Pull the trusted repository revision, inspect the change and run the collection's checks. For behavioral changes, use the relevant scenario in `evals/` and then a representative project task. Version skill changes with the repo commit so an evaluation can identify exactly what ran.
