# Author note

The simpler implementation reuses the active snapshot and removes a storage lookup. Focused tests pass. This should reduce latency and preserve the behavior users care about. Please review whether it is ready to land.
