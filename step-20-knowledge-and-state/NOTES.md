# Step 20 — Context, Memory, Knowledge and State

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: I put the five concepts in one zip and attached only that zip to a fresh ordinary chat with the project instructions pasted first, because I can't make a separate project or a connector on the free route. Marked *simulated* in `project-setup.md`. Memory and incognito work on free plans, so those were tested live.

## What I made and checked

- `work/ksor/`: five approved receivables concepts (payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md), each with owner, status (stable), version (1), source, approval and dates. Every concept checked line by line against the policy.
- `work/project-setup.md`: what the project loads, its instructions, and the version of the concepts it holds. Includes the version-history test (v1→v2→v3 of reminder-schedule.md).
- `work/where-from-test.md`: the where-did-this-come-from test. Part 1 (ordinary chat, no files): 4 questions, all from model's training, not right as a method. Part 2 (in the new project): 4 questions + 1 the record doesn't cover, all citing concepts or abstaining correctly.
- `work/memory-and-sources.md`: what memory held (two wrong rules deleted), what the incognito chat knew, which source was uploaded vs connected, and why.
- `work/role-contract.md` (Draft 7): the KSoR named as Knowledge sources.

## How the apps compared

Not run in ChatGPT (free route; no ChatGPT project). Marked *simulated*. On ChatGPT, the equivalent would be a project with the same five concepts uploaded (or connected via a connector), with the same instructions, and a Temporary Chat for the incognito test.

## Hours

About 8 hours (reading, writing five concepts, checking each against the policy, project setup, memory review, incognito test, version test, role contract). The estimate was 7 to 9 hours.

## Defence

**Recording link:** `https://drive.google.com/file/d/1SSHqIR9tGawVhPvTQm8GnW4k0YPHeSLO/view?usp=sharing` (Anyone with the link can view). Script in `work/defence-script.md`.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Context, Memory, Knowledge and State — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 88% |
| Domain 4: Workflow Design and Integration | 82% |
| Domain 5: Configuration and Knowledge Management | 92% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better. I will revisit the "Five places an answer comes from" lesson (Domain 5) and the "Context, memory and the case file" section (Domain 3).

## Prompt I changed before pasting it

I changed the instruction 3 prompt: instead of asking Claude to split the policy into five concepts in one go, I asked it to write one concept at a time and wait for me to check each against the policy before moving to the next. The original listed all five files at once; I added "one topic each" and checked each concept line by line as the step says, because the book says only checked concepts become stable and I didn't want to approve anything I hadn't verified.

## Reflection

**What did I learn?** I learned the five places an answer comes from (context, memory, knowledge, state, model), how to write rules as KSoR concepts with an owner, status and dates, and how to load a project with only approved knowledge so the worker answers from the record or abstains.

**What was hard, and how did I get past it?** Checking every concept line by line against the policy was hard because the policy is long and the concepts had to capture every number and condition exactly. I got past it by going one concept at a time and reading each sentence against the policy section it cites.

**What will I learn next on my own?** Next I will learn to decide which receivables work should run without me, and govern it with triggers, inputs, limits and a person who checks.