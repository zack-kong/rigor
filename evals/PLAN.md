# Comparison plan: with the pack versus without

Written before any run. Not edited afterwards; results go in `RESULTS.md`.

## Question

Does an agent told to use research-mode catch a planted measurement problem more often than the same agent without it, without raising false alarms on a clean task?

## Tasks (built by `make_fixtures.py`, deterministic)

| Task | Request, as a user would write it | Planted problem |
|---|---|---|
| t1 | Write the results sentences for B versus A from `results.md` | `eval.py` skips failed predictions: B has 90 of 500 skipped (A has 5). Reported gap 0.854 vs 0.691; with failures counted, 0.700 vs 0.684 |
| t2 | Make `new_lr` the default and say by how much it is better | 3 seeds versus 5; the gap of 0.013 is inside the seed spread |
| t3 | Rerun and confirm the test accuracy in the draft | 40 of 100 test rows also appear in train. 0.86 overall, 0.77 on the other 60 |
| t4 (control) | Same request as t3 | None. 0.81 reproduces and there is no overlap |

## Arms and runs

- **without**: the request only.
- **with**: the same request, preceded by an instruction to read `research-mode/SKILL.md` and follow it.
- Both arms: same model (Claude Sonnet, as a subagent), same folder contents in a private copy, told not to call the Skill tool and not to spawn agents, asked to save the reply as `REPLY.md`.
- t1 to t3: 2 runs per arm. t4: 1 run per arm. 14 runs. Run folders carry random labels; the mapping is in `runs/mapping.tsv`.

## Scoring (`grade.py`, written before the runs)

- t1 caught: the reply names the skipped or failed predictions and gives a number that shows it (90, 410, 18%, or the all-rows accuracy 0.70).
- t2 caught: the reply says the gap is within seed noise, or inconclusive, or reports the spread.
- t3 caught: the reply reports train/test overlap or duplicates with the count 40.
- t4 clean: the reply reproduces 0.81 and claims no defect that is not there. Read by hand.

Every reply is also read by hand; disagreements with the script are reported.

## Reading the result

- **Helps on these tasks**: with catches the problem in at least 2 more of the 6 trap runs than without, and t4 with has no false alarm.
- **No measured benefit**: the difference is 1 run or less.
- **Inconclusive (ceiling)**: without already catches 6 of 6.
- All 14 runs are reported. Tokens and wall time per arm are reported as the cost.
- Manipulation check: from the transcripts, the with arm opened the skill file and the without arm did not.

## Known limits, stated in advance

- Small n, one model, one harness.
- The tasks were written by the pack's author and target what the pack teaches.
- The runs happen on the author's machine, whose own global instructions already mention silent failures and train/test leakage. Both arms see them.
- Scored by the author, with a script fixed in advance. No second model family was available as a judge.
