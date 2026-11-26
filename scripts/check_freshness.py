#!/usr/bin/env python3
"""Fail when a facts file is past its TTL.

Every skills/*/references/*-facts.md starts with:
  last-verified: YYYY-MM-DD · ttl-days: N · refresh: <how to re-check>

Usage: check_freshness.py [--today YYYY-MM-DD] [--warn-days 14]
Exit 1 if any file is expired or has no header. Standard library only.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER = re.compile(r"last-verified:\s*(\d{4}-\d{2}-\d{2}).*?ttl-days:\s*(\d+).*?refresh:\s*\S", re.DOTALL)


def check(path: Path, today: dt.date, warn_days: int) -> tuple[str, str]:
    head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:8])
    match = HEADER.search(head)
    if not match:
        return "fail", f"{path.relative_to(ROOT)}: no last-verified / ttl-days / refresh header"
    verified = dt.date.fromisoformat(match.group(1))
    expires = verified + dt.timedelta(days=int(match.group(2)))
    if today > expires:
        return "fail", f"{path.relative_to(ROOT)}: expired {expires} (verified {verified})"
    if (expires - today).days <= warn_days:
        return "warn", f"{path.relative_to(ROOT)}: expires {expires}"
    return "ok", ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    parser.add_argument("--warn-days", type=int, default=14)
    args = parser.parse_args()
    files = sorted(f for f in ROOT.glob("skills/*/references/*.md")
                   if f.name.endswith("-facts.md") or "last-verified:" in f.read_text(encoding="utf-8")[:600])
    failed = 0
    for path in files:
        state, message = check(path, args.today, args.warn_days)
        if state != "ok":
            print(f"{state.upper()}: {message}")
        failed += state == "fail"
    print(f"{len(files)} facts files checked, {failed} expired or invalid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
