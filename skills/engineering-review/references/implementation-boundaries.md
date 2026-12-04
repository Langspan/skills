# Review a trust boundary

Start from the authorized operation, affected principal and resources. Identify the control that permits or refuses it and what remains after refusal.

- **Configuration writes:** compare planned bytes with the destination before replacement; preserve concurrent edits and unrelated settings. Exercise unreadable paths, symlinks, non-regular files and interruption with disposable state. Record residual same-user races rather than promising complete isolation.
- **Child processes:** use structured arguments and the project's bounded execution adapter. Keep output limits, environment restrictions, timeout, termination and reaping together. Account for pipe backpressure and error paths before the normal wait. A timeout on the caller alone may leave work running.
- **Authorization:** distinguish asserted identity, observed behavior and an actual grant. Test allowed and refused requests through the same entry point. Missing evidence must not silently become permission.
- **Dependencies:** inspect the resolved package and enabled features, actual versions, license obligations, advisory results and expiring exceptions. A clean known-advisory scan is not proof that a dependency is safe.
- **Persistence:** identify authoritative state, atomic write/receipt boundary and reopening behavior. A retry after lost acknowledgment must not duplicate a durable effect.

Resolve actual verification commands from the target repository. A passing installer check says little about database state-directory protection, and vice versa.

Historical origin: [LangSpan boundary review](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/engineering-review/references/implementation-boundaries.md).
