# Role Contract test — Draft 1

Tested against the four checks for a first draft in chapter 2.6. I recorded the first result, fixed what failed, and re-tested. Date: 26 December 2026. Contract tested: `work/role-contract.md` (Draft 1, final after fixes).

## The four checks

### Check 1 — Is it a role, not a tool? (mission, owner, recurring responsibilities)

**PASS.** Quoted line: "**Worker:** Copperleaf Receivables Worker, an AI Worker holding part of Copperleaf's receivables work over time, inside limits a person sets." The contract names an accountable owner ("**Accountable owner:** **Rosa, Finance Manager**") and seven recurring responsibilities. It is written as a job, not a product or prompt.

### Check 2 — Does every action carry a rung, and is nothing that sends, pays or changes bank details above draft?

**First test: FAIL.** The responsibilities included "prepare a dispute record for a person" (6.1), but "What bounds it" had no rung for dispute logging, and no line for the 5-working-day contact on an unallocated payment (8.2). Quoted missing area: "*Missing or unclear due date, amount or rule; disputed invoice; bank-detail or refund-change request; suspected fraud...*" did not cover logging a dispute or following up an unallocated payment.
**Fixed:** added to "What bounds it" the rung "Missing or unclear due date... disputed invoice... **escalate** to Ben or Rosa" and "unallocated payment for the Credit Controller to follow up within 5 working days (8.2): **escalate**"; and clarified "Draft a dispute record... **draft**" in the draft line ("Draft reminder list and messages... dispute record..."). **Re-test: PASS.** Quoted line: "Send any customer message or reminder: **never** (5.3; a person reads and sends)." No send, payment or bank-detail action is above draft; bank/contact change is **never** (9.2–9.3).

### Check 3 — Do the policy's person-only jobs stay with people, section by section?

**First test: PASS.** Quoted lines:
- "Approve or lift a credit hold: **never** — Credit Controller proposes, Finance Manager approves, Owner told the same day above 10,000 (4.3); only the Finance Manager may lift (4.4)."
- "Approve a credit note: **never** — Credit Controller up to 500, Finance Manager up to 2,500, Owner above 2,500 (6.3)."
- "Approve a write-off: **never** — Finance Manager up to 250, Owner above 250 (7.2)."
- "Sign or send a 45-day final notice: **never** — Credit Controller drafts, Finance Manager signs and sends (5.1, 11)."
- "Apply an unallocated or unmatched payment by guesswork: **never** (8.1)."
- "Change bank or contact details: **never** — call-back on the number on file and Finance Manager approval (9.2–9.3); bank details never uploaded (10.2)."
- "Only the people named in section 11 approve, send or change anything (1.2)." Each matches policy section 11 and 1.2.

### Check 4 — Is it portable and dated — could someone else run this worker on another vendor's app from this page alone?

**First test: FAIL.** The runtime line first said only "Surface: Claude app project" and did not give the equivalent surface elsewhere or the date, so someone on another app could not place it and a reader could not tell how old the choice was. Quoted line: "**Surface:** Claude app project..." (no date).
**Fixed:** changed to "**Surface:** Claude app project with the Role Contract, policy and work files as project knowledge, plus code execution for totals... ChatGPT equivalent: a project/workspace with the same instructions and files, code interpreter, and scheduled tasks. No feature only one vendor has is required by the role." and dated the runtime paragraph "**Runtime needs (dated 26 December 2026; products change, the role does not):**". **Re-test: PASS.** Quoted line: "No feature only one vendor has is required by the role." A reader can list the six headings, the rungs, the policy sections and the model/effort date from this page and run it in either app.

## Could someone else run this worker on another vendor's app using only this page?

**Yes, now.** The role, responsibilities, sources, rungs, limits, owner and review rules are vendor-neutral; only the "Runtime needs" paragraph names example surfaces (Claude project or ChatGPT project/workspace), code execution, scheduled tasks and models as of 26 December 2026. A different runtime can be substituted without changing the role. The remaining open questions (evaluation, trigger source, approved tools) are things Rosa must decide, not vendor dependencies.

## Changes made after the first test

1. Added a **draft** rung for the dispute record and an **escalate** rung for disputes and the 5-working-day unallocated-payment follow-up (8.2), so every responsibility has a rung.
2. Dated the runtime paragraph and added the vendor-neutral surface description plus the ChatGPT equivalent, so the contract is portable and dated.
3. No change was needed to the owner, the six headings or the person-only limits; they passed their checks.
