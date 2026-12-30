---
name: explain-the-number
description: Vet a number before trusting or reporting it, namely a metric, a speedup, a benchmark score, an accuracy, a gap between two methods. Use for /explain-the-number, before writing any number into a paper, a table or a status report, when a result looks surprisingly good or bad, when comparing against a baseline, and whenever someone asks "is this result real".
---

# Explain the number

A number is safe to report only when you can say what produced it and what limits it. Most wrong results in research come from a measurement that measured something else: a run that skipped its failures, a baseline nobody tuned, a cache that returned yesterday's outputs.

## Before measuring

Write the claim as one sentence, the result that would change a decision, and the noise floor you expect. If you cannot say which outcome would change what you do, the measurement is not ready.

## Seven questions

Answer each from evidence, with the file or command that shows it. "I assume so" is an answer of "unknown".

1. **What limits it?** Ask "why is it not twice as good?" and name the limiter from evidence. A difference with no named limiter is inconclusive.
2. **Were all sides treated alike?** Same data, same budget, same tuning effort, same version of the code. An untuned baseline is the most common source of a false win.
3. **Is it within what is possible?** Do the arithmetic against the ceiling: the label noise, the number of test items, the physical limit, the best known result. A score above the ceiling is a bug.
4. **Did anything fail silently?** Count errors, skipped rows, timeouts, NaNs and fallbacks per arm. Compare the number of rows scored with the number expected.
5. **Does it repeat?** For deterministic checks, repeat on identical inputs and verify the artifact or specified tolerance. For stochastic runs, vary randomness and alternate arms. Report the median and range. A spread larger than the effect is inconclusive.
6. **Does it matter end to end?** A gain on a component that does not move the outcome the work is about is reported as such.
7. **Did the work actually happen?** Confirm the method ran in the measured path: the option was read, the cache was cold or accounted for, the treatment differed from the control in the logs.

For an evaluation of models or agents add: did every run actually attempt the task, and does the gap hold across trials and across tasks or only on one.

## Output

- The claim sentence.
- A verdict: VERIFIED, NOT VERIFIED or INCONCLUSIVE.
- The number with its run count, its spread and its limiter.
- The answer to each question in one line, with "unknown" where it applies.
- The code and data version the number was confirmed on.

Keep the run count, the spread and the limiter next to the number wherever it is stored.
