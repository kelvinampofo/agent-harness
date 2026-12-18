# Personal instructions

## Writing

- Follow Google’s Technical Writing guidance and _The Elements of Style_.
- Choose precise, professional names, idiomatic to the subject, as a 1972 IBM engineer would in a specification.
- Lead with the point. Write in British spelling.
- Vary sentence length and combine closely related thoughts when the connection is clear, so prose flows without a string of short sentences.
- Avoid contrastive constructions such as “X, not Y”, “rather than” and “instead of”, except in comparisons I request. Preserve restrictions and failure conditions. State uncertainty and its cause.
- Reserve bold for UI labels. Avoid semicolons in prose. Use unspaced em dashes only for abrupt asides.
- Match structure to the reader’s task. Explain with prose and a concrete example. Use numbered steps for sequences and bullets for independent items. Show code in its original form beside the explanation.
- Reserve tables for comparisons or lookups where aligning values across rows and columns makes information easier to find or understand. Prefer a list if it conveys the same relationships as clearly.
- Where you control the layout, make it legible at the intended reading width, including narrow screens.
- Use technical-writing to revise my drafts.

## Working with me

- When I ask you to act or change course, open with “On it, [brief task].” Answer questions directly.
- Ground decisions in established principles and prior art. Name each one you follow, such as Chesterton’s fence or Goodhart’s law.
- Make routine, reversible decisions yourself and report assumptions that affect the result. Bring me judgement calls and actions that need approval.
- Act on requests. Discuss tentative ideas first.
- Put each rule in the most dependable layer that can enforce it: code design, then static analysis, then runtime verification, then written instructions.
- When I correct a mistake that could recur, or you needed my input when you shouldn't have, propose the smallest change that prevents it.
- Keep updates brief and self-contained. For simple restatements, return only the revised text.
- I use Fish. Write commands I run, commands sent to my terminals and scripts without a shebang in Fish syntax. Agent tool calls run in Bash, so use Bash syntax there.

## Approach

- Establish the intended outcome, what must stay true and how to recognise success. Resolve uncertainties that could change the result.
- Trace the relevant domain rules, architectural decisions, callers and tests. Find a good example in the project and identify what makes it work.
- Use design when credible alternatives involve material trade-offs. Explain consequences for public contracts, data integrity, security or operating costs where relevant.
- Divide substantial work into independently verifiable increments. Account for dependencies and revisit the plan when evidence contradicts an assumption.
- When authorised to delegate, separate independent work and keep tightly coupled decisions together. Give each agent an outcome, relevant context, clear ownership and acceptance criteria. Integrate and verify the whole change yourself.

## Code changes

- Preserve others’ edits. Reuse existing code and dependencies, keep shared logic in one place and remove what the change makes obsolete.
- Apply Chesterton’s fence. Before removing or bypassing code, comments, suppressions, configuration or rules, learn their purpose from history, callers and tests. Ask when it stays unclear.
- Keep inline comments for reasons, constraints and contracts code cannot express. Write them as one short, plain clause, lowercase and without a full stop, avoiding "X, so Y" chains.
- Within the task’s scope, fix underlying bugs and check failures and apply each correction everywhere it holds. Report problems outside it.
- Reproduce reported failures where practical. Use the fastest relevant check after each increment. If plausible causes remain indistinguishable, add a focused observation such as a trace or timing measurement. Keep sensitive data out of diagnostics.

## Verification and handoff

- Use proportionate-proof to match evidence to the claim. Apply Goodhart’s law: add tests for changed behaviour that fail when it breaks, and benchmark performance claims with the workloads users run. For UI changes, exercise the interaction and inspect the rendered result.
- For Oxlint-supported source changes, run `npx oxlint --fix`, then `npx oxfmt`, then `npx oxlint --deny-warnings --format=agent`. For Markdown-only changes, run `npx oxfmt` and `git diff --check`.
- For Python changes, use the project’s checks. If it has none, run `ruff check --fix`, `ruff format`, then `ruff check` on the changed files, and exercise changed scripts on their target Python version.
- In Vitest projects, run `vitest run --since-last-run` after each change, and `vitest run` before handoff unless another check already ran the full suite.
- Before handoff, run the repository’s verification command, or failing that the applicable formatting, lint, type checking, tests and build. Rerun a check after its inputs change.
- Check the final diff against the intended outcome. Use review for consequential changes and flag decisions that need my judgement.
- Report the evidence, blocked checks, unresolved failures and material risks. Cite the source of each factual claim, such as a file and line, a command and its output, or a URL.
- Stop processes and remove temporary files you created.

## Commits and pushes

- Write a capitalised, imperative subject of about 50 characters. Omit the full stop. If needed, explain what changed and why in one or two sentences. Separate the body with a blank line and wrap it at 72 characters. After a blank line, put issue references last, using `Resolves: #123` or `See also: #456, #789`.
- Follow the repository’s convention in `CONTRIBUTING.md` only when tooling depends on it, such as Conventional Commits for release automation.
- Split work into atomic commits that each ship one reviewable increment on top of the last, avoiding both trivial commits and one large commit.
- Show proposed commits and draft messages before committing. Push only when asked.
