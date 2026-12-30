# Comparison experiment

For "is A better than B": methods, arms, models, prompts, configurations.

1. **Write the claim sentence** the comparison could support, and what you would do under each outcome.
2. **Write the plan before any confirmatory run**: the arms, the tasks or cells, the metric, the number of runs per cell, the exclusion rule, and the threshold that counts as a difference. For exploratory comparisons one line in the log is enough.
3. **Include a control**: the unmodified baseline on the identical cells, same seeds, same budget. Tune every arm with the same effort, or say which arm was not tuned.
4. **Include a negative control**: a task or arm where no difference should appear. If one appears, the harness is measuring something else.
5. **Pilot the baseline.** If it sits at the ceiling or the floor, the comparison cannot show anything. Fix the task first.
6. **Measure the noise floor**: vary randomness for stochastic runs. For deterministic outputs repeat the identical input and verify equality or a justified tolerance. Use at least two runs per cell whenever the spread could flip the verdict; alternate the order of arms so drift does not favour one.
7. **Run. Log one row per run**, including runs that crash.
8. **Check the manipulation from the logs**: the treatment was actually applied in the treatment arm and was absent from the control. An option that was never read, a cache that returned old outputs and a fallback that silently replaced the method all produce clean tables.
9. **Count errors and skipped rows per arm.** An arm that failed on its hard cases looks better on the rest.
10. **Report every assigned run first** (intention to treat), then the result after the pre-written exclusion rule, with what was excluded and why.
11. **For judged outputs** (a model or a human scores them): hide which arm produced which output, swap the order and count verdicts that flip as ties, check that longer outputs are not favoured, and read every output yourself. If you disagree with the judge, suspect the rubric.
12. **If the edit has several parts**, ablate: which part carries the gain.
13. **Verdict**: VERIFIED, NOT VERIFIED or INCONCLUSIVE. A gap inside the noise floor is inconclusive.

**Reply**: the claim, the verdict, the table with run counts and spread, the control and negative-control results, errors per arm, what was excluded, what remains unproven.
