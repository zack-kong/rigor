# What comes from pstack, what changed, what is new

[pstack](https://github.com/cursor/plugins/tree/main/pstack) is Lauren Tan's set of agent skills for software engineering, released under the MIT licence. This pack takes its ideas and rewrites them for research. No pstack file is copied; the text here is new. Read the original if you write software: it is larger and better suited to that.

This page was written from a full read of pstack version 0.15.51 (skills, playbooks, principles and guide).

## Taken, with the research form it has here

| pstack | Here | What changed |
|---|---|---|
| poteto-mode: restate the goal, proceed on reversible work, prove before done | `research-mode` sections 1, 2, 6 | The pause list adds shared compute and one-time data (held-out sets, reserved seeds) |
| in-your-own-words, sharpen, reframe, bro | `sharpen` | Merged into one skill |
| ketchup | `catch-up` | Same reply contract; no video |
| benchmark-checklist, explain-the-number | `explain-the-number` | Questions reworded for metrics and evaluations |
| interrogate | `interrogate` | Lines of attack are leakage, silent failure, unfair comparison, statistics |
| correct, no-prose, no-comments, reflect, encode-lessons-in-structure | `correct`, `references/pyramid.md` | Examples are research mistakes. Sources of numbers move to a parameter register instead of being deleted |
| create-verification-skill, maintain-verification-skill, the sync-commit rule of the formal-verification skills | `claim-map` | The feature map becomes a map of the paper's claims, each with a reproduce command and the version it was confirmed on |
| show-me-your-work | `scripts/decision_log.py`, `research-mode` section 8 | Python instead of shell |
| playbooks: eval, hillclimb, bug-fix, runtime and trace forensics, investigation, refactoring, prototype, autonomous-run, autopilot, pause-safely, session-pickup, figure-it-out, multi-phase-plan | `playbooks/` (ten files) | Rewritten around experiments. The eval playbook is the base of `comparison-experiment.md` |
| worker.md | `references/worker.md` | Adds pinned code, data and seed versions |
| principles: attack the premise, build the lever, make operations idempotent, sequence verifiable units, fix root causes, prove it works, separate before serializing, subtract before you add, boundary discipline, test behavior not implementation, never block on the human | Folded into `research-mode` and the playbooks as steps | Not separate skills |
| arena, swarm | `prototype.md`, the delegating section | Reduced to the rules that matter for experiments |
| recall | `pause-and-pickup.md` | Reduced to a playbook |

## Left out

- Pull requests, CI, merge queues, review bots, stacked changes.
- UI work: visual parity, screen recordings, HTML prototypes.
- TypeScript rules and API migration.
- Formal verification and statecharts.
- Per-role model tables and anything tied to one editor.
- The personal-mode miner (automate-me). Worth having; not written yet.

## New here

pstack does not discuss these, because software rarely needs them and research does.

- **Exploratory versus confirmatory runs.** Criteria are written before a confirmatory run, which happens once on fresh data. Everything else is exploratory and never quoted as a finding.
- **One-time data** as a first-class resource, with a ledger script that refuses reuse.
- **Selection bias in hillclimbing**: the loop's best number is confirmed once on data the loop never saw.
- **A literature-check playbook**: every claim tied to a source that was opened, borrowed numbers marked measured, derived or assumed, absence stated as "not found within these searches".
- **Staleness of results**: a number is bound to the code and data version it was confirmed on.

## Where this pack is weaker than its source

- pstack asks for a reviewer from a different model vendor. A setup with one model family cannot provide that. The skills here say so wherever independent review is called for.
- pstack tests its own prose with blinded ablations. This pack has one small comparison (`evals/`), run and scored by its author.
- pstack ships the result of daily use on a large codebase. This pack is new.
