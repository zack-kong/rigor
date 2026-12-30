---
name: interrogate
description: Adversarial review of a result, an analysis, an experiment design or a code change, where only findings proven by a run survive. Use for /interrogate, before a result goes into a paper or drives a decision, when the user asks to red-team, stress-test, attack or double-check a result, or asks "what would a tough reviewer say".
---

# Interrogate

The author of a result is badly placed to find its flaw. This skill sends independent reviewers to break it and keeps only what they can demonstrate. Keep the independent review read-only.

## 1. State the target

One sentence for the claim under attack, the artifacts that support it (code revision, data, output files, the command that produced the number), and the frozen criteria if there are any.

## 2. Send adversaries

Use fresh independent reviewers when available. If delegation is unavailable, run the attacks in a separate pass and disclose the lack of independent review. Each gets the claim and the artifacts, not your reasoning and not each other's findings. Give each a different line of attack, for example:

- **Leakage and contamination**: overlap between splits by path, by content, by source; information from the test set in tuning, prompts or caches.
- **Silent failure**: skipped rows, errors swallowed, fallbacks, stale outputs, code paths that never ran.
- **Unfair comparison**: tuning effort, budget, data or version differing between arms.
- **Statistics**: spread versus effect, selection on the evaluation set, number of comparisons, runs dropped after the fact.
- **An alternative explanation**: a simpler cause that would produce the same number, and the run that tells them apart.

Report the independence of the review, including any reviewers using the same model family.

## 3. A finding must be executed

Each reviewer returns findings with the command they ran and the output that shows the problem. Style remarks and risks nobody ran are excluded. Zero findings is a valid result.

## 4. The lead reruns

Rerun every finding yourself. Keep it only if it reproduces. Do not accept a finding because it sounds right, and do not dismiss one without a concrete disproof.

## 5. Report

- **Verified findings**, most serious first: what is wrong, the command, the output, which numbers it affects.
- **Dropped**: how many findings did not reproduce or were not executed, with one line each. The person should read this list too.
- **What was not attacked**, so silence is not read as a pass.
- The verdict for the claim: VERIFIED, NOT VERIFIED or INCONCLUSIVE.

For review only, stop after the report. When fixes were requested too, the lead preserves the failing case, repairs the cause, and reruns the same check. Never weaken a check to resolve a finding.
