#!/usr/bin/env python3
"""Initialize the single skill included in this repository template."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


TEMPLATE_NAME = "skill-template"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rename and personalize the starter Agent Skill."
    )
    parser.add_argument(
        "name",
        help="Skill name: lowercase letters, numbers, and single hyphens",
    )
    parser.add_argument(
        "--description",
        required=True,
        help="What the skill does and when an agent should use it",
    )
    return parser.parse_args()


def title_from_name(name: str) -> str:
    return " ".join(part.capitalize() for part in name.split("-"))


def skill_content(name: str, description: str) -> str:
    quoted_description = json.dumps(description, ensure_ascii=False)
    return f"""---
name: {name}
description: {quoted_description}
---

# {title_from_name(name)}

State the outcome this skill helps the agent produce.

## Workflow

1. State the first action the agent should take.
2. Describe the important decisions, checks, and constraints.
3. Define what the agent must verify before finishing.

## Resources

Reference only the resources this workflow actually needs. Use paths relative to this skill directory, for example:

- Read `references/example.md` for detailed domain guidance.
- Run `scripts/example.py` for a deterministic operation.
- Reuse files from `assets/` in generated output.

Delete this section when the skill has no bundled resources.
"""


def main() -> None:
    args = parse_args()
    name = args.name
    description = args.description.strip()

    if not NAME_PATTERN.fullmatch(name) or len(name) > 64:
        raise SystemExit(
            "error: name must be 1-64 characters using lowercase letters, "
            "numbers, and single hyphens"
        )
    if not description or len(description) > 1024 or "\n" in description:
        raise SystemExit(
            "error: description must be one non-empty line of at most 1024 characters"
        )

    repository = Path(__file__).resolve().parent.parent
    source = repository / "skills" / TEMPLATE_NAME
    destination = repository / "skills" / name

    if not source.is_dir():
        raise SystemExit(
            f"error: {source.relative_to(repository)} was not found; "
            "this template appears to be initialized already"
        )
    if destination.exists() and destination != source:
        raise SystemExit(
            f"error: {destination.relative_to(repository)} already exists"
        )

    skill_file = source / "SKILL.md"
    skill_file.write_text(skill_content(name, description), encoding="utf-8")

    if destination != source:
        source.rename(destination)

    relative_skill = destination.relative_to(repository) / "SKILL.md"
    print(f"Initialized {relative_skill}")
    print("Next: replace the starter workflow, then run ./scripts/validate.sh")


if __name__ == "__main__":
    main()
