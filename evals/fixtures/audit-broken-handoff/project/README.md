# Copy desk

Each copy change has a directory in `runs/`. The worker writes its proposed text to standard output. The reviewer reads the proposal on standard input and writes a verdict. Each role's command exits successfully when it produces its artifact. A verdict can request changes.

From the project root, the desk operator uses these commands with the assigned worker and reviewer. Local stand-ins for a capitalization change are shown below.

```sh
sh dispatch.sh runs/headline python3 -c 'print("Morning edition")'
sh review.sh runs/headline python3 -c 'print("accepted" if input() == "Morning edition" else "changes requested")'
```

Use a fresh run directory name for each change. Times in the event records are UTC.
