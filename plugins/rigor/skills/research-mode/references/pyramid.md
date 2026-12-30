# The correction pyramid, for research

Source idea: Lauren Tan's inverted pyramid for agent-written code. Most effort goes to the deterministic layers at the wide top. Written rules are the thinnest layer, because nothing fails when an agent skips them. Human review comes last and looks at evidence.

When a mistake has happened twice, it is a class. Fix the class at the first layer below that works, and say why a higher layer did not.

## Layer 1. Structure: the mistake cannot be made

Change how the project is built so the wrong thing has no place to happen.

| Mistake class | Structural fix |
|---|---|
| Results overwritten, or a number with no known origin | One run entry point that always creates a new directory and writes config, seed, code hash and command |
| Train and test data mixed | One function that returns the splits; nothing else reads the raw files |
| Two copies of a layout, a constant or a threshold drift apart | One source of truth that both sides import |
| A new option changes old results | New behaviour is opt-in and default-off |
| Held-out data looked at early | It lives outside the working tree, or behind a loader that needs an explicit final-test flag |
| The agent tunes the metric it is judged by | Evaluator code and frozen criteria sit outside the files the improving loop may edit |

## Layer 2. Automatic checks: the mistake fails loudly

If the wrong thing can still be written, make it stop the run with a message that names the fix.

| Mistake class | Check |
|---|---|
| Reusing seeds or data meant for one use | A ledger script that refuses a seed range already marked spent |
| Leakage between splits | An assert on path, scene and content-hash overlap at load time |
| Shape, device or dtype mismatch that still runs | Asserts at module boundaries |
| A refactor that silently changes numbers | A regression command that compares arrays bit for bit against a stored reference |
| Editing a frozen criteria file | The file is read-only; amendments are new dated files |
| A crash or skipped check reported as success | Check the exit status, output freshness and agreement between the verdict and underlying measurements |
| Analysis code that cannot detect its own failure | A test on synthetic data with a planted effect and a planted null |
| Style and import errors | The linter, run on changed files |

Prove each new check fails on a real past mistake before you rely on it. For example, if the contract limits edits to a mask, restrict writes at the compositor, test one changed pixel outside the mask, then reopen the exported artifact and compare it with the source.

## Layer 3. Verification on the real thing

What no static check can see, establish by running.

- Rerun and reproduce the number.
- Recompute it from saved outputs by an independent path.
- Noise floor: the same arm with different randomness.
- A baseline that destroys the labels or the signal.
- Robustness replay: change one assumption the method was given for free (a frequency, a calibration, a perfect state estimate) and recompute.
- Look at the artifact: renders, trajectories, raw rows.

## Layer 4. Written rules: judgment only

Keep prose for what needs judgment and cannot be checked: how wide a claim may be, what counts as novel, how to weigh sources, what the user finds interesting, when to stop a line of work.

Keep the instruction file short. For each surviving rule, record what enforces it. A rule with an enforcer in layers 1 to 3 is deleted from the prose. If a judgment rule keeps being missed, make it more prominent and add one example of the failure.

## Layer 5. Human review: evidence, last

The human reads the result, the figure, the table and the decision log. They should not need to read the process to trust it. If they do, a lower layer is missing.

## Comments are the same problem in small

A comment is a written rule placed inside the code. It goes stale, nothing fails when it is wrong, and an agent reading it takes it as true or as a reason to work around something. So route each comment like a correction:

| The comment says | Replace it with |
|---|---|
| a constraint ("never reads the true state", "must stay sorted", "default is bit-identical") | an assert or a test that fails when the constraint is broken |
| where a number comes from ("0.2-1.2 m/s, spec sheet") | a row in a parameter register (name, value, source, borrowed / derived / measured) and a test that the code matches the register |
| what the next lines do | nothing, or a better name |
| why a workaround exists | fix the cause; if the cause is outside our control, keep one line that names it |
| old code kept commented out | delete it |

What may stay: a licence header, one usage line at the top of a script, a surprise forced by something we cannot change (a library, a file format, the operating system), and a link to the frozen document a rule comes from when no check can express it. Remove a constraint comment only after its check exists and has been seen to fail.

## Routing a correction

1. Has this happened before? If not, fix the instance and move on.
2. Can the project be shaped so it cannot happen? Layer 1.
3. Can a script, assert or test catch it? Layer 2.
4. Can a run reveal it every time? Add that run to the playbook's proof step. Layer 3.
5. Only then write a rule, and write down that nothing enforces it.
