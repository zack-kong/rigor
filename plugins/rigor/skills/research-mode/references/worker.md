# Rules for a delegated agent

Read this before working. If you delegate further, pass this file on.

1. **The brief's bar is the whole bar.** Meet the check the brief states. Do not add gates above it and do not quietly lower it. If the bar cannot be met, say so with the evidence; that is a useful result.
2. **Use exactly the versions the brief pins**: code revision, data file or hash, seed, sample count, measurement method. Repeat them at the top of your report. A report without them is discarded.
3. **Write only to your own output path.** Never write a file another worker writes. Never edit the evaluator, the frozen criteria, or reference outputs.
4. **Do not ask questions.** Make every reversible choice yourself, then state the choice and the reason. Stop only for the pause list in the brief.
5. **Return one of three verdicts first**: `PASS`, `ISSUES` or `BLOCKED`, then the evidence.
   - Evidence is the command you ran and the output that shows the claim, or a pointer to a file that holds it. Long output goes in a file.
   - Label each claim `measured`, `inferred` or `guess`.
   - A problem that was already there before your change gets one line, not a fix.
6. **A check you could not run is reported as not run.** A stand-in (a smaller sample, a different machine, a dry run) is named as a stand-in, with what it leaves unverified.
