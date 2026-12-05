---
name: web-design-engineering
description: "Design, build or review web interaction, product pages, demos and motion. Use for responsiveness, touch, accessibility, interruptible animation, reduced motion, truthful media and rendered desktop/phone verification."
---

# Web design engineering

Use the product's design system and verify the interaction in a rendered page.

## Establish the design context

Read current brand, component, accessibility and motion rules from the target repository or its adapter. Resolve the actual preview and check commands. Preserve approved assets and supported behavior.

Match the work to the changed behavior. For a static heading, confirm its intended meaning, inspect the diff and rendered layout, and honor existing gates. Reserve prototypes, new tests and specialist reviews for a consequential unresolved question; do not expand the task into a redesign.

Separate authentic recording, simulated input and illustration according to product policy. Make provenance available and avoid a composition that implies an unsupported outcome.

## Method

1. Name the user task and the design problem before changing appearance. Record the current rendered result.
2. Match motion to how often a person encounters the action. Repeated controls need immediate response; less frequent transitions can explain spatial relationships or state.
3. Use the existing timing and easing defaults with a reason for exceptions. Animate intended properties rather than every changed property. Keep interaction interruptible and avoid transitions that delay access to content.
4. Preserve touch and keyboard behavior. Restrict hover-only effects to devices that can hover, keep zoom available, use readable form controls and stable widths for changing numbers where useful.
5. Build complete reduced-motion and static states. Content and essential operations must remain understandable when animation or JavaScript is unavailable within the product's supported baseline.
6. Select cases that could break the affected interaction: long text, empty/single/extreme data, narrow phones, slow devices, rapid repeated input or interaction during transitions.
7. Compare meaningful prototypes when a design question is unresolved. Judge the task, not a screenshot's polish alone.
8. Review desktop and phone rendering, keyboard/focus behavior and relevant accessibility checks. Test on representative real hardware when making performance or device claims; label emulation accordingly.
9. Bind recordings and exported assets to their timing, provenance and decoded output checks. Inspect the published artifact when publication is authorized.

## Evidence

Report before/after/why, exact candidate, device and environment, checks actually performed and untested cases. Include task/accessibility, motion and performance evidence where relevant to the change. A lint or visual style score is not proof of usability or accessibility. Refresh affected evidence if the candidate changes, then stop optional checking when the remaining material risk is resolved.

## References

- [Interaction comparison](references/comparing-interactions.md) for a concrete review method.
- [Checkable motion](references/motion.md) for timing, frames, interruptions and media delivery.
- [Provenance](references/provenance.md) for origin and website methods.

Use product-storytelling for claims and usability-research for uncoached task evidence.
