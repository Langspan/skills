# Source and adaptation

Adapted for this portable collection on 4 December 2026 from the LangSpan authors' [engineering-review skill](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/engineering-review/SKILL.md), pinned to `9927ef9d7926189b4247cee6b4305367f3e82cea`.

Copyright 2026 the LangSpan authors. The original repository is licensed under [Apache-2.0](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/LICENSE), with its [NOTICE](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/NOTICE). Retain applicable attribution when redistributing.

This adaptation preserves the workflow and independently checkable acceptance, replaces project-specific commands and relative documentation dependencies with target-repository discovery, and narrows absolute wording where it described a local preference or host configuration. Historical LangSpan examples remain labeled references. No plugin, runtime, permission change or mandatory external service is installed by this skill.

The original [knowledge catalog](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/engineering/catalog.md), [definitions](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/engineering-standard.md) and [source decisions](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/engineering/sources.md) provide the fuller rationale. The current body supplies the operative procedure without requiring those pages to execute it.

## Project verification adaptation

The [project verification method](runtime-verification.md) and its procedure scaffold additionally adapt Lauren Tan's pstack `create-verification-skill` and `maintain-verification-skill`, inspected at [backnotprop/pstack bbbb41f4](https://github.com/backnotprop/pstack/tree/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76) on 6 December 2026. The method names the exact source files and changes. The [original MIT notice](pstack-license.txt) is retained in this installable package.

## Evidence status

This is adapted guidance, not a demonstrated productivity gain. Structural validation or a routing case does not establish behavioral or outcome improvement. Evaluate it against representative tasks and an independent acceptance boundary before making an efficacy claim. Historical study outcomes apply only to their recorded task, host and budget.

## Retained third-party attribution

The upstream source records adapted methods from [Matt Pocock’s skills](https://github.com/mattpocock/skills), including diagnosis, decomposition, review, decision clarification and agent-writing guidance. The relevant original permission notice is retained below; this collection modifies the methods for portability and proportionality.

```text
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
