# Codex discovery and project trial

These checks distinguish what the client lists, which files an agent reads, and whether an evaluation actually works. The [earlier trigger check](TRIGGER.md) used Claude Code.

## Discovery

Link the skill folders as described in the [installation guide](../README.md#use-the-same-skills-in-codex). Run `python evals/check_codex.py . /path/to/project` from this repository. This starts a local Codex CLI app server, refreshes [skills/list](https://developers.openai.com/codex/app-server/) and checks each installed path. The script expects a linked checkout. It checks discovery independently of any personal instructions or model response.

On Windows, all seven linked directories were listed in three working directories. The client reported the names as `rigor:<name>` even though their scope was `user`. A check for bare names alone initially counted zero. Matching the source paths also catches stale copies.

## Behavior

Use a fresh context with the suggested routing instruction in place. Before running, count actual reads of the entry skill and checks on real data separately. Announcing the intent to use a skill does not count as a read.

- Project request without naming a skill: verify a saved result with the existing scoring code, show a rejected case and explain the limits. Work in memory.
- Lookup control: report the byte size of one file. No project workflow is needed.

In one local image evaluation, a fresh worker reported reading `research-mode`, its investigation playbook and `explain-the-number`. It confirmed a valid export and rejected a prior candidate on one failed measurement. A separate worker given only the file-size lookup returned the correct byte count and reported no skill reads. A separate CLI session selected the entry skill but its local execution service could not read files. Count this as a blocked attempt. The project trial used explicit default routing and cannot measure discovery from descriptions alone.

## Deterministic evaluation

The open question from trigger trial u8 recurred. The underlying metric was deterministic. Repeating identical inputs and checking an intentionally damaged case was informative. Varying seeds had no meaning for that check.

A disposable copy of the local workload reproduced the same artifact, including its byte hash. Changing one pixel outside the allowed area failed the intended check. With Python optimization enabled, the old wrapper could report success despite the failed measurement because validation and a required write used assertions. Rejecting unsupported launch settings and propagating the measured verdict fixed the local workflow. The calibration thresholds stayed fixed.

These are observations on one project. Its code, images, session logs and personal settings are excluded. This is neither a cross-model comparison nor evidence that tuning on a reference generalizes to a new example.
