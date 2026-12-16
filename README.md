# Agent harness

Instructions shared across coding agents.

## Usage

With Python 3.9 or later, run:

```sh
scripts/harness.py setup
```

Setup finds the coding agents on this machine and links each one to this repository, so a change here reaches every agent at its next session. Running it again is safe. The links record the repository's location, and moving the repository breaks them.

To set up an agent that setup didn't find, name it with `--agent`. To preview changes, add `--dry-run`. To undo setup, run `scripts/harness.py remove`. To see every option, add `--help`.
