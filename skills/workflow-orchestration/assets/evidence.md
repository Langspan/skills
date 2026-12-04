# Verification receipt

- **Work identity:** issue or local draft.
- **Requirement:** the expected behavior this receipt checks.
- **Baseline:** revision and observed behavior before the change.
- **Candidate:** exact commit or tree; include working-tree status when relevant.
- **Environment:** OS, runtime/tool versions and material permissions or limits.
- **Command or procedure:** exact invocation or reproducible user steps.
- **Time and result:** start/end, exit status and actual observation.
- **Counts:** executed, passed, failed, skipped, refused and interrupted, with each unit defined.
- **Retained artifacts:** logs, fixture, screenshots, recording, model result or raw data.
- **Adverse case:** what plausible defect this check would detect.
- **Independence:** expected-result source and any shared logic that limits it.
- **Limits:** untested requirements, environments, unavailable data and proof bounds.
- **Review:** reviewer, candidate reviewed, findings and disposition.
- **Delivery mapping:** landing/promotion/release identity or pending state.

Do not turn an unavailable count into zero or a partial run into a pass. Reassess this receipt when the candidate, contract or environment changes.
