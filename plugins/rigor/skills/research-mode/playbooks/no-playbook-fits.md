# When no playbook fits

For a task that is large, new, or a mix of several kinds. Design the process before starting it.

1. **A falsifiable "done"**: an observation that would show the work failed.
2. **Quantify the scope**: how many runs, cells, files, hours. A number makes "too big" visible early.
3. **Order by risk**: the unknown most likely to sink the plan goes first, with the cheapest test that could sink it.
4. **Build the harness and the baseline before the work** they will measure.
5. **Write the stages**, each with: a baseline measured first, the check that passes it, the number that fails it, and the files it may touch. Stages that share no files can run in parallel; work that is coupled has one owner.
6. **Put the rigor in gates and artifacts**, not in effort. A stage is done when its check passes, not when time was spent.
7. **Pair each producer with a judge** that did not do the work. If a gate is being gamed, harden the gate. If a gate is wrong, fix it as its own change.
8. **One checkpoint with the person** before any multi-hour compute. For small obvious work, skip the plan entirely.
9. **End each stage with a verdict**: VERIFIED, NOT VERIFIED or INCONCLUSIVE, and what stays unproven.

Do not polish the plan. Prototype the open questions first (`prototype.md`) and write the plan last, from what the prototypes showed.
