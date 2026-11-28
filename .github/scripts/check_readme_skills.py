#!/usr/bin/env python3
"""Check that README.md's Skills section lists every skill exactly once.

Every directory under skills/ that holds a SKILL.md must have exactly one row
in the tables under "## Skills" in README.md, and every row there must name
such a directory. A row is a table line whose first cell is the skill name in
backticks: | `name` | ... |

Exit 0 when they agree; otherwise print what differs and exit 1.
"""
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def skills_on_disk():
    base = os.path.join(ROOT, "skills")
    return {d for d in os.listdir(base) if os.path.isfile(os.path.join(base, d, "SKILL.md"))}


def skills_in_readme():
    text = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    m = re.search(r"^## Skills\n(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        sys.exit('README.md has no "## Skills" section followed by another "## " section')
    return re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", m.group(1), re.M)


def main():
    disk = skills_on_disk()
    rows = skills_in_readme()
    counts = Counter(rows)
    missing = sorted(disk - set(rows))
    extra = sorted(set(rows) - disk)
    twice = sorted(name for name, n in counts.items() if n > 1)
    for name in missing:
        print(f"missing from README.md: {name}")
    for name in extra:
        print(f"in README.md but not in skills/: {name}")
    for name in twice:
        print(f"listed more than once in README.md: {name}")
    if missing or extra or twice:
        return 1
    print(f"README.md lists all {len(disk)} skills, each once")
    return 0


if __name__ == "__main__":
    sys.exit(main())
