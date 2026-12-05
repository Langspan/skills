# Verify behavior through the product

Read a current feature map if the project has one. Otherwise map only the affected journey: the user's words, goal, actual entry point, prerequisites, states, effects, failures, cancellation, accessibility and the checks that can observe them. Use the [feature-map template](../assets/feature-map.json) when that structure helps; a short task and observation can suffice for a small change. Mark planned or unavailable features explicitly.

Run the actual interface in an environment that supports it. A CLI needs exit status and output, a TUI needs a real terminal including restoration and interruption, and a web journey needs rendered interactions. Exercise the successful path and the risk-bearing adverse paths. Identify the authoritative effect behind an optimistic or simulated display.

Use deterministic reusable commands for fragile repeated setup. Keep setup, action and observation distinct. Read a test failure or screenshot as evidence about the observed state; do not convert it into a story that fills missing steps. A video can show a workflow but cannot by itself prove durable storage, permission enforcement or cross-process behavior.

Bind recordings, screenshots, state diagrams and logs to the candidate, environment and action sequence. Distinguish recorded interaction, replay and illustration. Check the intended user goal, keyboard access and reduced-motion behavior where relevant. If the environment cannot exercise the required interface, report that gap and preserve useful narrower checks.

For a stateful journey, draw states from the user's perspective and identify the domain transition that makes each claim true. Use property tests or model checking when consequential combinations of retries, interruption, reordering or missing evidence remain untested by cheaper checks. Report the model's assumptions and bounds separately from implementation tests. Follow a fix with the failed case and newly affected boundary; avoid repeating unrelated journeys after their material risk is resolved.

This method synthesizes the user-supplied [Lauren Tan talk](https://www.youtube.com/watch?v=O_zcc6Xl12g), 09:40–13:17, and existing LangSpan verification practice. It does not establish that a recording or model eliminates human judgment.
