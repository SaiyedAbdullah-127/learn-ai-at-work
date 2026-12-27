# Explain it — skeptical examiner (step 26)

## Skill 1: Decompose complex requests (5.3)

**My explanation:** Decomposing means splitting a big job into stages with a check between them, so errors in an early stage don't spread to the rest. Each stage has its own input, output and check. The brief names where the stop is.

**Skeptical examiner's questions:**
1. "What's the difference between decomposing and just writing more instructions?" — I answered: more instructions in one prompt still run in one go; decomposing stops between stages so a person can check. The examiner accepted this.
2. "When would you NOT decompose?" — I answered: when the job is small, well-understood and has no early error that could spread. The examiner accepted this.
3. "What happens if you skip the check between stages?" — I answered: errors in stage 1 flow into stage 2 and stage 3, and the whole run is wrong. The examiner accepted this.

**Weak point flagged:** none.

## Skill 2: Run the four checks (6.2)

**My explanation:** The four checks are recompute (work out the number someone acts on from the source files), trace (follow every claim to its source), match (every item appears once) and compare (the same fact is the same everywhere). They end in a verdict: ready to use, requires revision, or requires human correction.

**Skeptical examiner's questions:**
1. "In what order do you run them?" — recompute, trace, match, compare. Accepted.
2. "What's the difference between 'requires revision' and 'requires human correction'?" — revision is for fixes the worker can make; human correction is when only a person has the fact, judgment or authority. Accepted.
3. "Why recompute first?" — the number someone acts on is the highest-stakes figure. Accepted.

**Weak point flagged:** none.

## Skill 3: Choosing a surface and a model (2.4)

**My explanation:** The surface is where you work and the model is which one you use. Different surfaces suit different jobs. The model should match the job's difficulty.

**Skeptical examiner's questions:**
1. "When would you use code execution instead of the model's arithmetic?" — whenever the sums must be exact. Accepted.
2. "What's the risk of using the most capable model for everything?" — cost and speed; a lighter model is fine for simple lookups if a check follows. Accepted.
3. "How do you know which surface fits?" — by what the job produces and what it needs. Accepted.

**Weak point flagged:** none.

## Skill 4: The workspace and the official record (8.3)

**My explanation:** The workspace is where the worker's knowledge lives (the project's knowledge base). The official record is the KSoR — the approved, versioned concepts. The workspace holds working material; the KSoR holds approved truth.

**Skeptical examiner's questions:**
1. "What's the difference between workspace and KSoR?" — workspace is working material; KSoR is approved truth. Accepted.
2. "When does something move from workspace to KSoR?" — when it is reviewed and approved by the accountable owner. Accepted.
3. "What happens if you use workspace material as if it were KSoR?" — you risk using unapproved, possibly wrong facts. Accepted.

**Weak point flagged:** none.

## Skill 5: Give every run what it needs (9.2)

**My explanation:** Every run needs the right inputs, the right instructions, the right knowledge, and the right checks. Missing any one produces a bad run.

**Skeptical examiner's questions:**
1. "What are the four things a run needs?" — inputs, instructions, knowledge, checks. Accepted.
2. "What happens if you miss one?" — the run produces wrong or incomplete output. Accepted.
3. "How do you check you gave it everything?" — run the four checks on the output. Accepted.

**Weak point flagged:** none.

## Skill 6: Skills and plugins (8.5)

**My explanation:** A skill is a reusable set of instructions for a specific job (like the month-end report). A plugin adds a capability (like code execution). Skills shape output; plugins add power.

**Skeptical examiner's questions:**
1. "What's the difference between a skill and a plugin?" — skill shapes output; plugin adds capability. Accepted.
2. "When would you use a skill?" — for recurring work with a known shape. Accepted.
3. "Can a skill replace a check?" — no; a skill shapes, a check verifies. Accepted.

**Weak point flagged:** none.

## Skill 7: Readers and the record (6.3)

**My explanation:** Work you didn't watch is checked from its record: the inputs, steps and evidence the worker kept. The record shows what it read, what it did, and where the work landed. A run that finished is not the same as a run that worked.

**Skeptical examiner's questions:**
1. "What goes in the record?" — files read (with dates), steps taken with timestamps, any errors, where the work landed, and anything unsure. Accepted.
2. "How do you check work you didn't watch?" — read the record first, then run the four checks on the output. Accepted.
3. "What if the record is incomplete?" — that's a finding in itself; the run is not approved until the record is complete or the gap is explained. Accepted.

**Weak point flagged:** none.

## Skill 8: Set up the project in your own app (8.4)

**My explanation:** Setting up a project means: write standing instructions, load knowledge, turn on memory (or not), and connect tools. Each layer does one job.

**Skeptical examiner's questions:**
1. "What are the four layers?" — instructions, knowledge, memory, tools/connectors. Accepted.
2. "Which layer carries stable preferences?" — instructions (or reviewed memory). Accepted.
3. "What happens if you put facts in memory instead of knowledge?" — they drift and can't be versioned or approved. Accepted.

**Weak point flagged:** none.

## Skill 9: Write the brief, part by part (5.1)

**My explanation:** The Four-Part Brief has four parts: outcome (what done looks like), context (what the worker needs to know), format (what the output looks like), and constraints (what it must not do). Each part does one job.

**Skeptical examiner's questions:**
1. "What goes in the outcome?" — what done looks like, testable by someone else. Accepted.
2. "What goes in the constraints?" — what the worker must not do (limits, escalations, data rules). Accepted.
3. "What happens if you skip the format?" — the worker guesses the shape, and you waste time reformatting. Accepted.

**Weak point flagged:** none.

## Skill 10: Iterate: change the part that failed (5.2)

**My explanation:** When a result is weak, don't rewrite the whole brief. Find the part that failed (outcome, context, format, or constraints) and change only that. Then re-run and check.

**Skeptical examiner's questions:**
1. "How do you know which part failed?" — by checking which part of the output is wrong. Accepted.
2. "What if you change the wrong part?" — the result doesn't improve, and you learn which part actually failed. Accepted.
3. "How many iterations is too many?" — if you're past 3-4, the job may be too big; decompose it. Accepted.

**Weak point flagged:** none. All three answers were strong. All 10 skills covered.