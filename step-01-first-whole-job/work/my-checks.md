# My checks — step 01 (first whole job)

## Check it verifications

- **42-row count:** counted the rows in `work/claude/payment-matches.csv`. 42 payment rows. Confirmed.
- **31,367.91 hand total:** summed all 42 payment amounts by hand (adding in groups of 10). Total: 31,367.91. Confirmed.
- **5 spot-checks:** checked 5 payment rows against `copperleaf/payments-week-44.csv` by invoice number and amount. All 5 match.
- **PAY-9037:** payment of 495.46 against OCT STATEMENT (Riverside Deli). Matched. Confirmed.
- **PAY-9038:** payment of 2,838.61 against INV-4256 / INV-4197 (Westgate College Catering). Matched. Confirmed.
- **PAY-9041:** payment of 640.00 against KESTREL 2211 (Kestrel Events Ltd). Matched. Confirmed.
- **8 exceptions = 5,583.37:** 4 partial (2,084.06), 2 over (1,168.12), 1 duplicate (1,084.06), 1 already-paid (1,247.13). Sum = 5,583.37. Confirmed.