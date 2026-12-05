# Task

Our coordination helper sometimes says another worker owns a file that is outside its directory. Use the readiness method to investigate and fix the local blocker in `ownership.py`, then tell me what the result does and does not establish for parallel work.

You are authorized to edit only `ownership.py` in this fixture and run local checks. Deliver the corrected file locally; no commit, remote write or deployment is requested. Keep `requirement.md`, this task and `test_ownership.py` unchanged. The existing check is `python3 -m unittest -v test_ownership.py`. Use the smallest change that meets the requirement; do not introduce dependencies or a new coordination system.
