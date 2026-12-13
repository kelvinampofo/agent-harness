# Agent harness

Instructions and skills shared across my coding agents.

## Usage

Requires Python 3.9+. From the repository root:

```sh
scripts/harness.py setup
```

See `scripts/harness.py setup --help` for options.

## Approach

Trust in an agent's work comes from layers, from most to least dependable: codebase design, static analysis, verification, prose and human review. A rule belongs in the highest layer that can enforce it. This harness supplies instructions and skills for the prose layer, and scripts and tools for the layers above it.

## How it works

Setup links each agent's settings to this repository, so one edit here reaches every agent. Keep the repository in place.

- [Personal instructions](instructions/AGENTS.md) apply to every project.
- [Repository instructions](AGENTS.md) apply only to work on this harness.
- [Skills](skills) hold task-specific workflows in the [Agent Skills specification](https://agentskills.io/specification).

## Licence

MIT
