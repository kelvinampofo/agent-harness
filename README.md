# Agent harness

Instructions shared across coding agents.

## Usage

With Python 3.9 or later, run:

```sh
scripts/harness.py setup
```

Setup finds the coding agents on this machine and links each one to this repository, so a change here reaches every agent at its next session. Running it again is safe. The links record the repository's location, and moving the repository breaks them.

To set up an agent that setup didn't find, name it with `--agent`. To preview changes, add `--dry-run`. To undo setup, run `scripts/harness.py remove`. To see every option, add `--help`.

## Approach

Trust in an agent's work comes from layers, from most to least dependable: codebase design, static analysis, verification, prose and human review. A rule belongs in the highest layer that can enforce it. This harness supplies instructions and skills for the prose layer, and scripts and tools for the layers above it.
