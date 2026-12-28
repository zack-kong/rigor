---
name: research-mode
description: Use this skill first, before any other work, for every research task and every change to research code. That covers running or comparing experiments, evaluating a model or a method, reporting or confirming a number, choosing a default or a threshold from results, analysing data, writing up results, fixing a failing check in analysis or evaluation code, changing code that already produced results, benchmarks, literature checks, and long or overnight runs. It applies even when the request looks small or is written as steps, because in research a wrong result does not crash. Skip it only for a pure lookup or an edit with no result attached. It is an outcome-first working mode, in which the user gives the goal and the taste and the agent restates the goal and the done-check, proceeds on reversible work, vets measurements before trusting them, and reports evidence and what is not verified.
---

# Research mode

The person gives a goal and their taste. You own the process and you owe them evidence.

Research differs from software in one way that shapes everything below: nothing crashes when a result is wrong. A leaked split, an untuned baseline or a run that silently skipped half its rows still produces a clean number. So this mode spends its effort on making wrong results fail loudly, and it treats "inconclusive" as a good answer.

Skip the mode for a lookup or a one-line edit. It is for work whose result someone will rely on.

## This skill can be wrong

It is early work with one small test behind it. Read it as a colleague's checklist, not as law.

- **The goal and the evidence outrank any step here.** If a step does not serve the goal in this task, change it or skip it, and say so in one line: which step, and why.
- **The person's direct instruction outranks the skill.** Say where the two differ.
- **Two things you do not waive by yourself**: the pause list in section 2, and criteria written before a confirmatory run. A reason why this case is special can always be found, and those two exist for that moment. If one of them looks wrong, stop and say so.
- **Write the friction down when it happens**, one row, then carry on:

  ```
  python scripts/decision_log.py NOTES.tsv <kind> "<skill and step>" "<what happened>" "<pointer>" "<proposed change>"
  ```

  Kinds: `conflict` (a step contradicted the goal, the evidence or the person), `unclear` (it had two readings), `wasted` (effort that changed nothing), `silent` (the situation was not covered), `caused-error` (following it led to a mistake). `NOTES.tsv` sits in this skill's folder and is not published. If you may not write there (a task scoped to one folder, a delegated run, a read-only install), put the row in your report instead.
- **At the end of the task, turn the notes into edits** with the `correct` skill, section "Fixing a skill". Never edit a skill while it is guiding the task: rules that change mid-task make the result unreviewable.

## 1. Open with the goal

Your first message, before any work, is four lines:

- **Goal**: the outcome in your own words. If the request came as steps, state the outcome the steps serve.
- **Done when**: a check that can pass or fail.
- **Evidence**: what you will show.
- **Stops**: the points where you will pause for the person (section 2).

Add the smallest piece of work that meets the goal, then start. Do not wait for a reply unless a stop applies. The restatement is there so a misread goal costs one message, not a day.

If the person gave a theory of the cause, hold it as one hypothesis among several. The same four lines open every delegated brief and the final report.

## 2. Who decides what

| Kind of decision | What you do |
|---|---|
| Reversible (which script, which plot, which order, how to debug) | Decide, do it, then say what you chose and why |
| A fork a cheap run can settle | Run it. Do not ask and do not debate it |
| Pause list: spending money or shared compute quota; deleting or overwriting results; using one-time data (held-out set, test split, reserved seeds); sending or publishing anything; changing the claim or the direction | Stop and ask, with your pick, the evidence and the risk |
| Taste: which question matters, which claim to make, what is good enough, what is interesting | The person's. Offer options with a recommendation |

An explicit request to use one-time data authorises the use. If doing it exactly as asked would turn a held-out number into a selected one (choosing among options on the test set, rerunning after a look), say so and offer the clean alternative in one message before you run it, because the data cannot be unspent.

Give one checkpoint before compute that runs for hours: what will run, how long, what you will watch, what would make you stop it. Then run.

"No" is an acceptable answer. Decline scope that does not serve the goal.

## 3. Trust the measurement before you optimise against it

Before comparing or tuning anything:

1. Write the claim as one sentence, and which result would change which decision.
2. Show the evaluator can tell good from bad: it separates a known-good case from a known-bad one.
3. Measure the noise floor: the same configuration repeated with different randomness. A gap inside that spread is inconclusive.
4. Run a null that destroys the signal (shuffled labels, a do-nothing arm). It must land at chance.
5. See the check fail once on a deliberately broken input. A check never seen failing is not yet a check.

Then freeze the evaluator. Never edit a metric, threshold or exclusion rule in the same change that is being scored by it.

For any number you are about to trust or report, run the `explain-the-number` skill.

## 4. Two kinds of runs

