# Build from a supplied image

## Read the image before you build

- Use this skill only when the image the user supplies is the spec for the build, with shape, views, or proportions to follow. When the image is only a style or mood reference, build from the look and skip the reading step.

- Open the supplied image and read it before you build anything from it. Name each view in the image and what each view shows, so a top view is never read as a separate object.

- Measure proportions from the image itself and write them down as relative numbers, such as depth as a share of length or height as a share of width. Use the measured proportions in the build instead of guessing them from memory.

- Check any scale arithmetic in the reading before you build, since one wrong scale number spreads into every dimension. Recompute a model scale from the full size and state both numbers.

- Treat a verbal recipe from the user as the governing spec when one is supplied alongside the image, and treat the image as the shape source for that recipe. When the recipe and the image seem to disagree, say how they disagree instead of silently picking one.

## State the reading and get it corrected

- State your reading of the image in plain words before you spend a build cycle on it. Cover the view mapping, the measured proportions, and the governing template in a few short lines the user can correct in one sentence.

- Wait for the user to confirm or correct the reading before you build when the build is expensive, such as a full render, model, or document. Build a cheap sketch first when a quick draft can carry the reading instead.

- Take each correction in one sentence and redraw from the corrected reading instead of defending the earlier build. Record what changed and what stayed the same so the next version carries the good parts forward.

- Keep every superseded version on file with its version marked, and never delete an earlier version when a correction replaces it.

## Build from the corrected reading

- Build only from the corrected reading, and keep the reading visible beside the build so the user can check the build against it. Name the reading the build follows when you present the result.

- Check the finished build against the source image side by side and name any place where the build departs from the image before you present it. Fix the departures the reading does not justify instead of presenting them as choices.

- Check the finished build against the live artifact or channel before you announce it, following the verify_outcome_before_announcing skill. A build that looks right in the draft still needs its live check.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a short verbal recipe when the image alone leaves the shape ambiguous, and use that recipe as the governing spec.

- Build a cheap wireframe or outline first when the full build is expensive, and spend the full build only after the outline matches the reading.
