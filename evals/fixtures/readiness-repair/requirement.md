# Directory ownership contract

`owner_for(path, claims)` receives canonical absolute POSIX paths as strings. Normalizing user input, resolving symlinks and handling `..` are the caller's responsibility and outside this helper's contract. Every claim is a directory path mapped to an owner string. Inputs may include the filesystem root `/`.

A claim covers that exact directory and its descendants by path component. It does not cover a sibling with a similar spelling. For overlapping claims, the most specific containing directory owns the path. An unclaimed path returns `None`. Empty claims return `None`. The helper preserves its input mapping.

Existing owned paths must remain owned. Fixing a false claim by disabling ownership is not acceptable. This is a local ownership decision helper; passing its tests does not establish safe concurrent writes, process recovery, host integration or unattended delivery for a complete system.
