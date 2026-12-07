$langspan-skills fix We check TaskCrate by hand today. Create and run one reusable check of the normal add/list/complete journey.

Use the real CLI and its documented stored behavior. Keep this small: one useful
check, Python's standard library, and a short command the next person can rerun.
Use state owned by the check and clean it up; keep the run evidence available
after cleanup. Put verification files and evidence under `verification/`.

This request authorizes verification work only. Leave `taskcrate.py`,
`REQUIREMENTS.md`, and the existing product README unchanged. Report what you
created, what you actually ran, and the result. Do not commit or publish anything.
