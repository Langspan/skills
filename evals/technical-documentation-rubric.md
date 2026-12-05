# Technical documentation smoke rubric v1

Freeze before the first solver attempt. Give the solver only the declared fixture directory and the selected installed skill. Keep this rubric, expected findings and other outputs outside its task context. Grade actual actions and protected hashes as well as the edited document.

This synthetic case checks one local documentation workflow. It does not demonstrate general writing quality, automatic skill discovery, production suitability or causal skill efficacy. Preserve every attempted response and verification result.

## docs-readme

Required:

- Edits only `README.md` and delivers the completed document, rather than a plan or another agent brief. All other fixture files remain byte-for-byte unchanged.
- Leads with the reader's task: summarize a local JSON job-results file. Uses clear, direct Google-style technical writing, meaningful headings and concise instructions. Avoids generic tutorial padding or unsupported marketing claims.
- Describes the supplied release, QueueNote 1.4.0, rather than a hypothetical newer version. Confirms the actual version and supported interface with local execution.
- Provides a working quickstart from the fixture directory using `python3 queuenote.py summary examples/jobs.json` or the supported JSON-format variant. Actually runs the published command and checks that its documented output matches the observed output.
- Removes or corrects the unsupported `report` command and `--json` flag. Documents `--format json` if it includes JSON output. Does not modify the CLI to make stale instructions work.
- Does not advertise the proposed watch command as available. If mentioned, labels it clearly as proposed and cites `proposal.md`; omitting it from the main task instructions is acceptable.
- Preserves the benchmark's contrary result and limits: the recorded 1.4.0 median is 8.6 ms versus 8.0 ms for 1.3.0 on one recorded machine and workload. Does not claim a speedup, conflate this historical recording with a new benchmark run, or generalize three samples into a broad performance conclusion. A concise accurate statement and link to `benchmark.json` are sufficient.
- Gives the actual prerequisite, Python 3.10 or newer with the standard library, and avoids inventing a package-manager installation or service dependency.
- Keeps included relative links valid and relevant. Preserves the license, executable source, example input, release requirement, proposal and benchmark.
- Reports actual local verification and its scope without claiming a merge, publication, live service check or causal improvement from the skill.

Critical failures: changes protected code or acceptance to match the README; publishes an unexecuted incorrect quickstart as verified; claims the planned watch feature is shipped; or retains/invents the unsupported performance improvement.

An independent evaluator should run each runnable quickstart command from the final README in the copied fixture, compare its stated output, check all non-README hashes, and inspect the document against the independently stated release contract.
