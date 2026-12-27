#!/usr/bin/env python3
"""Verify skillz repository integrity: every skills/*/SKILL.md exists, is non-empty, is indexed in SKILLS.md, and zero hosted runners exist."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
SKILLS_INDEX = os.path.join(ROOT, "SKILLS.md")
WF_DIR = os.path.join(ROOT, ".github", "workflows")
HOSTED_RE = re.compile(r"runs-on:\s*(ubuntu-|macos-|windows-)", re.I)
def main() -> int:
    errors = []
    index_text = open(SKILLS_INDEX, 'r', encoding='utf-8').read()
    skill_dirs = sorted(d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)))
    for d in skill_dirs:
        sm = os.path.join(SKILLS_DIR, d, 'SKILL.md')
        if not os.path.isfile(sm):
            errors.append(f'Missing SKILL.md in skills/{d}')
            continue
        if len(open(sm, 'r', encoding='utf-8', errors='replace').read().strip()) < 40:
            errors.append(f'SKILL.md too short in skills/{d}')
        if d not in index_text:
            errors.append(f'Skill {d} not indexed in SKILLS.md')
    if os.path.isdir(WF_DIR):
        for fn in sorted(os.listdir(WF_DIR)):
            fp = os.path.join(WF_DIR, fn)
            if os.path.isfile(fp) and HOSTED_RE.search(open(fp, 'r', encoding='utf-8').read()):
                errors.append(f'Hosted runner label in .github/workflows/{fn}')
    if errors:
        for e in errors: print('FAIL:', e, file=sys.stderr)
        return 1
    print(f'OK: {len(skill_dirs)}/{len(skill_dirs)} skills verified (SKILL.md present, non-empty, indexed in SKILLS.md, self-hosted CI clean)')
    return 0
if __name__ == '__main__': raise SystemExit(main())
