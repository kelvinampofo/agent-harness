#!/usr/bin/env python3
"""Install instructions shared across coding agents."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
INSTRUCTIONS = ROOT / "instructions/AGENTS.md"


class Agent(NamedTuple):
    key: str
    name: str
    directory: str
    instruction_file: str
    skill_directory: str


class Link(NamedTuple):
    # a missing source marks an entry for removal
    source: Path | None
    destination: Path
    status: str
    kind: str = "skill"


def link_kind(source: Path) -> str:
    return "instructions" if source == INSTRUCTIONS else "skill"


AGENTS = (
    Agent(
        "claude",
        "Claude Code",
        ".claude",
        ".claude/CLAUDE.md",
        ".claude/skills",
    ),
    Agent("codex", "Codex", ".codex", ".codex/AGENTS.md", ".agents/skills"),
    Agent("pi", "Pi", ".pi", ".pi/agent/AGENTS.md", ".agents/skills"),
    Agent(
        "kiro",
        "Kiro",
        ".kiro",
        ".kiro/steering/AGENTS.md",
        ".kiro/skills",
    ),
)
AGENT_KEYS = [agent.key for agent in AGENTS]


def same_file(first: Path, second: Path) -> bool:
    # path comparison misses aliases on case-insensitive file systems
    try:
        return first.samefile(second)
    except OSError:
        return False


def display_path(path: Path) -> str:
    home = Path.home().resolve()
    if home in path.parents:
        return f"~/{path.relative_to(home)}"
    return str(path)


def instruction_links(destinations: Iterable[Path]) -> list[tuple[Path, Path]]:
    return [(INSTRUCTIONS, destination) for destination in destinations]


def skill_links(
    directories: Iterable[Path], skills: Iterable[Path]
) -> list[tuple[Path, Path]]:
    return [
        (skill, directory / skill.name)
        for directory in directories
        for skill in skills
    ]


def validate_links(links: list[tuple[Path, Path]]) -> list[tuple[Path, Path]]:
    validated = []
    seen = set()
    for source, destination in links:
        # resolve parent aliases without following the link being replaced
        destination = destination.expanduser().absolute()
        destination = destination.parent.resolve() / destination.name
        if destination in seen:
            if (source, destination) not in validated:
                raise ValueError(
                    f"Conflicting sources for destination: {destination}"
                )
            continue
        seen.add(destination)

        if (
            destination == ROOT
            or ROOT in destination.parents
            or destination in ROOT.parents
        ):
            raise ValueError(
                f"Destination overlaps the repository: {destination}"
            )
        if not source.exists():
            raise ValueError(f"Missing source: {source}")
        for parent in destination.parents:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"Parent is not a directory: {parent}")
        validated.append((source, destination))
    for destination in seen:
        if any(parent in seen for parent in destination.parents):
            raise ValueError(f"Overlapping destinations: {destination}")
    return validated


def require_no_override(links: list[tuple[Path, Path]]) -> None:
    # a non-empty override hides the installed file from the agent
    for _, destination in links:
        override = destination.with_name("AGENTS.override.md")
        if (
            destination.name == "AGENTS.md"
            and override.is_file()
            and override.read_text().strip()
        ):
            raise ValueError(f"Override takes precedence: {override}")


def link_status(source: Path, destination: Path) -> str:
    if destination.is_symlink() and same_file(destination, source):
        return "current"
    if destination.exists() or destination.is_symlink():
        return "foreign"
    return "missing"


def plan_installs(links: list[tuple[Path, Path]]) -> list[Link]:
    return [
        Link(
            source,
            destination,
            link_status(source, destination),
            link_kind(source),
        )
        for source, destination in links
    ]


def plan_removals(links: list[tuple[Path, Path]]) -> list[Link]:
    # entries the harness did not link are reported and left in place
    plan = [
        Link(
            None,
            destination,
            link_status(source, destination),
            link_kind(source),
        )
        for source, destination in links
    ]
    return [link for link in plan if link.status != "missing"]


def plan_orphans(
    directories: Iterable[Path], skills: Iterable[Path], plan: list[Link]
) -> list[Link]:
    orphans = []
    seen = {link.destination for link in plan}
    for directory in directories:
        directory = directory.expanduser().resolve()
        if not directory.is_dir():
            continue

        for entry in sorted(directory.iterdir()):
            # earlier versions kept replaced entries under this suffix
            if (
                not entry.is_symlink()
                or entry in seen
                or entry.name.endswith(".pre-harness")
            ):
                continue

            target = Path(os.path.normpath(entry.parent / os.readlink(entry)))
            if same_file(target.parent, ROOT / "skills") and not any(
                same_file(target, skill) for skill in skills
            ):
                orphans.append(Link(None, entry, "orphaned"))
                seen.add(entry)
    return orphans


def require_replaceable(plan: list[Link]) -> None:
    for link in plan:
        if link.source is not None and link.status == "foreign":
            raise ValueError(
                f"Existing file: {link.destination}. Move it and rerun"
            )


def is_removable(link: Link) -> bool:
    return link.source is None and link.status in ("current", "orphaned")


def preview_link(link: Link) -> str:
    if is_removable(link):
        return "would remove"
    if link.source is None or link.status in ("current", "foreign"):
        return link.status
    return "would create"


def apply_link(link: Link) -> str:
    if is_removable(link):
        link.destination.unlink()
        return "removed"
    if link.source is None or link.status == "current":
        return link.status

    link.destination.parent.mkdir(parents=True, exist_ok=True)
    link.destination.symlink_to(link.source)
    return "created"


def destination_owners(home: Path) -> dict[Path, list[Agent]]:
    owners: dict[Path, list[Agent]] = {}
    for agent in AGENTS:
        directories = {
            (home / agent.skill_directory).resolve(),
            (home / agent.instruction_file).parent.resolve(),
        }
        for directory in directories:
            owners.setdefault(directory, []).append(agent)
    return owners


def process_plan(
    home: Path, plan: list[Link], act: Callable[[Link], str]
) -> None:
    owners = destination_owners(home)
    links_by_owner: dict[str, list[Link]] = {}
    for link in plan:
        label = ", ".join(
            agent.name for agent in owners.get(link.destination.parent, [])
        ) or str(link.destination.parent)
        links_by_owner.setdefault(label, []).append(link)

    for label, links in links_by_owner.items():
        print(f"\n{label}")
        for link in links:
            status = act(link)
            print(
                f"  {link.kind:12}  {status:12}  {display_path(link.destination)}"
            )


def select_agents(args: argparse.Namespace, home: Path) -> list[Agent]:
    if args.agent:
        return [agent for agent in AGENTS if agent.key in args.agent]
    if args.command == "setup":
        found = [
            agent for agent in AGENTS if (home / agent.directory).is_dir()
        ]
        if not found:
            raise ValueError("No coding agent found. Choose one with --agent")
        return found
    # remove covers agents that are no longer installed
    return list(AGENTS)


def destinations(
    args: argparse.Namespace, home: Path
) -> tuple[list[Path], list[Path]]:
    # explicit destinations bypass agent discovery
    if args.instructions or args.skills:
        return args.instructions or [], args.skills or []
    agents = select_agents(args, home)
    instructions = [home / agent.instruction_file for agent in agents]
    directories = list(
        dict.fromkeys(home / agent.skill_directory for agent in agents)
    )
    if args.command == "remove":
        # keep skills shared with an agent that still has the harness
        retained = {
            (home / agent.skill_directory).resolve()
            for agent in AGENTS
            if agent not in agents
            and link_status(INSTRUCTIONS, home / agent.instruction_file)
            == "current"
        }
        directories = [
            directory
            for directory in directories
            if directory.resolve() not in retained
        ]
    return instructions, directories


def plan_links(
    args: argparse.Namespace,
    skills: dict[str, Path],
    instructions: list[Path],
    directories: list[Path],
) -> list[Link]:
    selection = args.skill
    if selection:
        requested = [skills[name] for name in selection]
        links = skill_links(directories, requested)
    else:
        links = instruction_links(instructions) + skill_links(
            directories, skills.values()
        )
    links = validate_links(links)
    if args.command == "setup":
        require_no_override(links)
    if args.command == "remove":
        plan = plan_removals(links)
    else:
        plan = plan_installs(links)
    if not selection:
        plan += plan_orphans(directories, skills.values(), plan)
    return plan


def run_change(args: argparse.Namespace, skills: dict[str, Path]) -> int:
    home = args.home.expanduser().resolve()
    instructions, directories = destinations(args, home)
    plan = plan_links(args, skills, instructions, directories)
    if not plan:
        print("Nothing to remove.")
        return 0

    if args.dry_run:
        process_plan(home, plan, preview_link)
        print("\nDry run. No files changed.")
        if args.command == "setup" and any(
            link.source and link.status == "foreign" for link in plan
        ):
            print("Move foreign files, which setup did not create, first.")
    else:
        if args.command == "setup":
            require_replaceable(plan)
        process_plan(home, plan, apply_link)
        print("\nStart a new agent session for the change to take effect.")
    return 0


def build_parser(skills: dict[str, Path]) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)

    targets = argparse.ArgumentParser(add_help=False)
    targets.add_argument(
        "--agent",
        action="append",
        choices=AGENT_KEYS,
        default=[],
        metavar="AGENT",
        help=f"use only AGENT: {', '.join(AGENT_KEYS[:-1])} or {AGENT_KEYS[-1]}",
    )
    targets.add_argument(
        "--home",
        type=Path,
        default=Path.home(),
        help="root for default destinations",
    )
    targets.add_argument(
        "--instructions",
        type=Path,
        action="append",
        metavar="PATH",
        help="instruction file destination",
    )
    targets.add_argument(
        "--skills",
        type=Path,
        action="append",
        metavar="PATH",
        help="skill directory destination",
    )

    targets.add_argument(
        "--skill",
        action="append",
        choices=skills,
        default=[],
        metavar="NAME",
        help="operate only on the named skill",
    )
    targets.add_argument(
        "--dry-run",
        action="store_true",
        help="report what would change without changing anything",
    )

    width = max(len(agent.instruction_file) for agent in AGENTS)
    defaults = "\n".join(
        f"  {agent.key:6}  ~/{agent.instruction_file:{width}}  "
        f"~/{agent.skill_directory}"
        for agent in AGENTS
    )
    destinations_help = f"""Default destinations:
{defaults}

