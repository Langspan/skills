# TaskCrate

A local CLI for keeping a small list of follow-ups. It uses Python 3.10 or newer
and the standard library. There is no installation step or service to start.

Use an explicit store path for each command:

```sh
python3 taskcrate.py --store /tmp/my-taskcrate.json add "Draft release note"
python3 taskcrate.py --store /tmp/my-taskcrate.json add "Review migration"
python3 taskcrate.py --store /tmp/my-taskcrate.json list
python3 taskcrate.py --store /tmp/my-taskcrate.json complete 1
python3 taskcrate.py --store /tmp/my-taskcrate.json list
```

[REQUIREMENTS.md](REQUIREMENTS.md) defines the intended behavior. Use your own store
path for normal work. Verification should create and remove its own temporary
state so repeated runs never modify a person's list.
