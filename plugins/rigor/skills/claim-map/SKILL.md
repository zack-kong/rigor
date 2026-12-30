---
name: claim-map
description: Create or refresh a project-local skill that lets any agent reproduce and check the project's key numbers with one command, plus a map of every headline claim and how to verify it. Use for /claim-map, when setting up a research repository for agent work, before writing a paper, when a number no longer reproduces, or when the user asks "can we still reproduce this" or "which results are stale".
---

# Claim map

Verification is slow when it waits on a person who remembers how to run things. This skill writes that knowledge into the project once, proves it works, and keeps it current. For setup, produce a project-local verification skill plus one file per claim. For a read-only audit, use existing entry points and report gaps without creating files.

Interview the repository, not the person: read the run scripts, the environment files, the results directories and the paper draft. Ask only what the files cannot answer.

## Part 1: the verify skill

Reuse the project’s existing verification skill, scripts and tests first. For a new skill use `.agents/skills/verify/SKILL.md` in Codex or `.claude/skills/verify/SKILL.md` in Claude Code. If both clients are in use, maintain one source and link to it from the other discovery directory. Use real commands from this project in five sections.

| Section | Content |
|---|---|
| **Launch** | From a clean state: the environment, a small fixed-seed case that finishes in minutes, a new output directory. "Ready" means usable, not started. |
| **Doctor** | One read-only command that checks the preconditions: interpreter and package versions, GPU free, data and checkpoint hashes, splits disjoint, one-time seeds unspent, disk space. |
| **Drive** | The real entry points for evaluation and analysis, as they are actually run. |
| **Evidence** | What to save for a claim: config, code revision, seed, exact command, per-row outputs, the recomputed number. Note what a dry run or a small sample really skips. |
| **Cleanup** | Stop only the processes this run started. Never remove results. |

A missing precondition is reported as a failure, never worked around by weakening the case. The skill is a draft until it has been run end to end once; steps that a stand-in performed (a smaller sample, another machine) stay listed as unverified.

## Part 2: the map

Write `claims/INDEX.md` and one file per headline number or pipeline stage:

```
# <claim in one sentence>
value: 0.742   tolerance: ±0.005   n: 5 seeds
confirmed on: code <revision>, data <hash>, <date>
reproduce: <exact command>
recompute: <independent path from raw outputs>
routes: <every script or table that reports this number>
gotchas: <what has gone wrong before>
status: confirmed | stale | failed | unverified
```

Take claims from the paper draft, the results tables and the status notes. A number with no reproducing command is listed as unverified, not left out.

## Part 3: keeping it current

Run this when code or data changed, or before a submission.

1. Run Doctor, then each claim's reproduce command as written.
2. For every claim, read what changed since its "confirmed on" revision and classify:
   - no effect;
   - description stale (the command or path moved);
   - changed on purpose (cite the decision);
   - possibly broken.
3. Update the file from the code and the fresh run, not from the old value. A pass against a stale description is the dangerous case.
4. A mismatch is one of: description drift, a gap in the harness, or a real change in the result. Never edit research code or a criterion to make a claim pass.
5. Run Doctor again after any failed drive.

**Reply**: per claim, one of in sync, updated, changed, or blocked, with the stale and unverified claims listed first.
