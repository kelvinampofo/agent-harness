---
name: explain
description: Explain code, diffs, or PRs in Markdown with background, intuition, and a walkthrough. Use when asked to explain, walk through, catch up on, or understand code. Not for code review.
---

# Explain

Explain inspected code or changes in one Markdown document, following the user's personal writing instructions.

## Scope

Explain the named code. Otherwise explain uncommitted changes, then commits on the current branch missing from the default branch. If there are none, ask for scope.

Read the diff, callers, implementations, and tests the explanation needs. For unchanged code, trace the entry point and main data flow. Say which claims come from tests, which you confirmed by running code, and which you inferred, and say when you did not run the code.

## Sections

### Background

Explain the system and problem briefly.

### Intuition

Explain the core idea with an example traced through the code. Label invented values and assumptions. Omit unhelpful toy data. Add a diagram when useful.

### Code

Group changes by purpose, or unchanged code by responsibility or execution order. Show the important code beside the explanation, with focused excerpts for current behaviour and short diffs for changes. Explain effects and constraints. Source links supplement code excerpts.

## Format

- Use one `#` title and consecutive heading levels. Add a table of contents only to long documents.
- Use language-labelled code fences.
- Link to source files. Directory links may not open in Markdown viewers.
- In saved Markdown, make local paths relative to the document's final location, because VS Code may read absolute paths such as `/Users/...` as workspace-relative. Resolve each target from the saved document's directory and verify that it is a file.
- In chat, follow the host's file-link format. Keep chat-only absolute paths and `path:line` syntax out of saved Markdown.
- End the relevant paragraph with further-reading links to specific official API references or Wikipedia articles. Verify them, and omit generic or redundant resources.

## Inline diffs

When explaining changes, show the relevant before and after in short `diff` blocks with enough context to follow, and explain the effect beside each.

For example, a simplified control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

Mark each diff as a real patch or simplified pseudocode, keeping real names and order. Show complete code when it is mostly new, needed for context, or meant for copying.

## Diagrams

Use `mermaid` for relationships, data flow, and sequences, preferring `flowchart LR` for component communication. Name nodes clearly, label edges with actions, data, or protocols, and use bidirectional arrows only for two-way communication.

Keep labels short, split crowded diagrams, and inspect rendering where possible.

Explain key relationships, match diagrams to the code, and mark proposed changes apart from existing behaviour.

## Save and deliver

Check claims, names, links, execution order, and examples against the code, including relevant branches and defaults. Keep small explanations brief.

Save outside the repository under `/Users/kelvinampofo/Developer/explanations/`, creating it if needed, with today's date as the filename prefix, such as `2026-01-12-interaction-design.md`. Format only that file.

Open it in a new VS Code window with `code --new-window <file>`, because plain `code <file>` reuses the last active window. Report formatting or opening failures and link the file.
