# Second opinion on the Role Contract

**App:** fresh Claude incognito chat outside the project (no memory). ChatGPT is optional and was not used, so the fallback in step 14 was followed. **Prompt given:** "Read this Role Contract for an AI Worker as if you had to run the worker tomorrow. List every line that is unclear, every action whose limit isn't stated, and anything the policy requires that the contract leaves out. Then say where this worker would run in ChatGPT, and what in the contract would need to change to run it there." Files attached: `work/role-contract.md` and `credit-and-collections-policy.md`.

## The second reviewer's points, marked accepted or rejected

1. **"Execute does not say where — could the worker write to source files or customer records?"**
   **Accepted.** Changed "What bounds it": "**execute** (work folder only; never change source files, the ledger or a customer record)". Also stated in responsibility 1 that it saves in the work folder.

2. **"The contract lists responsibilities but does not say the worker cannot approve its own output."**
   **Accepted.** Added the rung: "Approve its own work: **never** — every output is checked by the person who uses it (10.4)." The review line under "How it runs" says Ben checks reminders/exceptions and Rosa approves hold, final-notice, credit-note and write-off packs.

3. **"Dispute logging within 2 working days (6.1) has no rung, and the 5-working-day follow-up for an unallocated payment (8.2) is missing."**
   **Accepted.** Added a **draft** dispute-record rung and an **escalate** line for disputes and for the Credit Controller's 5-working-day follow-up (8.2). (This also came out of the contract test and is recorded there.)

4. **"Who may be told which step is next for a 45-day final notice? The contract says 'draft' but not who signs/sends."**
   **Accepted.** Added: "Sign or send a 45-day final notice: **never** — Credit Controller drafts, Finance Manager signs and sends (5.1, 11)."

5. **"The contract says a connector 'only where the Owner has approved that tool for that data (10.2)' but leaves which tools open. Add it to Open questions with the bank-details ban intact."**
   **Accepted.** Open question now reads: "Which tools, if any, has the Owner approved for contact data under 10.2 (bank details still never uploaded)?" "What bounds it" keeps "bank details never uploaded (10.2)".

6. **"Does 'recommend a hold' conflict with the Credit Controller proposing a hold under 4.3? The AI's recommendation could look like the proposal."**
   **Accepted.** Changed the wording to "Propose payment matches; **recommend** for the named person to decide", and kept the explicit line "Approve or lift a credit hold: **never** — Credit Controller proposes, Finance Manager approves... (4.3)". The worker's output is for the Credit Controller, not a proposal on their behalf.

7. **"Where would this worker run in ChatGPT, and what would change?"**
   **Accepted as an addition to Runtime needs.** Answer from the review: in ChatGPT it would run in a **ChatGPT project/workspace** with the same Role Contract, policy and work files as project knowledge, plus code interpreter for totals and scheduled tasks for the Monday/month-end triggers. It would not need agent mode or a browser. What would change: only the runtime paragraph's examples, not the role, limits or rungs. The contract now says this and keeps "No feature only one vendor has is required by the role."

8. **"Ban all web research anywhere in the contract."**
   **Rejected.** The contract already bans web research for **Copperleaf facts** and treats outside text as information only (10.3); it does not need to ban a person from looking up general public information outside this worker. The worker's jobs do not require web research, so the job table still marks Research "does not need". This point is rejected, and no change was made.

## Changes made in the contract after the review

- Added the work-folder-only limit on **execute**.
- Added "Approve its own work: **never**" (10.4).
- Added the **draft** rung for a dispute record and **escalate** for disputes/5-working-day unallocated follow-up (6.1, 8.2).
- Added the **never** rung for signing/sending a 45-day final notice (5.1, 11).
- Clarified that "recommend" is for the named person and not the Credit Controller's proposal; added the approved-tool question to Open questions.
- Dated the runtime needs and added the ChatGPT project/workspace equivalent (code interpreter, scheduled tasks) while keeping the role vendor-neutral.
