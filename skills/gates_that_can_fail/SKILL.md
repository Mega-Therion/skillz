# Design gates that can fail

## State the failure first

- Write the exact failure the gate must catch before you write the gate, in one sentence that names the input, the wrong output, and the observable symptom.

- Give the gate a numeric budget when the failure has one, such as a deadline in seconds, a count of correct replies, or a time the system must stay up.

- Name the root cause the fix addresses, so the gate tests the cause and not only the symptom.

## Add a case that must fail

- Build one negative case that reproduces the original failure and run it against the unfixed system first, so you see the gate fail before the fix.

- Run the same case after the fix and require it to pass, and keep the before and after results with the gate.

- Include the edge case the first pass missed, such as a truncated input, a first turn, or a ticketed call, when the failure involved one of those.

- Reject a gate that passes on the happy path alone, and say plainly which negative case is still missing.

## Test the alert and the live path

- Test a supervision alert end to end by triggering the failure and watching the alert arrive, and record the arrival time against the deadline.

- Check the live path the user will actually use, such as the real interface or the real first turn, instead of a shortcut path that skips it.

- Re-run the full gate after any fix to the alert or the timing, and do not carry a pass forward from before that fix.

- Verify a pinned choice on the ticketed call itself, such as which provider answered, instead of trusting a record that says it was pinned.

## Report a pass with its limits

- Report a pass only with the negative case, the numeric budget, and the live re-run handle attached, and name anything the gate did not test.

- Label a pass as partial when one case is still untested, and keep the untested case open until it runs live.

- Send an announced pass through the `verify_outcome_before_announcing` skill, so the claim carries a fresh live check and its evidence handle.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask an independent reviewer to read the gate before you run it, and have that reviewer name the case most likely to slip through.

- Split a gate that covers several fixes into one gate per fix, so a pass on one fix cannot hide a failure in another.
