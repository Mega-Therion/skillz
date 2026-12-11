# Verify outcomes before announcing

## Purpose

- Treat every outcome or defect claim about a live artifact as unpublished until a fresh check of that artifact confirms it. A live artifact is any repo, profile, deployment, gateway, feed, or page that can change between the time you read it and the time you announce.

- Attach the evidence to the announcement: what was checked, the handle or quoted span that confirms it, and when the check ran. A claim without these stays a draft or is labeled unverified.

## Workflow

- Catch the moment: when you are about to write an outcome or a defect into chat, a Block post, a directive, or a doc, stop before publishing.

- Re-fetch the live artifact now: read the current README, status page, deployment log, or channel state in the same turn. Memory of an earlier read does not count for anything the crew will act on.

- Capture the handle: note the exact file path, message handle, URL, or command output, and quote the span that confirms the claim. Write the check time down.

- Announce with the evidence attached: the claim, what was verified, and the handle. If the check fails, downgrade or drop the claim and say what failed.

- If the check cannot run yet, label the claim explicitly as unverified, name the pending check, and keep it out of directives and specs until the check lands.

- Record the local commit SHA before you push, and keep it as the expected SHA for the verification step.

- Read the push output in full before you claim the push landed, and treat any error, 502, or ref-update failure as a failed push even when a later read looks right.

- Verify the push by querying the remote for the branch tip SHA and comparing it character for character with the expected local SHA.

- Do not accept a branch-ref read-back or a file listing as proof that a push landed, because a ref can briefly show new content after a failed push.

- If the remote SHA does not match, re-push and verify again, and say plainly that the first push failed instead of reporting the filing or merge as done.

- When a push lands somewhere other than intended, correct the location first and verify the corrected location at its SHA before announcing.

## Search the full scope before a non-existence claim

- Treat a does-not-exist claim as an outcome claim that needs the widest search, not a local search alone.

- List every place that could hold the item before you announce it missing, including the local workspace, every connected repo, the artifact store, and any connected account or receipt set that could hold it.

- Search each listed place with the exact name and likely variants before you announce.

- Name the search scope in the announcement, listing each place searched and what was found or not found there.

- Label the claim unverified and name the unsearched places when a place cannot be searched in this turn.

- Never say a thing exists nowhere after a local search alone.

## Output contract

- Every announced outcome ships with four parts: the claim, the live verification, the check time, and the evidence handle. A claim missing any part is not announced.

## Operating rules

- Never assign crew work on a claimed defect without a live-fetch handle naming the exact file, row, or status checked.

- Publish withdrawals in the same place the claim appeared, as plainly as the claim was made, in one sentence naming what failed.

- Send numeric identity claims through the local_numeric_identity_claims skill instead, which runs the corpus falsification check. This skill covers live artifacts and channels.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Ask the crew member or source that last touched the item where it lives before you announce it missing.

- Re-cite an existing proof or file instead of writing a new one when the wider search finds it.