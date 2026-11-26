#!/usr/bin/env python3
"""Print the brand context a skill needs.

Usage:
  brand_context.py --for <skill-name>   print the brand files listed in that skill's `reads:`
  brand_context.py --dir                print the active brand folder
  brand_context.py --status             list brand files with their age in days

Standard library only. Reads from the current working directory.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parents[2]

FILES = {
    "brand": "brand.yaml",
    "store-facts": "store-facts.md",
    "catalog": "catalog.md",
    "voice": "voice.md",
    "customers": "customers.md",
    "competitors": "competitors.md",
    "learnings": "learnings.md",
    "assets": "assets.md",
}

MAX_CHARS_PER_FILE = 12000
LEARNINGS_TAIL = 40  # learnings and assets are append-only; show the newest lines


def brand_dir(cwd: Path) -> Path | None:
    multi = cwd / "brands"
    active = multi / "active"
    if active.is_file():
        slug = active.read_text(encoding="utf-8").strip()
        if slug and (multi / slug).is_dir():
            return multi / slug
    single = cwd / "brand"
    if single.is_dir():
        return single
    return None


def skill_reads(skill: str) -> list[str]:
    skill_md = SKILLS_DIR / skill / "SKILL.md"
    if not skill_md.is_file():
        sys.exit(f"Unknown skill: {skill}")
    text = skill_md.read_text(encoding="utf-8")
    match = re.search(r"^\s*reads:\s*\[(.*?)\]", text, re.MULTILINE)
    if not match:
        return []
    return [t.strip() for t in match.group(1).split(",") if t.strip()]


def section(text: str, anchor: str) -> str:
    """Return the markdown section whose heading slug matches the anchor."""
    lines = text.splitlines()
    out, level = [], None
    for line in lines:
        heading = re.match(r"^(#+)\s+(.*)", line)
        if heading:
            slug = re.sub(r"[^a-z0-9]+", "-", heading.group(2).lower()).strip("-")
            if level is not None and len(heading.group(1)) <= level:
                break
            if slug == anchor:
                level = len(heading.group(1))
        if level is not None:
            out.append(line)
    return "\n".join(out) if out else text


def render(path: Path, token: str, anchor: str | None) -> str:
    text = path.read_text(encoding="utf-8")
    if anchor:
        text = section(text, anchor)
    if token in ("learnings", "assets"):
        text = "\n".join(text.splitlines()[-LEARNINGS_TAIL:])
    if len(text) > MAX_CHARS_PER_FILE:
        text = text[:MAX_CHARS_PER_FILE] + "\n[... truncated; read the file for the rest]"
    return text


def age_days(path: Path) -> int:
    modified = dt.datetime.fromtimestamp(path.stat().st_mtime)
    return (dt.datetime.now() - modified).days


def main() -> None:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--for", dest="skill")
    group.add_argument("--dir", action="store_true")
    group.add_argument("--status", action="store_true")
    args = parser.parse_args()

    cwd = Path.cwd()
    bdir = brand_dir(cwd)

    if args.dir:
        print(bdir if bdir else "")
        return

    if bdir is None:
        print("No brand folder. Working standalone; run /start-here to create one.")
        return

    if args.status:
        for token, name in FILES.items():
            path = bdir / name
            state = f"{age_days(path)} days old" if path.is_file() else "missing"
            print(f"{name:18} {state}")
        return

    print(f"# Brand context for {args.skill} (from {bdir})\n")
    missing = []
    for item in skill_reads(args.skill):
        token, _, anchor = item.partition("#")
        name = FILES.get(token)
        if not name:
            continue
        path = bdir / name
        if not path.is_file():
            missing.append(name)
            continue
        print(f"## {name}" + (f" (section: {anchor})" if anchor else ""))
        print(f"_{age_days(path)} days old_\n")
        print(render(path, token, anchor or None))
        print()
    if missing:
        print("Missing: " + ", ".join(missing) + ". Work without them and say so.")


if __name__ == "__main__":
    main()
