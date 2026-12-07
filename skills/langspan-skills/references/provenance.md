# Entry skill provenance

Recorded 5 December 2026. This is an original entry workflow composed from LangSpan Skills' existing engineering, readiness and documentation methods. It adds host-native actions and bundles their relevant references so a single selected skill can be used without installing the collection.

## Methods and source ownership

The starting sources are the collection at [91d13bc2](https://github.com/Langspan/skills/tree/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e):

- [Engineering Brain](https://github.com/Langspan/skills/blob/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e/skills/engineering-brain/SKILL.md) supplies outcome recovery, proportional investigation, preserved authority and completion. Its compact methods are bundled here.
- [Multi-Agent Readiness](https://github.com/Langspan/skills/blob/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e/skills/multi-agent-readiness/SKILL.md) supplies the operating-mode rubric and optional LangSpan assessment.
- [Technical Documentation](https://github.com/Langspan/skills/blob/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e/skills/technical-documentation/SKILL.md) supplies reader-task, product-fact and verification practices.

The repository's resource-sync check keeps the shared references byte-identical to their canonical owners. The package's documentation procedure is a compact adaptation for this entry point. Original source attribution and qualifications remain in the [collection's source register](https://github.com/Langspan/skills/blob/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e/sources/README.md).

The Google-derived writing guidance is adapted and paraphrased from Google's developer documentation style guide and Technical Writing One under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its bundled attribution is retained in [Google-based style](google-style.md). No Google example code is bundled and no endorsement is implied.

## Project verification

The bundled [project verification method](runtime-verification.md) adapts Lauren Tan's pstack `create-verification-skill` and `maintain-verification-skill` from [backnotprop/pstack at bbbb41f4](https://github.com/backnotprop/pstack/tree/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76), inspected 6 December 2026. The method records the exact source files and portability changes. Its [MIT notice](pstack-license.txt) is included in this package. Extra agents, a new framework, recurring schedules and full-application passes are optional rather than prerequisites.

## Interface research

The host invocation syntax follows [Claude Code skills](https://code.claude.com/docs/en/skills) and [Codex skills](https://learn.chatgpt.com/docs/build-skills). Host capabilities and discovery can change; inspect the actual client when execution depends on them.

Entry commands and action routing were compared with [Matt Pocock's collection at f72828b1](https://github.com/mattpocock/skills/blob/f72828b1963140a33111a18bb3c4c64ebac305bc/README.md), [Impeccable at fd00b34e](https://github.com/pbakaus/impeccable/blob/fd00b34ef636a3b69b82e500b18370664dc9274e/README.md), and [gstack at 0386fa45](https://github.com/garrytan/gstack/blob/0386fa458d99078c37facd5acabe4090b5ce4b3f/README.md). Their command names, implementations and prose are not copied into this package. Popularity is a discovery signal, not evidence of efficacy.

The name `langspan-skills` stays distinct from the LangSpan tool's existing `langspan` coordination skill. Installing this collection does not install or activate that product.

## Evidence limits

Packaging and installer checks establish file integrity and placement. Fresh-context tasks establish only the observed behavior in those tasks. Neither establishes native-client invocation, enforcement, a causal productivity gain or freedom from regressions. Retain failed attempts and material counterevidence. Revisit the interface after an actual discovery or use failure rather than adding speculative modes.
