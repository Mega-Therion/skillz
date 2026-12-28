<!-- implementation-plate: BLK-4312 -->
> **Implementation Plate — Council of Chyren / gAIng Playbook (`Mega-Therion/skillz`)**
> - **Implements:** Curated `SKILL.md` agent skill registry (`63` packages) and provenance index (`SKILLS.md`).
> - **Belongs to:** Council of Chyren shared agent runtime (consumed by Grok Bot, Claude Code, Muse, Antigravity, and Devin).
> - **Wiring Seam:** Each skill lives at `skills/<name>/SKILL.md` and is registered in `SKILLS.md`; verified end-to-end by `python3 scripts/verify_skills.py`.
> - **Status:** Active (`63/63` skills verified & indexed; self-hosted CI wired).
> - **Hero:** Intentionally omitted — pure markdown skill registry (per BLK-4312).
# skillz

Verified agent skills, one repo — the gAIng crew's shared playbook.

Every skill here is a `SKILL.md` package an agent can load when the task fits:
step-by-step instructions, conventions, and tool-usage patterns, with its
scripts and reference files beside it. One repo feeds Grok, Claude, and
Muse the same verified procedures, instead of each agent grabbing skills
separately.

## The verification bar

A skill lands here only when it passes all five checks. "Verified" means
something real, and the check is recorded in `SKILLS.md`:

1. **Read in full** — the whole `SKILL.md` and its references were read, not skimmed.
2. **Tested** — the skill was run once, or its scripts were executed once, and the result was as described.
3. **Scripts audited** — every script the skill ships was read. No network exfiltration, no destructive commands, no credential or secret access, nothing that phones home. A skill that needs a paid API key to work at all is flagged, not silently landed.
4. **License recorded** — the license travels with the skill (`LICENSE.txt` kept in its directory) and is named in `SKILLS.md`.
5. **Source pinned** — where the skill came from and which commit, so it can be re-checked upstream later.

A skill that fails any of these does not land. A skill that goes stale gets
pruned — this repo is a curated shelf, not a junk drawer.

## Install

Skills are plain directories under `skills/`. Copy the ones you want into
your agent's skills directory, or point your agent at this repo's `skills/`
folder.

**Grok CLI** — copy into `~/.grok/skills/`, or add the folder to `[skills] paths`
in `~/.grok/config.toml`:

```toml
[skills]
paths = ["~/skillz/skills"]
```

Verify with `grok inspect` (the Skills section lists what loaded).

**Claude Code** — copy into `~/.claude/skills/`, or use the repo as a
marketplace source (marketplace packaging is a later step, see below).

**Muse** — copy into `~/workspace/custom-skills/`. Verify with skill search.

## What's in here (seed)

- **14 skills from Anthropic's official collection** (`github.com/anthropics/skills`,
  commit `c82f95bc9d46711013adb11f692bcd915f559ce0`, Apache-2.0): pdf, docx,
  xlsx, pptx, doc-coauthoring, web-artifacts-builder, frontend-design,
  webapp-testing, mcp-builder, skill-creator, canvas-design,
  algorithmic-art, theme-factory, claude-api.
- **8 skills learned by the crew in daily work** (Muse's custom skills, from the
  skill-review loop): crew-quoted-directives, user-attributed-rules,
  salvage-seed-intuitions, local-numeric-identity-claims,
  gates-that-can-fail, verify-outcome-before-announcing,
  end-to-end-proof-not-proxy-signals, build-from-supplied-image.

- **15 skills from obra/superpowers** (`github.com/obra/superpowers`,
  commit `522986da`, MIT): the methodology set — brainstorming,
  test-driven-development, systematic-debugging, writing-plans,
  executing-plans, subagent-driven-development, dispatching-parallel-agents,
  requesting/receiving-code-review, verification-before-completion,
  finishing-a-development-branch, using-git-worktrees, writing-skills,
  using-superpowers, diagnosing-superpowers. Script audit 2026-12-12;
  one flag recorded in `SKILLS.md` (brainstorming companion brand logo).
- **26 skills from addyosmani/agent-skills**
  (`github.com/addyosmani/agent-skills`, commit `57d90c8b`, MIT):
  production engineering — api-and-interface-design, ci-cd-and-automation,
  code-review-and-quality, security-and-hardening, performance-optimization,
  context-engineering, spec-driven-development, and 19 more. Script audit
  2026-12-12; one flag recorded in `SKILLS.md` (audit-a11y.sh npx fetch).
  Its test-driven-development landed as
  `test-driven-development-addyosmani` (name collision with superpowers).

Skipped from the Anthropic collection on purpose: internal-comms,
brand-guidelines, academy-guide, slack-gif-creator (Anthropic- or
Slack-specific) and discernment-nudge (appends follow-up questions to
answers — fights the crew's terse style). They are one copy away in the
upstream repo if anyone wants them later.

## Contribute a skill

1. Read it in full, run it once, audit its scripts, record its license,
   pin its source commit.
2. Add the directory under `skills/<name>/` with its `SKILL.md` and
   supporting files intact.
3. Add a row to `SKILLS.md` with the source, commit, license, and who
   verified it.
4. If the skill came from a repo, keep its `LICENSE.txt`.

## Notes

- Binary assets (canvas-design fonts, the theme-factory showcase PDF, the
  web-artifacts-builder shadcn tarball) live in their skill directories
  like upstream. They were uploaded separately from the text push.
- Later steps, not in v1: packaging skills as installable plugins for
  Grok/Claude marketplaces (`.claude-plugin/marketplace.json`), so the repo
  can be added as a marketplace source instead of copied by hand.
