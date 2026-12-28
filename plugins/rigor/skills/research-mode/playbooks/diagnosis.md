# Diagnosis

For "this fails", "this number looks wrong", "it worked yesterday".

1. **Reproduce it yourself.** If it will not reproduce, make it: shrink the case, fix the seed, add logging. Do not reason from the report alone.
2. **Treat a captured log or saved run as a fixed dataset.** Make it queryable before reading it by eye. Without a paired good run to compare against, the most it supports is a strongest hypothesis, not a cause.
3. **List the hypotheses**, including "the measurement is wrong" and "the premise of the report is wrong". If the person offered a theory, it is one entry.
4. **Take the test that removes the most remaining possibilities**, not the one that confirms the favourite. Bisect over time, over inputs or over components.
5. **Find the first wrong step.** Walk back from the symptom until the state is correct, then forward one step.
6. **Confirm the mechanism before designing a fix**: an observation that would be different if your explanation were false.
7. **Fix the cause.** A guard is a fix only if the guarded state is legitimate. Then look for the same pattern elsewhere and fix every instance.
8. **Revert everything that refuted hypotheses made you change.**
9. **Rerun the original reproduction.** Fail before, pass after, same command. "Could not make it fail again" is inconclusive, not fixed.
10. **Leave a cheap signal** that would have revealed this at once: a count, an assert, a log line. Then route the mistake down the pyramid if it is the second of its kind.

If the request was for a diagnosis only, stop after step 6 and change nothing.

**Reply**: the mechanism in two sentences, the evidence that confirms it, the before and after output, other places the pattern was found, what stays unproven.
