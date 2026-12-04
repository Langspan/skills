---
name: software-architecture
description: "Design ownership, interfaces and separation of concerns before implementation. Use when deciding where a domain rule belongs, separating policy from storage or presentation, designing a module boundary, or preventing callers from reconstructing hidden decisions."
---

# Software architecture

## Establish the decision

Read the governing architecture decisions, an existing entry point and one real caller in the target repository. Identify its enforced dependency boundaries and resolve check commands from current project instructions or its adapter. Use architectural-simplification when the objective is deleting existing complexity.

Trace one request through its decision, durable effect and reply. Name the authoritative owner and what a consumer can establish if the reply is missing. Pin an independently checkable distinction before a consequential change.

## Method

1. Identify changes that can arrive separately, such as report pagination and admission policy. Group behavior that must change together; keep independently changing policy, persistence and presentation apart.
2. Sketch the narrowest useful operation from the caller's perspective. Include identity, errors, freshness, cancellation and consistency only where they matter. Name the decisions hidden inside the module and the obligations left to each caller.
3. Compare a plausible second design against a real future change. List affected modules and clients. Prefer a clear rule owner and fewer opportunities for contradictory answers, with enough evidence to detect a regression. An existing function or type may be enough.
4. Put domain decisions in the project's chosen domain layer and effects at explicit boundaries. Inspect actual dependency direction, including target-specific, optional and generated dependencies. A file-size limit does not establish separation of concerns.
5. Preserve supported external surfaces: APIs, protocol shapes, stored records, CLI exit codes and host behavior. Trace consumers through dynamic keys and macros as well as graph queries; capped search results are incomplete.
6. Express durable constraints as types, narrow APIs, dependency checks or tests where practical. Keep judgment and rationale in a concise decision record. Avoid introducing a layer or trait that merely mirrors private methods.
7. Exercise a caller and a meaningful failure case through the real adapter when persistence, host behavior or acknowledgments matter.

## Evidence

Show the rule's owner, one caller before and after, the consequence of a second independent change, the dependency check and a counterexample the chosen design prevents. Describe the scope of structural checks separately from the judgment that an interface hides the right decisions.

Record expensive-to-reverse choices using the repository's decision process. Ask only for a genuinely unresolved product or authority decision. Do not split a coherent protocol or state transition solely to meet an arbitrary line count.

## References

- [Design decisions](references/design-decisions.md): read-only reports and exact lifecycle evidence.
- [Source review](references/sources.md): dated architecture references.
- [Provenance](references/provenance.md): original skill and adaptation.
