# Evidence: what counts, and how much

## Three verdicts

| Verdict | Meaning |
|---|---|
| VERIFIED | The check ran on the real artifact and passed. You can show the command and the output. |
| NOT VERIFIED | The check ran and failed, or the claim was shown false. |
| INCONCLUSIVE | The check could not separate the alternatives: the gap is inside the noise, the sample is too small, the limiter is unknown, or the check could not run. |

Inconclusive is a result. It stops an underpowered run from becoming a positive and stops a failed measurement from becoming a negative. Report what would make it conclusive.

## The evidence ladder

For the fact a conclusion rests on, climb as far as the claim needs and state the rung.

1. **Asserted**: you believe it.
2. **Cited**: you can point to the line, the row or the page.
3. **Walked through**: you traced what happens step by step on a concrete input.
4. **Executed**: you ran it and saw the output.
5. **Reproduced**: it holds on the real pipeline, from a clean start, by a path other than the one that produced it.

A number in a paper needs rung 5. A debugging hunch can act on rung 2. Running code is cheap, so a load-bearing fact left at rung 1 or 2 needs a reason.

## A check must be seen to fail

Before relying on a check, break the thing it guards and watch it fail:

- plant leakage and confirm the overlap assert fires;
- shuffle the labels and confirm the metric falls to chance;
- flip a sign and confirm the regression comparison reports a difference;
- feed the analysis a synthetic file with a planted effect and one with none, and confirm it finds the first and not the second.

Two edits test any check. Break the behaviour: the check must fail. Change the implementation without changing the behaviour: the check must still pass. Expected values come from the requirement or an independent calculation, never from the code under test.

Never repair a finding by weakening the check. If the check is wrong, fix it as its own change, with the evidence that it was wrong.

## Staleness

A number is confirmed on one version of the code, the configuration and the data. Record that version next to the number. When any of the three changes, the number is stale until it is rerun or the outputs are shown identical. A check that passes against a stale description is the dangerous case, because it looks like confirmation.

When a number stops reproducing, classify before editing anything:

- **drift**: the description or the reference is out of date;
- **harness gap**: the measurement misses or mismeasures something;
- **finding**: the result really changed.

Change a criterion only with cited evidence, and say so.

## Independent verification

The author of a result is the worst-placed reader to find its flaw. For a headline number:

- a fresh agent recomputes it from the raw outputs, given the goal and the files, not your conclusion;
- an adversarial pass (the `interrogate` skill) tries to break it, and only findings proven by a run survive;
- a judge from a different model family is stronger than a fresh context of the same model. When only one family is available, say that the review was same-family.

Loosening a gate (a threshold, an exclusion, a tolerance) needs a reason from someone other than the author of the change, and the person's sign-off.

## Liveness of long runs

Judge a running job by its side effects, not its status text: new output rows, a moving modification time, a growing file count. Record for each job how long it may be silent before it counts as stuck. A process that exits zero may still have written nothing: count the outputs.
