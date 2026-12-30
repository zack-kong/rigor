---
name: sharpen
description: Turn a vague or step-by-step request into a goal with a checkable finish, before any work starts. Use for /sharpen, when a request is phrased as steps instead of an outcome, when the user cannot name the problem precisely, when they ask how to ask for something better, or when you notice you could not say what "done" would look like.
---

# Sharpen

A request written as steps hides the outcome it serves, and an agent that follows steps optimises for finishing the steps. This skill rewrites the request around the outcome. For a prompt-writing request, return a prompt. Within an implementation request, use the clarified goal and proceed with the authorized work unless a material decision is missing.

## 1. Say it back plainly

Restate the request in two sentences without jargon: what the person wants to be true afterwards, and what problem that solves for them. If you cannot, ask one question at a time until you can.

## 2. Name the problem the way experts do

When the person is describing a symptom without the vocabulary:

- list two or three problems this description could be, with the sign that tells them apart;
- give the terms a specialist would search for;
- name one or two neighbouring fields that face the same problem, and where each analogy breaks;
- say what information is missing.

## 3. Ask what a strong researcher would add

- What is the rawest material available (logs, raw rows, the actual figure), and is the request pointing at a summary of it?
- Which specific method fits, instead of "analyse" or "improve"?
- What outside check would show the answer is right?
- Which parts can an experiment settle, and which are preferences? Experiments settle the first kind; preferences stay with the person.

## 4. Rewrite

Return the request in five parts, about one sentence each:

- **Goal**: the outcome.
- **Done when**: a check that can pass or fail.
- **Evidence**: what to show.
- **Known**: facts already in hand (the symptom, the log line, the run id).
- **Constraints**: real ones only (do not touch the held-out set, diagnose before changing code).

Leave two things out. The method, because the agent can choose it. And the person's theory of the cause, at least until the problem has been restated, because an agent searches where it is pointed.

## Example

Before: "Run seeds 0 to 9 for both configs, compute the mean, and update the table."

After:
- Goal: know whether the new config is better than the current default on the dev set.
- Done when: the difference is reported with its spread across seeds and a verdict of better, worse or inconclusive.
- Evidence: per-seed numbers for both, the count of failed runs per config, the command that reproduces the table.
- Known: the default scored 0.71 last week on the old code.
- Constraints: dev seeds only; do not change the default until I have seen the result.
