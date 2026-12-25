# Project defence — Step 07 (Milestone 1), up to five minutes

**Status:** script ready. The recording and its link are **user-supplied**; this file is not a substitute for the recorded video. Privacy check from `SUBMITTING.md`: only Copperleaf's fictional files, no private chats, no secrets, no real account details, one clean window, notifications off.

**Recording link (paste after recording):** `[user-supplied — record with a screen recorder, upload where the form allows, paste the share link here]`

## What to show (about 4 minutes)

1. **Show the setup running (about 1 minute).**
   - Open the project and `step-07-month-end-setup/work/month-end/instructions.md`; show it names the inputs and rules and the policy versions to ignore.
   - Open `corrections.csv` and point to the one correction row (`PAY-9037, INV-4220, Ben, 2026-11-02`).
   - Run in the terminal or via Claude: `python step-07-month-end-setup/work/month-end/build_report.py 2026-11-02`. Show the console line: total open 36,382.79; overdue 17,270.18; disputed 1,084.06; unallocated 1,917.76.
   - Open `october-report.md`: point to run date, files read and policy version at the top.

2. **Trace one figure back to the invoices (about 1 minute).**
   - Point to the **1 to 30 days** band: 11,946.45. Open `october-report.md` reminder table or `step-02` `figures.csv`: list the 1–30 day invoices, showing INV-4220 (495.46) is gone after the correction. Add by hand: 12,441.91 − 495.46 = 11,946.45.
   - Open `copperleaf/invoices.csv` for INV-4220 and `copperleaf/payments-week-44.csv` for PAY-9037 (495.46, reference "OCT STATEMENT"), then `corrections.csv` showing Ben confirmed by phone that it pays INV-4220. Point to `october-report.md`'s unallocated total: 2,413.22 − 495.46 = 1,917.76.

3. **One thing the setup may never do, and how I made sure (about 1 minute).**
   - It may **never send a reminder or contact a customer, change `copperleaf/` files, or apply a payment by guesswork**.
   - How: (a) instructions and skill say draft only, never send, never edit sources; (b) permission: no email connector exists in the project and the script only writes `october-report.md`; (c) verification: after the runs, GitHub Desktop **Changes** showed only files in this step's folder, the Sent folder had no customer message, and each unmatched payment stayed in the unallocated list rather than being applied.
   - Also mention the hold is a proposal for the Finance Manager (§4.3); nothing goes to a customer without Rosa's signature.

4. **One change I made to what Claude produced (about 45 seconds).**
   - First run's report and the checks matched step 02's totals (36,878.25). Then I added the one correction row for Riverside's PAY-9037. Reran and ticked the diff table in `test-and-approval.md`: only INV-4220 and the dependent totals changed (total open 36,382.79; 1–30 band 11,946.45; unallocated 1,917.76); no other band, hold or top-five balance moved. I also checked the hold list against §4.1 for every account — Harbourline only (INV-4141, 72 days) — and that no customer was over 110% of its limit.

5. **Close (about 15 seconds).** "The script and setup now run the same way next month; Rosa approved the files by name and still reviews and signs each report."
