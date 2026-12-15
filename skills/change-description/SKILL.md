---
name: change-description
description: Write or update a pull or merge request description that tells reviewers what changed, how it behaved before and why. Use when asked to write up a branch, open or update a PR or MR, trim its description, or derive a commit or squash message from it. Not for reviewing a PR's code or writing release notes. Use technical-writing for other prose and standalone commit messages.
---

# Change description

Write for a reviewer who already sees the diff, tests, CI, logs, commits, and forge UI. Use plain prose in the first person plural: one paragraph for a small fix, more for several causes or a measured claim.

## Gather

1. Read the diff against the PR or MR's target branch, or the default branch if it names none.
2. When updating, keep the current description's author edits, useful links, and required sections, and correct claims the diff has made stale.

## Write

1. Title the resulting behaviour, following the repository's title convention or else `<area>: <summary>`.
2. Put issue links first, such as `Fixes #123`, then any breaking change prefixed `Breaking:`.
3. Open with the new behaviour in the user's or caller's terms.
4. Then give the previous behaviour and a concrete reproduction: an input, command, or set of steps.
5. Explain the cause when the fix depends on it. Number separate causes.
6. Justify non-obvious choices with a linked specification, prior art, or reference implementation.
7. State costs, trade-offs, migration steps, and what the change leaves unaffected.
8. For performance claims, give a table with the tool, device, and run count. Include workloads that should stay unchanged, and make the headline figure match the table's range.
9. Show new API usage in a code block.

## Gotchas

- Leave out what the reviewer already sees: test lists, commands run, pass counts, changed files, and "Testing" sections.
- Include unseen evidence, such as benchmarks or manual checks on real devices, only when it supports a claim in the description.
- Check each claim against the diff or its evidence. Outside the description, send the author each question the diff cannot settle and each claim you could not verify, with the file and line where one applies and the constraint that prevented verification. Post them as line comments only when asked.

## Example

Title: `select: typeahead searches every option in a virtualised list`

```markdown
Fixes #412

Typeahead in a virtualised select now searches every option and scrolls the match into view. Typing `u` from the top of the country select reaches Uganda.

Previously, typeahead searched only the rendered options, about 30 at a time, so the same keystroke did nothing until the user scrolled near Uganda.

Keystrokes less than 500 ms apart form one query, so `net` reaches Netherlands. The [APG listbox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/) recommends matching characters typed in rapid succession but sets no interval, so we reuse our combobox's 500 ms.

Selects that load options on demand still search only the loaded options.
```

## Publish

Publish only when asked, using `gh` or `glab`. Report the URL and anything the command could not set, such as reviewers or labels.

## Commit or squash message

Follow the personal commit instructions, with the resulting behaviour as the subject, such as `Search every option in select typeahead`.
