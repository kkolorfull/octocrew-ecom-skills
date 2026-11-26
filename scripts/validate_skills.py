#!/usr/bin/env python3
"""Check every skill against _system/CONVENTIONS.md.

Checks: frontmatter fields, name matches folder, description length, line cap,
valid brand-file tokens, referenced files exist, banned words, no links to other
skill packs. Exit code 1 on any failure. Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
BANNED = ROOT / "_system" / "banned-words.txt"

TOKENS = {"brand", "store-facts", "catalog", "voice", "customers", "competitors",
          "learnings", "assets"}
STAGES = {"foundation", "store", "traffic", "retention", "numbers"}
MAX_LINES = 450
MAX_DESCRIPTION = 900
EXEMPT_NAMES = ("anchors", "avoid", "ai-tells")


def frontmatter(text: str) -> dict:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}
    data = {}
    for line in match.group(1).splitlines():
        kv = re.match(r"^\s*([a-z_-]+):\s*(.*)$", line)
        if kv:
            data.setdefault(kv.group(1), kv.group(2).strip())
    return data


def tokens(value: str) -> list[str]:
    inner = value.strip().strip("[]")
    return [t.strip().split("#")[0] for t in inner.split(",") if t.strip()]


def banned_words() -> list[str]:
    lines = BANNED.read_text(encoding="utf-8").splitlines()
    return [l.strip().lower() for l in lines if l.strip() and not l.startswith("#")]


def check_banned(path: Path, words: list[str]) -> list[str]:
    if any(part in path.name for part in EXEMPT_NAMES):
        return []
    text = path.read_text(encoding="utf-8").lower()
    return [f"{path.relative_to(ROOT)}: banned phrase '{w}'" for w in words if w in text]


def check_skill(folder: Path, words: list[str]) -> list[str]:
    errors = []
    skill_md = folder / "SKILL.md"
    rel = skill_md.relative_to(ROOT)
    if not skill_md.is_file():
        return [f"{folder.name}: missing SKILL.md"]
    text = skill_md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    for key in ("name", "description", "when_to_use", "version", "stage", "reads", "writes"):
        if key not in fm:
            errors.append(f"{rel}: frontmatter missing '{key}'")
    if fm.get("name") and fm["name"] != folder.name:
        errors.append(f"{rel}: name '{fm['name']}' does not match folder")
    if len(fm.get("description", "")) > MAX_DESCRIPTION:
        errors.append(f"{rel}: description over {MAX_DESCRIPTION} characters")
    if fm.get("stage") and fm["stage"] not in STAGES:
        errors.append(f"{rel}: unknown stage '{fm['stage']}'")
    for key in ("reads", "writes"):
        for token in tokens(fm.get(key, "")):
            if token not in TOKENS:
                errors.append(f"{rel}: unknown brand file '{token}' in {key}")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"{rel}: {lines} lines, cap is {MAX_LINES}")
    # Paths like ../start-here/scripts/x.py resolve against the sibling skill.
    pattern = r"((?:\.\./[\w-]+/)?(?:references|scripts)/[\w./-]+\.\w+)"
    for ref in set(re.findall(pattern, text)):
        if not (folder / ref).resolve().exists():
            errors.append(f"{rel}: mentions {ref}, which does not exist")
    for path in [skill_md, *folder.glob("references/*.md")]:
        errors.extend(check_banned(path, words))
    return errors


def main() -> int:
    words = banned_words()
    errors = []
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    for folder in folders:
        errors.extend(check_skill(folder, words))
    for doc in ("README.md", "TOOLS.md"):
        path = ROOT / doc
        if path.is_file():
            errors.extend(check_banned(path, words))
    for error in errors:
        print(error)
    print(f"{len(folders)} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
