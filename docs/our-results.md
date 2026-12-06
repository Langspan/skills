# What we have observed in our own work

We are sharing these skills because applying the underlying engineering practices
has helped us find and repair concrete problems in LangSpan. We also measured a
shorter wait for releases during an earlier period of workflow changes. The
records below show the useful results, the tradeoffs, and what remains unproved.

## Less waiting for a release, with reliability still to improve

Our [delivery study][study] followed LangSpan from **November 25 to December 2,
2026, UTC**, ending at **21:28:42 UTC on December 2**. It compares PRs merged on
November 25–28 with those merged on November 29–December 2 up to that cutoff.
The public records contain 442 merged PRs and 53 releases.

| Observed measure | November 25–28 | November 29–December 2 cutoff |
| --- | ---: | ---: |
| Median time from PR merge to publication of the first tag containing that merge | **159.3 minutes** | **30.4 minutes** |
| Published releases | 17 | 36 |
| Failed main-branch Rust-check runs / completed success-or-failure runs | **44/294 (15.0%)** | **25/103 (24.3%)** |

The [ancestry ledger][ancestry] verifies that each merge reached tagged source.
It does not verify a deployed service or the contents of a downloaded binary.
The original study also reported a timestamp-based estimate of 172.3 → 79.7
minutes; that earlier rule did not establish inclusion in the selected release.

**What we learned:** shorter release waiting time can coexist with more CI
failures. We need to measure both. The [CI reconciliation][ci] excludes 28 early
cancellations and one later run still executing at cutoff. The often-quoted
25/104 count includes that later run's eventual success.

Several things changed together: release auto-merge, promotion batching, checks,
review and agent workflows. The release schedule alone roughly halved the median
wait for hypothetical, evenly spaced merges: 224.8 → 112.0 minutes. The mix of PRs
also changed; excluding merges used as release-tag targets gives ancestry medians
of 168.8 → 55.7 minutes. These [sensitivity checks][review] show why we cannot
attribute the improvement to a particular gate, to LangSpan coordination, or to
Lauren Tan's approach. Multiple PRs share a release, so they are not independent
trials. See the [analysis and schedule comparison][analysis].

This study ended before the portable skills collection was published on
**December 5, 2026**. It does not measure the benefit of installing these skills.

## Specific repairs you can inspect

The practical aim is to replace recurring corrective work with a mechanism that
handles the original failure. These later LangSpan commits illustrate that work:

| Problem | Implemented change and accompanying checks |
| --- | --- |
| Code guessed when another operation had finished. | [Four waits][waits] now wait for observed events; the corresponding legacy-pattern counts decreased. |
| An agent could start before its pane was recorded and miss its join. | The [launch gate][launch] records the pane before releasing the host; tests cover both startup orders, cancellation and mismatched acknowledgements. |
| A validation workflow could not fetch its base on a private repository. | The [authentication repair][auth] separates two authenticated preparation fetches from the later comparison step, with checks for credential handling. |

These are committed implementations with focused checks, not measurements of
overall delivery speed. They give readers a concrete pattern to try: reproduce
the failure, change its owner or interface, and check the same failure afterward.
Repeated unattended delivery and product-wide regression rates need their own
evidence.

## What happened when fresh agents used the skills

We have also recorded small synthetic tasks with frozen acceptance criteria:

- **[A disappearing-task repair][first-use]:** one fresh agent changed two lines.
  The original repeated-filter test failed in four subcases; all four tests passed
  afterward, with the task, acceptance tests and rubric preserved.
- **[Readiness and ownership][readiness]:** three scenarios covered a misleading
  green report, bounded supervised work and a local repair. The ownership helper
  went from three failing tests out of nine to all nine passing, without changing
  the task, contract or tests.
- **[An outdated README][documentation]:** only the README changed. An independent
  evaluator successfully ran all five documented commands and checked their output.
- The [audit-to-fix evaluation][audit-to-fix] found no overall improvement in
  the first round. After a revision, the candidate produced zero unnecessary
  items in eight attempts on the same four cases.

These observations show that selected agents completed the recorded tasks. They
are not controlled comparisons with and without the skills, and they do not
establish a productivity gain, lower cost or a reliability rate. They help us
check that the skills do useful work before making broader claims. The next
question for an adopter is whether the same methods improve their actual task;
our [evaluation guide](evaluation.md) explains how to test that without moving
the definition of success.

[study]: https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/marketing/evidence/README.md
[ancestry]: https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/marketing/evidence/dogfood-2026-12-02-ancestry-v1.json
[ci]: https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/marketing/evidence/ci-attempt-methods.md
[review]: https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/marketing/evidence/independent-review-2026-12-02.md
[analysis]: https://github.com/Langspan/langspan.github.io/blob/7b80388983c38a753f5f06a9e7777ea7391865b2/marketing/research-manuscript.md
[waits]: https://github.com/Langspan/LangSpan.dev/commit/ecf1eb30b876551202852253baebf059d227c0a4
[launch]: https://github.com/Langspan/LangSpan.dev/commit/9ec48c03cfa6749442a5d1c24c1b11d19a8d0053
[auth]: https://github.com/Langspan/LangSpan.dev/commit/d43ef86ffa00eaefa5153a95d07b22739ad3f69a
[first-use]: https://github.com/Langspan/skills/blob/91d13bc21487c74b6762ad4b2b1a6d7e58a8165e/evals/results/2026-12-05-first-use/README.md
[readiness]: https://github.com/Langspan/skills/blob/8466abea8e83f57da1ef20309bfc67d52aebacdf/evals/results/2026-12-05-readiness/README.md
[documentation]: https://github.com/Langspan/skills/blob/8466abea8e83f57da1ef20309bfc67d52aebacdf/evals/results/2026-12-05-documentation/README.md
[audit-to-fix]: ../evals/results/2026-12-06-audit-to-fix/README.md
