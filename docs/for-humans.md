# Your side of the work

[中文版](for-humans.zh-CN.md)

The skills change what the agent does. This page is about what you do. The short version: give the goal and your taste, check evidence, and stop writing process.

## Asking

A request has up to five parts, about a sentence each.

| Part | Example |
|---|---|
| Goal | "I want to know whether the new schedule is better than the default on dev." |
| Done when | "A verdict of better, worse or inconclusive, with the spread across seeds." |
| Evidence | "Per-seed numbers, failed runs per config, the command that reproduces the table." |
| Known | "The default scored 0.71 last week on the old code." |
| Constraints | "Dev seeds only. Do not change the default yet." |

Leave out two things.

- **The method.** "Run seeds 0 to 9, compute the mean, update the table" tells the agent to finish steps. It will, even when the steps no longer serve the goal.
- **Your theory of the cause**, at first. An agent searches where it is pointed. Let it restate the problem and rank hypotheses, then add yours.

If you cannot say what "done" looks like, run `sharpen` first. If the agent's opening four lines misstate your goal, correct them then; that is what they are for.

Short follow-ups are enough once the context exists. Say "new task" when you switch topics.

## While it works

- Do not approve reversible steps one by one. If you are clicking "continue" often, the goal or the stop list is unclear; fix that instead.
- Do not review a plan at length. Ask for two cheap prototypes and look at them.
- Steer with one line that names the principle: "explain the number", "attack the premise", "that is a rule, make it a check", "prototype it".
- When the same mistake appears a second time, do not explain it again. Ask for it to be made impossible or checked (`correct`).

## Before you leave it running

Four things should be true before an overnight run.

1. You have seen the task done once, end to end, on one unit.
2. The agent has the tools you would use to tell whether it is working.
3. Every stage can stop the line.
4. Repeated failures have become checks.

Then say you are leaving, answer the likely questions in advance ("if a seed crashes, rerun it once then skip and log it"), ask for a decision log, and give an exit: "if truly stuck after three hours, stop and write why".

A duration is not a finish condition. "Run until the check passes or the exit applies" is.

## When you come back

Ask for `catch-up`. Read in this order:

1. what waits on you;
2. the Attention list: weak evidence, unproven checks, risky choices;
3. the log rows it cites;
4. then decide the pending items from the pick, the evidence and the risk.

Expect exact commands and outputs. "Inconclusive" is a good answer. Confidence without evidence is the warning sign.

## Reviewing a result

Ask the agent to convince you that the effect is the cause and not an artifact, and what it traded off. For a number that matters, run `explain-the-number` and then `interrogate`, and read the list of dropped findings as well as the surviving ones.

## Growing the setup

Start with these skills and nothing else. Add a rule only when a failure has happened twice, and then prefer a check to a sentence. Every few weeks run `correct` on your instruction files: they grow, and long files contradict themselves.

## The skills are drafts

They will be wrong in places. The agent is told to deviate when a step does not serve your goal, to say so in one line, to note it in `NOTES.tsv`, and to repair the skill at the end of the task. Small repairs (an ambiguity, a missing case, a wrong command) it makes and shows you. Anything that loosens a gate waits for you. If you installed by linking a clone, every repair is a `git diff`.

Your part: when the agent says it deviated, read the one line. When it shows a skill diff, keep it or revert it. That is taste, and it is the cheapest review you will do all day.

## When not to use it

A lookup, a one-line edit, a throwaway plot. The mode costs tokens and time; spend them where a wrong result would be expensive.
