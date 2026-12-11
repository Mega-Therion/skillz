

# Numeric identity claims

## Purpose
State the check that would falsify a numeric identity — then run it — before announcing the identity. A numeric identity is any claim that a constant equals a formula, two digit strings are the same number, or two names denote one value. Announcing first and checking second is how a claim ends up published and then withdrawn.

## Workflow
1. Catch the moment: when you are about to write a numeric identity into chat, a Block post, a manuscript, or a Hood doc, stop before publishing.
2. Write down the falsification test: the literal digit strings for both sides, the corpus or files to search, and the decimal tolerance that kills the claim. Declare the tolerance before checking, never fit it after.
3. Run the check with `muse.exec` (e.g. `rg` for both sides' literal digit strings) and `muse.read` on the hits. Compare at the declared tolerance.
4. Announce only with the evidence attached: the identity, the test, the outcome, the tolerance, and where the check's evidence lives (grep output, file path, message handle).
5. If the check fails, withdraw or downgrade the claim where it was published, in one sentence, naming what failed.
6. If the check cannot run yet, label the claim explicitly as unverified — name the pending check — and keep it out of manuscripts and specs until the check lands.

## Output Contract
Every announced numeric identity ships with four parts: the identity, the falsification test, the check outcome at a stated tolerance, and a handle to the evidence. A claim missing any part is not announced.

## Operating Rules
- Standard for corpus-derived identities: agreement to four decimals; a digit string absent from the corpus is a finding that kills identities predicting it exists.
- Grep both sides, not one: confirming your own digits are everywhere does not confirm the other side's digits are anywhere.
- A null result is a result. Absence of the candidate's digits across the corpus is the check, not a gap in the check.
- Withdrawals are published in the same place the claim appeared, as plainly as the claim was made.
- Applies to derived identities only. Measured inputs and declared free parameters are not identities.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
