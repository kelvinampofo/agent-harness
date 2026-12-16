---
name: design
description: Use when choosing a software architecture, comparing implementation options or planning a change with competing constraints. Recommend a direction and a way to verify it. Skip routine edits with a settled approach.
---

# Design

Start with the decision that matters. Keep the discussion as short as the decision allows.

## Understand the problem

1. Trace a representative case from the user's action to the result. Identify who depends on the current behaviour and where the system enforces it.
2. Separate requirements from assumptions. Turn the desired qualities into observable criteria before comparing options.
3. Look for a precedent that handles the same constraints. Check where the analogy breaks down.

## Choose a direction

1. Consider credible alternatives, including keeping the current design when it meets the need. Compare them against the same criteria, including failure recovery, maintenance and the cost of changing course.
2. Identify the uncertainty most likely to reverse the decision. Resolve it with the smallest useful experiment or explain why it remains open.
3. Recommend an option and explain what it costs. Surface any choice that depends on the user's priorities.
4. Sequence the work so each increment has an observable result. For risky transitions, explain how to detect failure and recover.
