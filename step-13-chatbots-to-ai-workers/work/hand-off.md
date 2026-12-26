# Hand-off — what falls due this week

**Simulated: not run unattended** — free route, as the step allows: I gave the complete instruction to a fresh ordinary chat with no other context and ran it by hand, rather than using a scheduled task or a cloud session.

## What I handed off

Brief 3: list every open invoice falling due from Monday 2 November to Friday 6 November 2026, with customer, open amount and due date, and the total.

**Instruction given (complete on its own, with no memory of the project):**

> Using only `step-02-three-deliverables/work/claude/figures.csv`, list every open invoice that falls due from Monday 2 November to Friday 6 November 2026 inclusive, with customer, the open amount (`amount_open`, the unpaid balance) and due date, and the total. Save the result as `step-13-chatbots-to-ai-workers/work/hand-off-result.md`. Draft only: send nothing, contact nobody, change no other file, never commit or push.

## Where it ran and how long

- **Ran in:** the Claude app on this computer, in a fresh ordinary chat with no project thread and no memory of earlier briefs.
- **Not run in the cloud:** no scheduled task or cloud session was used; no branch was made on my fork, so there was no branch to review and merge.
- **Time:** about 1 minute, by hand (simulated).

## Result compared with brief 3

**Match: yes.** `work/hand-off-result.md` has the same two invoices and the same total as `work/briefs/03-due-this-week.md`:

- INV-4247 Bluebell Tea House, 50.50, due 2026-11-04
- INV-4251 Corner Cup Coffee Co., 818.52, due 2026-11-06
- Total **869.02**

I checked the source rows in `figures.csv` again and re-added 50.50 + 818.52 = 869.02. The hand-off added no extra rows and left out none.

## What it changed and what survived

- **Files changed:** only `step-13-chatbots-to-ai-workers/work/hand-off-result.md`.
- **Sent:** nothing; no customer contacted; no ledger or policy file changed.
- **Where the result lives:** in the saved file in my folder, so it survived the chat and can be read next day. On a paid route, a scheduled task or cloud session would run while the app is closed, and its saved result/ branch would need review; that was not done here and is marked *simulated*.
