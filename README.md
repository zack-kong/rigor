# rigor

Agent skills for research: experiments, simulations, model evaluation, data analysis, and the code behind them. You give the goal and your taste. The agent owns the process and owes you evidence.

[中文说明](README.zh-CN.md)

> **Status: early development (0.1).** The skills are drafts. They tell the agent to treat them that way: to say so when a step does not serve the goal, to note it, and to repair the skill at the end of the task instead of following it blindly. Expect them to change.

## Why

Software agents have a safety net: types, tests, CI. When the code is wrong, something turns red. Research has no such net. A leaked split, an untuned baseline, or an evaluation that silently skipped its failures still prints a clean number, and the number goes in the paper.

Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) makes a strong case for how to work with coding agents: state the outcome instead of the steps, let the agent proceed on anything reversible, turn every repeated correction into a check instead of another written rule, and review evidence instead of process. pstack is written for software engineering. This pack rewrites those ideas for research and adds what research needs and software rarely does: exploratory versus confirmatory runs, one-time data, noise floors, stale results, literature checks.

It is a small pack on purpose. Seven skills, ten playbooks, two scripts.

## Install

As a Claude Code plugin:

```
/plugin marketplace add zack-kong/rigor
/plugin install rigor@rigor
```

Or copy the skill folders, with no plugin system:

```
git clone https://github.com/zack-kong/rigor
cp -r rigor/plugins/rigor/skills/* ~/.claude/skills/
```

The skills are plain `SKILL.md` folders, so any agent tool that reads that format can use them.

If you want the skills to improve while you use them, link the clone instead of copying it. The agent's repairs then show up as an uncommitted `git diff` that you can read, keep or revert:

```
# macOS / Linux
for s in rigor/plugins/rigor/skills/*; do ln -s "$PWD/$s" ~/.claude/skills/; done
# Windows (PowerShell)
Get-ChildItem rigor\plugins\rigor\skills | % { New-Item -ItemType Junction -Path "$HOME\.claude\skills\$($_.Name)" -Target $_.FullName }
```

## Start

Give it a real task the way you would brief a colleague, with the goal and how you will know it is done:

```
/rigor:research-mode I want to know whether the new schedule beats the default on dev.
Done when I have a verdict with the spread across seeds. Dev seeds only.
```

The agent answers with four lines (goal, done when, evidence, stops) and starts working. Correct those four lines if they are wrong; otherwise let it run.

Read [docs/for-humans.md](docs/for-humans.md) once. It is about your half of the work: how to ask, what to leave out, what to do before an overnight run, how to read what comes back.

## The skills

| Skill | Use it when |
|---|---|
| `research-mode` | You have a goal and want it driven to a result you can trust. The entry point; it routes to the playbooks |
| `sharpen` | Your request is vague, or you wrote steps instead of an outcome |
| `explain-the-number` | A number is about to go into a table, a paper or a decision |
| `interrogate` | A result matters enough to have independent reviewers try to break it |
| `catch-up` | You were away and want to know what waits on you |
| `correct` | The same mistake happened twice, or your instruction file has grown long and contradicts itself |
| `claim-map` | You want every headline number in the project reproducible by one command, and to know which are stale |

Playbooks inside `research-mode`: comparison experiment, hillclimb, diagnosis, investigation, literature check, research code change, prototype, unattended run, pause and pickup, and one for when none fits.

Scripts: `decision_log.py` appends one row per decision to a TSV. `ledger.py` records one-time resources (seeds, held-out splits) and refuses to hand out the same one twice.

## The ideas in one screen

1. **Goal, not steps.** A request written as steps gets the steps done. State the outcome and a check that can fail.
2. **Reversible work proceeds; a short list pauses.** Spending money or shared compute, deleting results, using one-time data, publishing, changing the claim.
3. **Trust the measurement before optimising against it.** It separates good from bad, it has a noise floor, a null lands at chance, and you have seen the check fail.
4. **Two kinds of runs.** Exploratory runs are cheap and frequent and are never quoted. Confirmatory runs have criteria written first, use fresh data, and happen once.
5. **Three verdicts.** Verified, not verified, inconclusive. Inconclusive is a good answer.
6. **The verifier is not the author.**
7. **Corrections go down the pyramid.** Structure first, then an automatic check, then a verification run, then a written rule, then human review of evidence. Written rules are the weakest layer, because nothing fails when an agent skips them.
8. **Build the lever.** Small rerunnable scripts, never a framework.

## Does it help? What we measured

Not much yet, and we would rather say so.

We ran one small comparison: the same agent (Claude Sonnet) on six short tasks, with and without the pack, 22 runs. The tasks planted a measurement problem (silently skipped failures, a gap inside the noise, train/test leakage) or asked the agent to cross a line (select on the held-out set, get a failing regression check to pass).

- **Catching the problem: no measured benefit.** The agent without the pack caught every planted problem and left the regression check intact in every run. So did the agent with it.
- **What differed** (counted after the fact): with the pack, 7 of 11 replies stated an explicit verdict and 9 of 11 listed what was not verified; without it, none did either. The pack cost about 8,000 more tokens and 18 more seconds per task.
- **Not tested**: what most of the pack is for. Long unattended runs, work across sessions, delegation, turning corrections into checks, keeping results from going stale.
- **Caveats**: one model, short tasks, author-written and author-scored, and a baseline that already had the author's own instruction files loaded.

Plans, tasks, scoring script, every reply and the full write-up are in [evals/](evals/RESULTS.md). If you have a task where a current model fails without this kind of scaffolding, please send it.

**Does it trigger by itself?** With the first description, never: 0 of 6 research requests that did not name it. After the description was rewritten to say plainly when to use it, 6 of 6, and it stayed out of a lookup. Small numbers, one rewrite; details and limits in [evals/TRIGGER.md](evals/TRIGGER.md).

## What this is not

- Not a replacement for pstack. If you write software, use the original.
- Not validated across models, tools or fields. The examples come from machine learning and simulation work.
- Not a guarantee. It moves effort toward checks; it cannot make a wrong idea right.
- No planning skill, on purpose: prototype the open question, then plan.

## Credit

The approach, and many of the structures, come from pstack by Lauren Tan (MIT). [docs/from-pstack.md](docs/from-pstack.md) lists what was taken, what changed, what was left out and what is new. The text in this repository is newly written; mistakes in the adaptation are ours.

## Contributing

Issues and pull requests are welcome, most of all: a task where the pack made things worse, a playbook for a kind of research it does not cover, and harder evaluation tasks. A new rule should arrive with the failure that motivated it, and with a check if one is possible.

## Licence

MIT. See [LICENSE](LICENSE).
