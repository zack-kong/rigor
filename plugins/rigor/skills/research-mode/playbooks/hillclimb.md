# Hillclimb

For "make this number better" by repeated attempts. Exploratory by nature: run it on development data, and confirm the final result once on fresh data.

1. **Ground the workload.** The case you optimise on must show the complaint. If no case reproduces it, fixing the reproduction is the first job.
2. **Write the stop condition**: a target for the metric together with a minimum number of attempts. The minimum stops you quitting after one lucky or unlucky try. A duration is not a stop condition.
3. **Prove the harness is sensitive**: it separates two cases you know differ. Make it print its error count and how much work it did, so an empty run cannot pass as a fast one. Then freeze it.
4. **Record the baseline and a regression gate**: the things that must not get worse (correctness, safety checks, other metrics).
5. **Loop**:
   - read the log of earlier attempts first;
   - state the hypothesis as a mechanism ("X is slow because Y"), not "try Z";
   - make the smallest change that tests it;
   - measure against the declared target and regression checks, allowing for noise when present. Keep improvements and revert unsuccessful changes to your own work.
   - log one row: hypothesis, change, number, kept or reverted.
6. **Revert "might help" changes** that did not show a gain. They are how a codebase fills with unexplained settings.
7. **On a stall**, change category instead of repeating: a different kind of idea, a combination of near-misses, or a fresh read of the source and the data.
8. **Correctness and simplicity outrank the number.** A gain that needs a special case you cannot explain is not kept.
9. **Confirm generalization once** on authorized data the loop never saw. If the task is to deliver a single artifact, report the scoped acceptance result and label tuning on the reference. Do not claim performance on unseen cases.

**Reply**: baseline and final number with spread, what was kept and why it works, what was tried and reverted, the confirmation result, and the best idea not yet tried.
