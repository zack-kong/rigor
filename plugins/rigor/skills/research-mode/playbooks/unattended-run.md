# Unattended run

For work that runs for hours or overnight while the person is away.

## Before starting: four conditions

Do not loop unattended until all four hold. If one fails, do that first.

1. The task was done once by hand, end to end, on one unit.
2. You have the tools and signals the person would use to tell whether it is working.
3. Every stage proves its own output and can stop the line. "Could not reproduce" stops it.
4. Failures seen so far have been turned into checks, not notes.

## The contract

Write it down and give the person one checkpoint before leaving:

- the goal and a checkable exit condition (not a duration);
- what will run, the expected time, the compute it uses;
- pre-answered stops: for each decision likely to come up, what to do without asking;
- the escape hatch: if truly stuck after a stated time, stop and write why;
- what is off limits: one-time data, the evaluator, the criteria, anything on the pause list.

## Make it survive

- **Assume the machine dies.** Each unit writes its result when it finishes, to a temporary name then a rename. On restart, derive what is left from the outputs present. One unit per process if a batch would make every unit wait for the slowest.
- **One output file per worker.** Merge on read.
- **Detach long jobs** from the session that started them, and keep the machine awake.
- **Watch side effects, not status**: new output files, a moving modification time. Set how long each job may be silent before it counts as stuck. Wake on an event (a file appears, a process exits) with a slow heartbeat as fallback.
- **Count the outputs** after any step. An exit code of zero with nothing written is a failure.
- **Check the first few units early**, before the rest of the budget is spent. Stop the run the moment a check finds a problem.

## The loop

Check, smallest change, verify, keep or discard, log one row with whether the exit condition moved. Fix a supporting problem as its own step, then return to the condition. Never relax the exit condition or a gate to finish. In exploratory tuning a plateau means change approach; in a confirmatory run there is no "try again".

## When the person returns

Audit the log against what actually happened, then give the `catch-up` reply: what waits on them, the result per ask, what was kept and discarded, the final state of the exit condition, and an **Attention** section listing weak evidence, unproven checks and risky choices. If a second model family is available, have it read the log and write that section.
