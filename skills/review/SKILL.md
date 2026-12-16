---
name: review
description: Use for code reviews, pull requests, regression checks on a diff and self-review of consequential changes to shared components or user flows. Identify actionable defects and decisions needing human judgement. Use explain for a walkthrough.
---

# Review

Apply risk-based review. Focus scrutiny where mistakes are hardest to detect or reverse.

## Approach

1. Establish the intended behaviour and comparison point. Read the diff alongside affected callers, contracts and tests. Distinguish existing problems from regressions.
2. Trace the highest-risk scenario through the change. Consider failures at boundaries such as cancellation, retries, concurrent writes or deployment with mixed versions.
3. Look for a concrete input or sequence that would break an invariant. Use proportionate-proof to check it. Inspect what the assertions actually rule out.
4. Check whether the design leaves future callers able to preserve the invariant. Flag maintenance concerns when you can describe a likely consequence.

## Delivery

Lead with findings in order of consequence. For each, cite the location, trigger and effect, then suggest the smallest correction or check. Separate confirmed defects from open questions and explain which decisions need the owner's judgement.

If you find no defects, say so and identify material gaps in coverage. For a review request, leave the code unchanged unless asked to fix it.
