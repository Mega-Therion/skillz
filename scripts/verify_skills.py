#!/usr/bin/env python3
"""Verify skillz repository integrity: every skills/*/SKILL.md exists, is non-empty,
is 1:1 indexed in a contiguous SKILLS.md GFM table (no blank-line splits, duplicates,
or ghost rows), and zero hosted runners exist."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
SKILLS_INDEX = os.path.join(ROOT, "SKILLS.md")
WF_DIR = os.path.join(ROOT, ".github", "workflows")
HOSTED_RE = re.compile(r"runs-on:\s*(ubuntu-|macos-|windows-)", re.I)


def parse_skills_table(index_text: str) -> tuple[list[str], list[str]]:
    """Parse the single contiguous GFM table in SKILLS.md. Returns (skill_names, errors)."""
    errors: list[str] = []
    lines = index_text.splitlines()
    header_idx = None
    for idx, line in enumerate(lines):
        if line.startswith("| Skill |") and idx + 1 < len(lines) and lines[idx + 1].startswith("|---"):
            header_idx = idx
            break
    if header_idx is None:
        return [], ["SKILLS.md is missing the '| Skill | ...' GFM table header"]

    names: list[str] = []
    seen: set[str] = set()
    i = header_idx + 2
    while i < len(lines) and lines[i].startswith("|"):
        cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        skill = cols[0] if cols else ""
        if not skill:
            errors.append(f"SKILLS.md:{i + 1}: empty skill name cell")
        elif skill in seen:
            errors.append(f"SKILLS.md:{i + 1}: duplicate skill row '{skill}'")
        else:
            seen.add(skill)
            names.append(skill)
        i += 1

    # Detect any detached table rows after a blank line / break
    for j in range(i, len(lines)):
        if lines[j].startswith("|"):
            errors.append(
                f"SKILLS.md:{j + 1}: table row appears after table break (blank line splits GFM table)"
            )
            break

    return names, errors


def main() -> int:
    errors: list[str] = []
    index_text = open(SKILLS_INDEX, "r", encoding="utf-8").read()
    skill_dirs = sorted(
        d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d))
    )
    dir_set = set(skill_dirs)

    table_names, table_errors = parse_skills_table(index_text)
    errors.extend(table_errors)
    table_set = set(table_names)

    for d in skill_dirs:
        sm = os.path.join(SKILLS_DIR, d, "SKILL.md")
        if not os.path.isfile(sm):
            errors.append(f"Missing SKILL.md in skills/{d}")
            continue
        if len(open(sm, "r", encoding="utf-8", errors="replace").read().strip()) < 40:
            errors.append(f"SKILL.md too short in skills/{d}")
        if d not in table_set:
            errors.append(f"Skill {d} not indexed in SKILLS.md GFM table")

    for ghost in sorted(table_set - dir_set):
        errors.append(f"SKILLS.md indexes '{ghost}' but skills/{ghost}/ does not exist")

    if os.path.isdir(WF_DIR):
        for fn in sorted(os.listdir(WF_DIR)):
            fp = os.path.join(WF_DIR, fn)
            if os.path.isfile(fp) and HOSTED_RE.search(open(fp, "r", encoding="utf-8").read()):
                errors.append(f"Hosted runner label in .github/workflows/{fn}")

    if errors:
        for e in errors:
            print("FAIL:", e, file=sys.stderr)
        return 1
    print(
        f"OK: {len(skill_dirs)}/{len(skill_dirs)} skills verified "
        f"(SKILL.md present, non-empty, 1:1 contiguous SKILLS.md GFM table, self-hosted CI clean)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
