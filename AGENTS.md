# Repository instructions

- Follow [personal instructions](instructions/AGENTS.md). Setup installs only that file for other projects.
- Base changes on real workflows or observed failures. Read only what the task needs.
- Capture recurring specialist workflows in skills. For a reported agent failure, keep the smallest reproducible task, expected behaviour and observed failure with the affected skill or instructions. Replay it under comparable conditions and check a nearby case where the rule should stay inactive.
- For commands and installation, run `scripts/harness.py --help` and each command's `--help`.
- For skill descriptions and scripts, read [description guidance](https://agentskills.io/skill-creation/optimizing-descriptions.md) and [script guidance](https://agentskills.io/skill-creation/using-scripts.md).
- Keep repository rules here, personal conventions in `instructions/AGENTS.md`, the overview in [README](README.md), and command usage in `--help`. Document each once.
- Keep skills in `skills/<name>/SKILL.md`, matching frontmatter names to directories and following the [specification](https://agentskills.io/specification.md).
- Add scripts or tools only for checks that apply across all my software, keeping skill-specific ones and references with their skill and shared ones in `scripts/`.
- Check referenced paths and tools. Run changed scripts, including error paths. Report checks and limitations.
- Correct documentation made inaccurate by workflow changes. Add documentation only when requested or needed to use the change.
