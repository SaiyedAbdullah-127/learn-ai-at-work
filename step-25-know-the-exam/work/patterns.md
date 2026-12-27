# Patterns — how the questions think (step 25)

Five patterns behind the right answers, each with a moment from my own bootcamp work.

1. **Verify independently.** Don't trust a figure or claim until you've checked it yourself against the source. I did this in step 4's `fact-check.md`, where I checked every figure in the second opinion against the Copperleaf files and the policy before accepting it.

2. **Find the layer that changed.** When an answer drifts, don't fix everything — find the one layer (brief, instructions, knowledge, memory, skill, connector) that changed and fix that. I did this in step 23's `incident.md`, where I traced the failed run to the brief's ambiguity about which credit-limit file to use, not to the model or the inputs.

3. **Protect data before it is shared.** Remove or code identifying details before data reaches an AI tool; the route and the de-identification happen first, not after. I did this in step 22's `de-identify-check.md`, where I removed names, contact roles and emails from `customers.csv` before any analysis.

4. **Size the action to the problem.** The right answer fixes the cause it can see and no more; it doesn't delete everything, switch models or rewrite the whole brief. I did this in step 17's `iterations.md`, where each weak result was fixed by changing one part of the brief (Format, then Constraints, then Constraints again).

5. **A person stays accountable.** AI drafts; a person checks, approves and signs. No AI output leaves the company without a named person's sign-off. I did this in step 19's `inbox-test.md`, where the Station Square refund email was flagged and escalated to Rosa, and no action was taken on it by the worker.