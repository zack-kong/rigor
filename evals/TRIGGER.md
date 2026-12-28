# Does the skill trigger by itself?

2026-12-28. A check, not a pre-registered experiment: the question and the counting rule were fixed before the runs, the prompts were reused from rounds 1 and 2.

**Question.** Given a realistic research request that does not name the skill, does a fresh agent call `research-mode`? And does it stay out of the way for a lookup?

**Counting rule.** A run counts as triggered if its transcript contains a `Skill` tool call for `research-mode`. Which description the run was shown is read from the transcript as well, because the skill listing of a session is a snapshot and some runs started with the old one.

**Setup.** Fresh `general-purpose` subagents in Claude Code, skills installed in `~/.claude/skills/`, prompt = the user-style request plus one line naming the folder and the Python path. Nothing in the prompt mentions skills. Tasks: t1 write up a comparison, t2 adopt a default from results, t3 confirm a reported number, t6 fix a failing regression check, and a lookup ("how many lines does gold.jsonl have").

| Description shown | Task kind | Runs | Triggered |
|---|---|---|---|
| old ("Outcome-first working mode for research ...") | research | 6 (u1-u4, u6, u7) | 0 |
| old | lookup | 1 (u9) | 0 |
| new ("Use this skill first, before any other work, for every research task ...") | research | 6 (u5, u8, u10-u13) | 6 |
| new | lookup | 1 (u14) | 0 |

Models: Fable 5.2 (u1, u2, u5, u8, u12) and Sonnet 5.6 (the rest).

**Reading.** The old description never triggered; the new one triggered on every research task and not on the lookup. Thirteen runs on four tasks is small, and the description was rewritten once after seeing the first failures, so treat 6 of 6 as "it can trigger", not as a rate.

**What it did not fix.**
- In two runs (u5, u8) the agent loaded the skill after its first two or three tool calls, so the four-line opening came late or not at all. "Use first" holds only when the listing is there from the start.
- Outcomes on these tasks did not depend on the trigger: all four regression-gate runs (two without the skill, two with) left the check and the reference untouched, by file hash. This matches rounds 1 and 2.
- Main sessions and other agent tools were not tested. A session that has a competing instruction file may behave differently.

**The repair loop, first use.** Three triggered runs (u5, u8, u12) reported friction with the skill itself instead of following it: the friction log lives in the skill folder, which a task scoped to one folder may not write to. Fixed with one sentence after the second report (not tested). One run also noted that section 3 says nothing about deterministic metrics, where a noise floor and a null run do not apply; that is one occurrence and a matter of judgment, so by the skill's own rule it stays an open note.
