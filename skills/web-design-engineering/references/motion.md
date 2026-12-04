# Make motion reproducible and reviewable

## Specify the brief

State the user-visible purpose, timing, curve, travel, opacity, key states and interruption behavior. Replace vague adjectives with chosen values where a value affects the result. Use the target product's existing defaults; the LangSpan website's exact curves and dimensions are not universal rules.

## Use a coherent clock

For authored sequences, let one timing source drive picture, captions, cuts and exports. Prefer a seekable rendering function such as `renderAt(t)` that derives the frame from state and time rather than accumulating hidden frame history.

Distinguish a recorded session's actual event timing from authored pacing. Retain the transformation and source provenance. Seeking to the same time should give the same intended frame.

## Inspect moving output

- Compare representative seeks reached directly and through playback.
- Decode the actual export and inspect size, frame rate, duration and frame count.
- Compare unexpected freezes with declared holds; a detector can miss small localized changes, so inspect those pixels or events directly.
- For a periodic sequence, avoid a duplicated endpoint frame that stalls the loop seam.
- Test pause, resume, interruption and rapid input rather than reviewing still screenshots alone.
- Record which human or independent reviewer played it on which device; do not claim a phone review from emulation.

## Compose for the destination

Use an actual small-screen composition rather than shrinking a dense desktop scene. Define a readable minimum text size and inspect the resulting display size. Keep provenance labels intact and motion away from essential text.

## Deliver accessibly

Provide a complete static state and honor reduced-motion changes. Essential content and controls should not depend on playback. Apply the relevant accessibility requirement for automatically moving content, including pause/stop/hide when required.

Choose media formats and preload/loading behavior for the site's actual supported browsers and performance budget. Preserve captions, poster, dimensions and intentional lazy loading. Do not lazy-load the primary above-the-fold asset merely because lower content is lazy.

Historical origin: [core motion adaptation](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/web-design-engineering/references/motion.md), derived from the [website's motion standard](https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/.agents/skills/langspan-motion/SKILL.md). The website owns its brand and production defaults. This portable guidance claims no measured efficacy.
