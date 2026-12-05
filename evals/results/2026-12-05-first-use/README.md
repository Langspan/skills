# First useful repair: recorded scenario

On 5 December 2026, one fresh delegated agent used the standalone Engineering Brain package to repair a task filter for a new builder. It received only an isolated copy of the [task inputs](../../fixtures/brain-first-change) and the skill package. The parent conversation and [grading rubric](../../engineering-brain-rubric.md) were not supplied to the solver.

The agent reproduced the disappearing-task failure, changed two lines in the implementation and explained the cause in plain language. It did not add a framework, require LangSpan, request redundant permission or turn the repair into an audit.

## Independent result

The evaluator reran the original contract on both implementations. The baseline exited 1: the repeated-filter test failed in four subcases, while the other three tests passed. The candidate exited 0 with all four tests passing. The task, README, acceptance tests and frozen rubric retained their original hashes.

This is a synthetic Python module repair. It meets the recorded case acceptance; it does not demonstrate native Claude Code or Codex skill discovery, a browser flow, deployed behavior, general reliability or causal improvement from installing the skill. No control arm was run, and complete timing/token costs were not captured.

## Artifacts

- [Receipt](receipt.json): host, scope, attempt accounting and limitations.
- [Frozen inputs](frozen-inputs.json): original task, contract, skill and rubric hashes.
- [Raw response](response.md): retained unchanged, including its original local artifact link.
- [Final implementation](taskboard.py): the committed artifact corresponding to that response.
- [Independent verification](independent-check.json): protected-file and exit-status checks.
- [Baseline output](baseline.log) and [candidate output](candidate.log): evaluator's actual command output.

There was one failed dispatch before a solver started because the concurrent agent limit had been reached. Retrying after another worker completed started the one recorded solver attempt. No attempted solver response was discarded.

The collection base was `8466abea8e83f57da1ef20309bfc67d52aebacdf`; the changed skill is identified by its file hashes. Source installation qualification is recorded separately in [the installation guide](../../../docs/install.md).

## Installation qualification

The real Vercel Skills CLI 1.10.1 installed the final three selected packages from the local working tree into two fresh project directories, one for Claude Code and one for Codex. [The source manifest](installation/source-before.json) identifies all 19 files. [Independent verification](installation/verification.json) found exact file hashes and exactly the selected, project-scoped installer inventory in both destinations. The source did not change during installation.

Raw command receipts are retained for [Codex installation](installation/codex-install.json), [Codex inventory](installation/codex-inventory.json), [Claude installation](installation/claude-install.json) and [Claude inventory](installation/claude-inventory.json). They establish copying and installer tracking, not native discovery or public GitHub access. The separate fresh delegated-agent repair above establishes explicit skill use in that host only.

## Anonymous public installation

After public visibility was verified, CLI 1.10.1 installed the selected packages into a fresh Codex project from `Langspan/skills@e95712080237a8b9fc64197db9a812e376c51817`. Git credential helpers and global/system Git configuration were disabled for that invocation, token variables were absent, and SSH and interactive authentication were disabled. No host authentication state was changed.

The command exited 0. All 19 files matched the final selected local skill bodies, the inventory contained exactly the three selected project-scoped packages, and every lock entry recorded the pinned GitHub revision as both ref and commit. This establishes anonymous public retrieval for that revision. Native agent discovery and use remain separate.

Retained artifacts: [expected files](public-installation/expected-source.json), [command result](public-installation/anonymous-install.json), [inventory](public-installation/inventory.json), [lock](public-installation/skills-lock.json), and [verification](public-installation/verification.json).