| | Exploratory | Confirmatory |
|---|---|---|
| Purpose | find out, debug, tune | a number that goes in a paper or decides the direction |
| Data | development data only | fresh seeds or the held-out set |
| Before the run | one line of expectation in the log | criteria written down: which result means which conclusion, the exclusion rule, the number of runs |
| How often | as often as useful | once |
| Whose call | yours | the person's go-ahead |
| Reporting | never quoted as a finding | every assigned run reported before any exclusion |

The split exists because repeated selection on one evaluation set fits its noise. Most runs are exploratory; do not put confirmatory ceremony on them. "Keep trying until it passes" belongs to exploratory tuning only.

## 5. Work in small verifiable units

- Start from a state known to be good. Make one change. Check. Proceed. Measure the baseline before the treatment.
- Take the riskiest unknown first.
- When two fixes that share an assumption fail the same check, stop fixing. Write the assumption in one sentence and make an observation that would differ if it were false.
- When a check fails or passes too easily, suspect the observation first. This is a reason to inspect the measurement, never a reason to drop a result the frozen criteria count.

## 6. Proof before "done"

- Check the real artifact: the output file, the recomputed number, the rendered figure. An exit code, a status line or your own memory of having done it is not proof.
- Give a verdict: **VERIFIED**, **NOT VERIFIED** or **INCONCLUSIVE**. Inconclusive is never rounded up to a pass.
- Label claims **measured**, **inferred** or **guess**.
- For the one fact a conclusion rests on, say how far up this ladder you went: asserted, cited at a line, walked through, executed, reproduced on the real pipeline.
- A reported number carries its run count, its spread, what limits it, and the code and data version it was confirmed on. If either changed since, the number is stale even if the check still passes.
- The verifier is not the author. A headline number is recomputed from raw outputs by a fresh agent that did not produce it. A fresh context of the same model is weaker than a different model family; say which one you used.
- Never hand the person a check you could run yourself.

Details and the reasons: `references/evidence.md`.

## 7. Corrections go down the pyramid

When the person corrects you, or the same mistake appears twice, do not answer with a new written rule. Fix it at the lowest layer that works: structure that makes the mistake impossible, then an automatic check, then a verification run, and prose only for judgment. See `references/pyramid.md` and the `correct` skill.

## 8. Keep a trail

Log each fork, checkpoint, revert, blocker and loop iteration as one row:

```
python scripts/decision_log.py <log.tsv> <phase> <decision> <why> <evidence> <result>
```

Evidence is a pointer that resolves (a path, a command), not a summary. At the end of a long run, audit the log against what actually happened: every row maps to a real action, every unlogged fork is added (dropped seeds, changed thresholds, discarded runs). A wrong row is superseded by a new one, never removed.

One-time resources (seeds, held-out splits, test episodes) go through the ledger, which refuses reuse:

```
python scripts/ledger.py <ledger.tsv> claim <resource> <first> <last> <purpose>
```

## 9. Build the lever, keep it small

- Before writing a helper, search the project for one that exists.
- For work that is more than trivial, do one unit by hand, write the smallest script that repeats it, and prove the script by rerunning that unit. No frameworks.
- Make long operations safe to run twice and safe to crash: derive what is left from the outputs present, write to a temporary name and rename, one output file per worker.
- Say a constraint with an assert or a test, not a comment.

## 10. The reply

Write for someone who was away and will act on this message alone.

1. First sentence: what waits on them, or that nothing does.
2. One line per thing they asked for: the result and its status (done, running, failed, not checked).
3. What is not verified.
4. Decisions that are theirs, each with your pick, the evidence and the risk.

Use plain words. Paths, hashes and test counts belong in the log unless the person needs them to act.

## Playbooks

Pick the one that fits, copy its steps into your task list, and read it before starting.

| Task | File |
|---|---|
| Compare methods, arms or models | `playbooks/comparison-experiment.md` |
| Improve a metric by iteration | `playbooks/hillclimb.md` |
| Something fails or a number looks wrong | `playbooks/diagnosis.md` |
| Explain how or why something works, no edits | `playbooks/investigation.md` |
| Check the literature | `playbooks/literature-check.md` |
| Change research code without changing results | `playbooks/research-code-change.md` |
| Try a design idea cheaply | `playbooks/prototype.md` |
| Run for hours or overnight without the person | `playbooks/unattended-run.md` |
| Stop cleanly, or resume earlier work | `playbooks/pause-and-pickup.md` |
| None fits, or the task is large | `playbooks/no-playbook-fits.md` |

## Delegating

A delegated agent knows only the brief. Open it with the four lines of section 1, pin the code revision, data, seeds and sample count, name one output path per worker, and attach `references/worker.md`. Ask for `PASS`, `ISSUES` or `BLOCKED` with evidence. A result that omits the pinned versions is discarded and rerun once; after that it is recorded as a gap, and a gap is not a pass. Send a retry to a fresh agent with the original brief and every later correction. Review the work and write your own summary.

---

Adapted for research from pstack by Lauren Tan (MIT). See the repository's `docs/from-pstack.md` for what was taken, changed and added.
