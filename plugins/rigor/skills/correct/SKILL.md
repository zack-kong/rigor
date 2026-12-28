---
name: correct
description: Turn a repeated mistake or correction into structure or an automatic check instead of another written rule, and prune instruction files that have grown long or contradict themselves. Use for /correct, when the user says the same mistake keeps happening, when an instruction file (CLAUDE.md, AGENTS.md, rules, memory) is long or self-contradicting, after the user corrects you for something an instruction already covered, and at the end of a task to route its lessons.
---

# Correct

Nothing fails when an agent skips a written rule. So a correction answered with one more rule tends to recur, and the instruction file grows until its rules contradict each other. Fix each class of mistake at the lowest layer that enforces it.

## The layers

1. **Structure**: the mistake has no place to happen (one run entry point, one source of truth, default-off options).
2. **Automatic check**: the mistake fails loudly (an assert, a ledger that refuses reuse, a regression comparison, a read-only file).
3. **Verification**: a run reveals it every time (a recompute, a noise floor, a null baseline).
4. **Written rule**: only for judgment that cannot be checked.
5. **Human review**: of evidence, last.

Examples for research are in the research-mode skill's `references/pyramid.md`.

## Routing one correction

1. Is this the second time? A mistake seen twice is a class. A first occurrence is fixed where it stands.
2. Try layer 1, then 2, then 3. Say why a lower layer did not work before using a higher one.
3. Prove the fix on the real past mistake: recreate it and watch the new check fail.
4. Record the rule next to what enforces it. A rule with an enforcer leaves the prose.
5. An exception to a rule carries a reason, an expiry date and the person's approval.

Repository fixes (a check, a script, a test) are reversible: make them and report. Edits to the person's own instruction files wait for their go-ahead, shown as a diff.

## Auditing an instruction file

Sort every statement into one of five kinds:

| Kind | What to do |
|---|---|
| Restates what the code or the tool already does | Delete |
| Enforceable | Build the check, see it fail on a real violation, then delete the sentence |
| Judgment | Keep, short, with one example of the failure if it keeps being missed |
| History (what happened once) | Move to an archive the agent reads on demand |
| Conflicts with another statement | Show both to the person; they choose |

Operational guardrails stay in prose until the enforcing code exists. Report sizes before and after, and the table of rule and enforcer.

Before deleting prose you believe is doing nothing, test it: run the same realistic task with and without it, without telling the judge which is which, and read which files the agent actually opened. Decide the pruning rule before looking.

## Comments

A comment is a written rule inside the code. A constraint comment becomes an assert or a test; the source of a number moves to a parameter register with a test that the code matches it; narration is deleted or replaced by a better name. Keep licence headers, one usage line per script, and a note on a surprise forced by something outside your control. Remove a constraint comment only after its check has been seen to fail.

## Routing a session's lessons

At the end of a task, collect: corrections received, quirks discovered, context you had to be told that you could have found, checks you skipped, and skills that should have triggered. Keep a lesson only if it will still hold in six months and would change what you do next time. Then sort:

- **Accepted**: an edit to a skill or instruction file, shown as a diff.
- **Backlog**: anything a script could enforce. It becomes a check, not a sentence.
- **Rejected**: with the reason.

Edits to the person's own instruction files wait for approval. Edits to a skill follow the next section.

## Fixing a skill

A skill is a draft that its users repair. Following a step you can see is wrong helps nobody; neither does quietly rewriting the rules you are judged by. So the repair is made in the open.

1. **Read the open notes** (`NOTES.tsv` in the research-mode skill folder) and the corrections from this task. One occurrence is a note. A wrong command, path or fact is fixed on first sight; a matter of judgment waits until it has happened twice.
2. **Find where the skill really lives.** If the installed folder is a git working tree, or a link into one, edit there and leave the change uncommitted, so the person sees it as a diff and can revert it. If it is a plain copy, put the proposed diff in the reply instead.
3. **What you may change, then show**: wording that removes a second reading, a case the skill was silent on, a wrong command or path, a step the notes show was wasted, a description that failed to trigger.
4. **What waits for the person**: anything that loosens a gate (the pause list, proof before done, criteria written first, the verifier not being the author), anything that changes what the skill is for, and committing or publishing.
5. **Prefer removing to adding.** A skill that grows with every note becomes the long, self-contradicting file this skill exists to prune. If a script could enforce the lesson, write the check and add no sentence.
6. **Every edit cites the note that caused it**, and says whether it was tested. An edit that changes behaviour is tested by rerunning a task where the old text failed; if that was not done, say "not tested".
7. **Close the note** by appending a row with kind `done` that points to the edit. Rows are never removed.

Do not edit a skill in the middle of the task it is guiding.