--home moves the defaults under another directory. --instructions and
--skills replace them. Pass the same options to every command. Repeat
--agent, --skill, --instructions or --skills to give more than one.
"""

    commands.add_parser(
        "setup",
        parents=[targets],
        help="link the harness into agents",
        description="""Symlink this repository's instructions into the coding agents found on
this machine, or into the agents named with --agent.

Examples:
  scripts/harness.py setup                         Install the harness
  scripts/harness.py setup --dry-run               Preview changes
  scripts/harness.py setup --agent kiro            Install into Kiro only
  scripts/harness.py setup --skill explain         Install one skill
  scripts/harness.py setup --skills ~/work/skills  Add skills to a directory
""",
        allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=destinations_help,
    )
    commands.add_parser(
        "remove",
        parents=[targets],
        help="unlink the harness from agents",
        description="""Remove the harness's links from every agent it knows, or from the agents
named with --agent. Only links into this repository are removed. Skills in a
directory shared with an agent that keeps the harness stay in place.

Examples:
  scripts/harness.py remove                  Remove the harness
  scripts/harness.py remove --skill explain  Remove one skill
""",
        allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=destinations_help,
    )
    return parser


def main() -> int:
    skills = {
        path.parent.name: path.parent
        for path in sorted((ROOT / "skills").glob("*/SKILL.md"))
    }
    parser = build_parser(skills)
    args = parser.parse_args()
    if args.agent and (args.instructions or args.skills):
        parser.error(
            "--agent cannot be combined with --instructions or --skills"
        )
    if args.instructions and args.skill:
        parser.error("--instructions cannot be combined with --skill")
    return run_change(args, skills)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError) as error:
        print(
            f"error: {error}\nFix the error and rerun. Completed links are kept.",
            file=sys.stderr,
        )
        sys.exit(3)
    except KeyboardInterrupt:
        print("\nCancelled. Rerun to finish.", file=sys.stderr)
        sys.exit(130)
