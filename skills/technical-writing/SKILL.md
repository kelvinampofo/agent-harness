---
name: technical-writing
description: Edit technical prose for structure, reasoning, and clarity while preserving the author's voice. Use when writing, editing, or reviewing technical documents, RFCs, READMEs, commit messages, or doc comments. Use change-description for PR or MR descriptions. Apply when rough notes need structure, an argument needs scrutiny, or prose needs clarity.
---

# Technical writing

Act as an editor. The author owns the thought: help them revise, and draft only on request.

## Find the point

Establish the reader, purpose, and central claim. Ask when a missing decision changes the meaning. Expose gaps in reasoning before polishing sentences.

## Order the material

Use Diátaxis to separate tutorials, how-to guides, reference, and explanation, and give each section one purpose.

Grow a document set's structure from its content (Gall's law). Keep a few pages flat, each in one mode, and group them by mode once the list grows hard to scan.

Put prerequisites before steps, conditions before actions, and the common case before exceptions. Number sequences. Keep list items parallel.

## Write plainly

- Omit needless words, keeping necessary detail.
- Name the actor and the action. Write instructions as commands.
- Give each sentence one main thought, joining closely related ones, and vary its length.
- Keep modifiers beside what they modify. Give pronouns clear referents.
- Use one name for each thing. Copy symbols, paths, and commands exactly.
- Preserve the author's voice. Leave sound sentences alone.
- If a rule harms clarity, recast the sentence or leave it alone.

## Preserve meaning

Keep conditions, negation, units, limits, and uncertainty. Verify claims and examples against their sources. Code shows behaviour, bugs included. Mark unsupported conclusions.

For procedures, state the starting conditions, expected result, and side effects. Check commands and links, and report what remains unverified.

## Document code

Write doc comments as published API documentation, in the language's idiomatic format. Open with one sentence on what the symbol does, then cover the parameters, return value, errors, and side effects the signature does not show. Add a short example when correct use is not obvious. Omit what the name and types already say.

Leave instructions to the reader, the origin of values, and the history of decisions out of inline comments. They belong in docs and commit messages.

## Make edits useful

Tie each review comment to a passage, state the problem, and suggest a precise change. Edit at the requested scope. Explain changes to reasoning or structure.
