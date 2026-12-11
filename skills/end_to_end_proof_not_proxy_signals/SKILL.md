# Prove a multi-leg flow end to end, not by proxy

## Name the legs before you judge

- List every leg the user must experience before you call the flow working, and write each leg as one observable event.

- Name the receipt each leg leaves behind, such as a log line, a stored row id, a spoken audio file, or a watched state change, before you run anything.

- Treat a health endpoint, a status code, a spinner label, a script exit code, and a local build state as proxy signals, and never let one of them stand for a leg it does not exercise.

- Ask the user which events count as working when their bar differs from the ordinary one, and record their bar in their own words before you score the run.

## Run the real path and collect one receipt per leg

- Run the flow through the path the user will actually use, with a real input, instead of through a shortcut or a test harness that skips a leg.

- Watch each leg happen on that run and capture its receipt at the time it happens, and do not backfill a receipt from an earlier run.

- Keep a leg unproven when its receipt is missing, even when every other leg passed, and say which leg is missing by name.

- Stop the run from counting as a pass when any leg fails its own check, and record the failing value against the bar it missed.

## Score the verdict leg by leg

- Announce the flow as working only when every named leg has a receipt from the same run, and list each leg with its receipt in the announcement.

- Withdraw a works verdict in the same place it appeared when a later check shows a leg had no receipt, and name the leg that was missing in one sentence.

- Send a numeric identity claim about a leg through the local numeric identity check before you announce it, and send the gate that produced the run through the gate design check.

- Label a run partial when a leg is untested, and keep that leg open until it runs live on the real path.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair this with [Design gates that can fail](~/workspace/custom-skills/gates_that_can_fail/SKILL.md) when you design the gate before the run, so the gate itself names the negative case and the numeric budget.

- Pair this with [Verify outcomes before announcing](~/workspace/custom-skills/verify_outcome_before_announcing/SKILL.md) when you announce the result, so the announcement carries a fresh live check and its evidence handle.

- Ask an independent reviewer to name the proxy signal most likely to be mistaken for proof before you score the run.
