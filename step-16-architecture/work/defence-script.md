# Project defence — Step 16 (Milestone 3), up to five minutes

**Status:** script ready. The recording and its link are **user-supplied**; this file is not a substitute for the recorded video. Privacy check from `SUBMITTING.md`: show only Copperleaf's fictional files; no private chats, no passwords or keys, no real personal or account details; one clean window with notifications off.

**Recording link (paste after recording):** `[user-supplied — record with a screen recorder, upload where the form allows, paste the share link here]`

## What to show (about 4 minutes 30 seconds)

1. **Show the map (about 1 minute).**
   - Open `step-16-architecture/work/architecture.md`.
   - Point to the six rows and their verbs: channels connect, runtime executes, memory remembers, KSoR knows, SSoR tracks, DSoR acts.
   - Point to the "Rented or owned" column: channels and runtime rented from Anthropic; the policy, customer list, figures, corrections register, run records, contracts and scripts owned by Copperleaf in its repo.
   - Say plainly: the SSoR is only partial (a correction register and run records, no one case file per matter) and the DSoR is essentially absent — people act, the worker only drafts files.

2. **Trace one row to the file it names (about 1 minute).**
   - Pick the **KSoR** row: "governed knowledge" → `copperleaf/policies/credit-and-collections-policy.md`.
   - Open the file and point to the header table: **Version 4.0, Owner Rosa, Finance Manager, Approved by Amira, 20 February 2026, Effective 1 March 2026**.
   - Point to the copies list in `architecture.md`: step 10 summary, reminder skill, month-end instructions/script, role contracts, project instructions. Say the master policy wins over every copy (policy 1.3).
   - Or trace the **SSoR** row: `step-07-month-end-setup/work/month-end/corrections.csv` → row `PAY-9037,INV-4220,Ben,2026-11-02,...` — evidence that INV-4220 was confirmed paid by phone, which step 15 used to keep it off the reminder list.

3. **Explain one thing Copperleaf must own, and how the setup keeps it owned (about 1 minute).**
   - **The rules (KSoR).** Copperleaf owns policy v4.0 and the current customer list. They live in Copperleaf's repo under `copperleaf/policies/` and `copperleaf/customers.csv`, with an owner (Rosa), an approver (Amira) and a review date. The Role Contract says the policy is the single source and wins over summaries, skills, contracts and memory.
   - **The case records (SSoR)** too: `corrections.csv`, the step 15 `rhythm-run/record.md` and `reminder-list.md`, the month-end report and the saved `figures.csv` are files owned by Copperleaf, committed with a human's message and tag in GitHub Desktop — not chat memory. In step 13 a fresh chat could not recall the five briefs, but the saved files still held every result.
   - If Anthropic changed its product tomorrow, Copperleaf would lose the chat history and app memory, and would rebuild the project on another app; it would **not** lose the policy, limits, state record, contracts or scripts.

4. **Show one change I made to what the AI drafted (about 1 minute).**
   - Open `step-16-architecture/work/role-contract.md` and show Draft 3 under "What it works with": **KSoR (owner Rosa)**, **Memory (preferences only, policy wins)**, **SSoR (case files it reads and writes)**. Show the change-log lines for Draft 2 and Draft 3.
   - Or use the step 15 example: the AI's first contract draft did not say where "execute" could write and had no rung for disputes or the 5-working-day unallocated-payment follow-up; I added the **work-folder-only** limit, the **never** rung for approving its own work, and the escalation rungs — recorded in `step-14-role-contract/work/contract-test.md` and `work/chatgpt-contract-review.md`.
   - Say what I checked myself: every "keep" in `move-test.md` is a file in the repo; policy section 11 matches every person-only approval; the dated runtime note says the runtime is replaceable.

5. **Close (about 15 seconds).**
   - "The accountant's question is answered by the line between rented and owned: Copperleaf rents the app and the model and owns its knowledge, state and evidence. Today the records are files in its repo, the worker drafts only, and people approve and send."

## Privacy checklist before recording

- Only Copperleaf's fictional files and the learner's own notes; no real customer or personal data.
- No API keys, passwords, tokens or account screens.
- Close unrelated tabs, notifications and chats; show one clean window.
- The recording is mine to make; the link above stays `[user-supplied]` until I record and upload it.
