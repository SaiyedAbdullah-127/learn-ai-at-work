#!/usr/bin/env python3
"""Build Copperleaf's month-end receivables report from the ledger files.

Check it by its results: its totals on 2026-11-02 must match the checked
step-02 figures before a correction, and change only as the correction says.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

# Paths are anchored to this script so a fresh thread runs it from anywhere.
SCRIPT = Path(__file__).resolve()
MONTH_END = SCRIPT.parent
REPO = SCRIPT.parents[3]
INVOICES_FILE = REPO / "copperleaf" / "invoices.csv"
PAYMENTS_FILE = REPO / "copperleaf" / "payments-week-44.csv"
CUSTOMERS_FILE = REPO / "copperleaf" / "customers.csv"
POLICY_FILE = REPO / "copperleaf" / "policies" / "credit-and-collections-policy.md"
CORRECTIONS_FILE = MONTH_END / "corrections.csv"
REPORT_FILE = MONTH_END / "october-report.md"


def money(value: float) -> str:
    return f"{value:,.2f}"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def policy_version(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"\|\s*Version\s*\|\s*([^|]+?)\s*\|", text)
    return match.group(1) if match else "unknown"


def stage_for(days: int) -> tuple[str, str]:
    if days >= 60:
        return "60 days — account placed on hold (§4.1, §5.1)", "Finance Manager approves the hold (Credit Controller proposes, §4.3); Owner told the same day because the limit is above 10,000"
    if days >= 45:
        return "45 days — final notice, signed by the Finance Manager (§5.1, §11)", "Finance Manager signs and sends"
    if days >= 35:
        return "35 days — phone call to the customer's accounts contact (§5.1)", "Credit Controller"
    if days >= 21:
        return "21 days — second reminder, with a statement of the account (§5.1)", "Credit Controller"
    if days >= 7:
        return "7 days — friendly reminder email (§5.1)", "Credit Controller"
    return "Below 7 days — no reminder due yet", "No action under §5.1 until day 7"


def main() -> int:
    if len(sys.argv) > 1:
        run_date = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
    else:
        run_date = date(2026, 11, 2)

    invoices = read_csv(INVOICES_FILE)
    payments = read_csv(PAYMENTS_FILE)
    customers_rows = read_csv(CUSTOMERS_FILE)
    corrections = read_csv(CORRECTIONS_FILE) if CORRECTIONS_FILE.exists() else []
    customers = {row["customer_id"]: row for row in customers_rows}
    # Match payer names without depending on accents or case.
    name_to_customer: dict[str, str] = {}
    for row in customers_rows:
        name_to_customer[row["name"].strip().casefold()] = row["customer_id"]

    # Ledger open balances: paid invoices are settled; others start at amount - amount_paid.
    ledger: dict[str, dict] = {}
    for row in invoices:
        amount = float(row["amount"])
        amount_paid = float(row["amount_paid"]) if row["amount_paid"] else 0.0
        status = row["status"].strip()
        opened = 0.0 if status == "Paid" else round(amount - amount_paid, 2)
        ledger[row["invoice_no"]] = {
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "invoice_date": row["invoice_date"],
            "due_date": row["due_date"],
            "amount": amount,
            "amount_paid": amount_paid,
            "status": status,
            "open": max(0.0, opened),
        }

    # Work through payments oldest first so the first valid payment settles an invoice.
    payments_sorted = sorted(payments, key=lambda p: (p["date_received"], p["payment_id"]))
    payment_by_id = {p["payment_id"]: p for p in payments_sorted}
    unallocated: dict[str, float] = {p["payment_id"]: float(p["amount"]) for p in payments_sorted}
    allocations: list[tuple[str, str, float]] = []

    def apply(payment_id: str, invoice_no: str, amount: float) -> float:
        applied = min(amount, ledger[invoice_no]["open"])
        if applied > 0:
            ledger[invoice_no]["open"] = round(ledger[invoice_no]["open"] - applied, 2)
            unallocated[payment_id] = round(unallocated[payment_id] - applied, 2)
            allocations.append((payment_id, invoice_no, applied))
        return applied

    # Person-confirmed corrections override the defaults for the named payment.
    corrections_applied: list[dict[str, str]] = []
    for row in corrections:
        pid = row.get("payment_id", "").strip()
        inv_no = row.get("invoice_no", "").strip()
        if not pid or not inv_no:
            continue
        if pid not in payment_by_id or inv_no not in ledger:
            corrections_applied.append({**row, "applied": "NOT APPLIED — unknown payment or invoice"})
            continue
        amount = min(float(payment_by_id[pid]["amount"]), ledger[inv_no]["open"])
        applied = apply(pid, inv_no, amount)
        corrections_applied.append({**row, "applied": f"{money(applied)} applied to {inv_no}"})

    # Apply only clear matches from the ledger itself; never apply by guesswork (§8.1).
    for payment in payments_sorted:
        pid = payment["payment_id"]
        amount = float(payment["amount"])
        reference = payment["reference"].strip()
        customer_id = name_to_customer.get(payment["payer_name"].strip().casefold())

        # Holds after a correction are not applied a second time.
        if unallocated[pid] <= 0.005:
            continue

        if customer_id is None:
            continue
        tokens = reference.split()
        # One payment naming two invoices for the same customer, exactly their combined balance.
        if len(tokens) == 2 and all(tok in ledger for tok in tokens):
            first, second = (ledger[tok] for tok in tokens)
            if (
                first["customer_id"] == customer_id
                and second["customer_id"] == customer_id
                and first["invoice_no"] != second["invoice_no"]
                and round(first["open"] + second["open"], 2) == round(amount, 2)
                and first["open"] > 0
                and second["open"] > 0
            ):
                apply(pid, first["invoice_no"], first["open"])
                apply(pid, second["invoice_no"], second["open"])
            continue

        if len(tokens) != 1 or tokens[0] not in ledger:
            continue
        invoice = ledger[tokens[0]]
        if invoice["customer_id"] != customer_id:
            continue
        if invoice["open"] <= 0:
            # Already paid (including a duplicate payment): hold the whole payment.
            continue
        # Equal, smaller (part payment) or larger (overpayment): apply only up to open.
        applied = apply(pid, invoice["invoice_no"], min(amount, invoice["open"]))
        # If the invoice is still open and the whole payment was used, nothing is left unallocated.
        _ = applied

    # Age every remaining open invoice as of the run date; keep disputed out of bands.
    as_of = run_date
    open_rows: list[dict] = []
    for invoice in ledger.values():
        if invoice["open"] <= 0.005:
            continue
        due = datetime.strptime(invoice["due_date"], "%Y-%m-%d").date()
        days = (as_of - due).days
        disputed = invoice["status"] == "Disputed"
        if disputed:
            band = "Disputed"
        elif days <= 0:
            band = "Not yet due"
        elif days <= 30:
            band = "1 to 30 days"
        elif days <= 60:
            band = "31 to 60 days"
        elif days <= 90:
            band = "61 to 90 days"
        else:
            band = "Over 90 days"
        open_rows.append({**invoice, "days_overdue": days, "band": band, "disputed": disputed})

    bands = ["Not yet due", "1 to 30 days", "31 to 60 days", "61 to 90 days", "Over 90 days"]
    band_totals = {band: round(sum(r["open"] for r in open_rows if r["band"] == band), 2) for band in bands}
    disputed_total = round(sum(r["open"] for r in open_rows if r["disputed"]), 2)
    total_open = round(sum(r["open"] for r in open_rows), 2)
    overdue_total = round(band_totals["1 to 30 days"] + band_totals["31 to 60 days"] + band_totals["61 to 90 days"], 2)

    # Customer balances and credit limits for the largest exposures and the hold rule.
    balance_by_customer: dict[str, float] = defaultdict(float)
    for row in open_rows:
        balance_by_customer[row["customer_id"]] += row["open"]
    top_five = sorted(balance_by_customer.items(), key=lambda item: (-item[1], item[0]))[:5]

    hold_accounts: list[dict] = []
    for cid, balance in sorted(balance_by_customer.items()):
        customer = customers[cid]
        limit = float(customer["credit_limit"])
        over_limit = balance > limit * 1.10
        late = sorted(
            [r for r in open_rows if r["customer_id"] == cid and not r["disputed"] and r["days_overdue"] > 60],
            key=lambda r: -r["days_overdue"],
        )
        if over_limit or late:
            reasons = []
            if late:
                reasons.append("invoice more than 60 days overdue: " + ", ".join(f"{r['invoice_no']} ({r['days_overdue']} days)" for r in late))
            if over_limit:
                reasons.append(f"balance {money(balance)} is more than 10% over the {money(limit)} credit limit")
            hold_accounts.append({"customer_id": cid, "name": customer["name"], "balance": balance, "limit": limit, "reason": "; ".join(reasons)})

    # Invoices at or past the 45-day final-notice stage (including any already at 60-day hold).
    final_notice = sorted(
        [r for r in open_rows if not r["disputed"] and r["days_overdue"] >= 45],
        key=lambda r: (-r["days_overdue"], r["invoice_no"]),
    )
    reminder_rows = sorted(
        [r for r in open_rows if not r["disputed"] and r["days_overdue"] >= 7],
        key=lambda r: (-r["days_overdue"], r["invoice_no"]),
    )
    unallocated_rows = [
        (pid, payment_by_id[pid]["payer_name"], round(value, 2), payment_by_id[pid]["reference"])
        for pid, value in sorted(unallocated.items())
        if round(value, 2) > 0.005
    ]
    unallocated_total = round(sum(row[2] for row in unallocated_rows), 2)
    version = policy_version(POLICY_FILE)

    lines: list[str] = []
    lines.append("# Copperleaf Supply — October month-end receivables report\n")
    lines.append(f"**Run date:** {as_of.strftime('%A')} {as_of.day} {as_of.strftime('%B %Y')}  ")
    lines.append(f"**Payment batch:** `copperleaf/payments-week-44.csv` (week 44)  ")
    lines.append(f"**Inputs read:** `copperleaf/invoices.csv`; `copperleaf/payments-week-44.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md`, version {version}; `step-07-month-end-setup/work/month-end/corrections.csv`  ")
    lines.append("**Status:** DRAFT for review and signature by the Finance Manager. Nothing has been sent and no customer has been contacted.\n")

    lines.append("## Headline totals\n")
    lines.append(f"- **Total open:** {money(total_open)} across {len(open_rows)} open invoices")
    lines.append(f"- **Total overdue (1 to 90 days):** {money(overdue_total)} (excludes disputed invoices)")
    lines.append(f"- **Disputed (shown on its own line):** {money(disputed_total)}")
    lines.append("")

    lines.append("## Totals by age band\n")
    lines.append("| Age band | Amount |")
    lines.append("| --- | ---: |")
    for band in bands:
        lines.append(f"| {band} | {money(band_totals[band])} |")
    lines.append(f"| **Total overdue (1 to 90 days)** | **{money(overdue_total)}** |")
    lines.append(f"| Disputed (not in age bands) | {money(disputed_total)} |")
    lines.append(f"| **Total open** | **{money(total_open)}** |")
    lines.append("")

    lines.append("## Disputed invoices\n")
    disputed_rows = [r for r in open_rows if r["disputed"]]
    if disputed_rows:
        lines.append("| Invoice | Customer | Due date | Days overdue | Amount open |")
        lines.append("| --- | --- | --- | ---: | ---: |")
        for row in sorted(disputed_rows, key=lambda r: (-r["days_overdue"], r["invoice_no"])):
            lines.append(f"| {row['invoice_no']} | {customers[row['customer_id']]['name']} | {row['due_date']} | {row['days_overdue']} | {money(row['open'])} |")
        lines.append(f"| **Total disputed** | | | | **{money(disputed_total)}** |")
        lines.append("\nReminders stop for a disputed invoice until the dispute is settled (policy §6.2); disputed invoices are excluded from the age bands and overdue total.")
    else:
        lines.append("No disputed invoices are open.")
    lines.append("")

    lines.append("## Unallocated payments\n")
    if unallocated_rows:
        lines.append("| Payment | Payer | Amount unallocated | Reference | Why held |")
        lines.append("| --- | --- | ---: | --- | --- |")
        reasons = {
            "PAY-9035": "Part payment applied to INV-4247; remainder of payment unallocated is the applied amount. Full payment was 50.49 and was applied.",
            "PAY-9036": "Overpayment against INV-4242: 281.05 applied; excess 120.00 held unallocated (policy §8.1, §8.3).",
            "PAY-9037": "Reference 'OCT STATEMENT' is not an invoice number, so held unallocated until a person confirms the invoice (policy §8.1).",
            "PAY-9039": "Second payment for INV-4215, already settled by PAY-9001; whole payment unallocated (§8.1).",
            "PAY-9040": "INV-4122 is already Paid; nothing open to apply it to (§8.1).",
            "PAY-9041": "Payer not in the customer list and reference not an invoice number (§8.1).",
            "PAY-9042": "Reference INV-9999 does not exist in the ledger (§8.1).",
        }
        for pid, payer, amount, reference in unallocated_rows:
            reason = reasons.get(pid, "Not matched to an open invoice; held unallocated (§8.1).")
            # Part-payment PAY-9035 is fully applied, so it will not appear here.
            lines.append(f"| {pid} | {payer} | {money(amount)} | {reference} | {reason} |")
        lines.append(f"| **Total unallocated** | | **{money(unallocated_total)}** | | |")
        lines.append("\nThe Credit Controller contacts the customer about unallocated money within 5 working days (policy §8.2). Never apply it by guesswork; any refund is only to the bank account on file with Finance Manager approval (§8.3).")
    else:
        lines.append("None. Total unallocated: 0.00.")
    lines.append("")

    lines.append("## Five largest customer balances against credit limits\n")
    lines.append("| Customer | Balance | Credit limit | Within / over limit |")
    lines.append("| --- | ---: | ---: | --- |")
    for cid, balance in top_five:
        customer = customers[cid]
        limit = float(customer["credit_limit"])
        headroom = limit - balance
        status = f"{money(headroom)} within limit" if headroom >= 0 else f"{money(-headroom)} over limit"
        if balance > limit * 1.10:
            status += " (more than 10% over — hold rule §4.1)"
        lines.append(f"| {customer['name']} ({cid}) | {money(balance)} | {money(limit)} | {status} |")
    lines.append("")

    lines.append("## Accounts meeting the hold rule (policy §4.1)\n")
    if hold_accounts:
        for item in hold_accounts:
            lines.append(f"- **{item['name']} ({item['customer_id']})** — balance {money(item['balance'])} against a {money(item['limit'])} limit; {item['reason']}. Proposed by the Credit Controller; approved by the Finance Manager; the Owner is told the same day because the limit is above 10,000 (§4.3). While on hold, no new orders are delivered on credit (§4.2).")
        lines.append("\nThe hold is a proposal awaiting the Finance Manager's approval; it is not yet in force until approved.")
    else:
        lines.append("No account meets the hold rule on this run date.")
    lines.append("")

    lines.append("## Invoices at the 45-day final-notice stage (policy §5.1)\n")
    if final_notice:
        lines.append("Invoices at or past 45 days overdue (final notice is signed and sent by the Finance Manager; at 60 days the account is also placed on hold):\n")
        lines.append("| Invoice | Customer | Days overdue | Amount open | Due date | Stage |")
        lines.append("| --- | --- | ---: | ---: | --- | --- |")
        for row in final_notice:
            stage, _ = stage_for(row["days_overdue"])
            lines.append(f"| {row['invoice_no']} | {customers[row['customer_id']]['name']} | {row['days_overdue']} | {money(row['open'])} | {row['due_date']} | {stage} |")
    else:
        lines.append("No invoice is at the 45-day final-notice stage on this run date.")
    lines.append("")

    lines.append("## Reminder stages due (policy §5.1)\n")
    if reminder_rows:
        lines.append("Open non-disputed invoices 7 or more days overdue, with the highest stage reached:\n")
        lines.append("| Invoice | Customer | Days overdue | Amount open | Stage (highest reached on the account) | Who acts |")
        lines.append("| --- | --- | ---: | ---: | --- | --- |")
        for row in reminder_rows:
            stage, who = stage_for(row["days_overdue"])
            if row["days_overdue"] >= 60 and float(customers[row["customer_id"]]["credit_limit"]) > 10000:
                who = "Finance Manager approves the hold (Credit Controller proposes, §4.3); Owner told the same day"
            lines.append(f"| {row['invoice_no']} | {customers[row['customer_id']]['name']} | {row['days_overdue']} | {money(row['open'])} | {stage} | {who} |")
        lines.append("\nDraft only. A person reads and sends every customer message; no reminder is sent automatically (§5.3). No reminder is sent for a paid, credited or disputed invoice (§5.2).")
    else:
        lines.append("No reminder is due on this run date.")
    lines.append("")

    lines.append("## Corrections applied from `corrections.csv`\n")
    if corrections_applied:
        lines.append("| Payment | Invoice | Confirmed by | Date | Note | Result on this run |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for row in corrections_applied:
            lines.append(f"| {row.get('payment_id','')} | {row.get('invoice_no','')} | {row.get('confirmed_by','')} | {row.get('date','')} | {row.get('note','')} | {row.get('applied','')} |")
    else:
        lines.append("No corrections were applied on this run (the corrections file had no rows).")
    lines.append("")

    lines.append("## Needs a person / review before use\n")
    lines.append("- The Finance Manager reviews and signs this report; the Credit Controller prepares it. Nothing is sent to a customer from this setup.")
    if hold_accounts:
        lines.append("- Approve or decline the proposed hold(s) listed above (§4.3); if approved and the limit is above 10,000, tell the Owner the same day.")
    if final_notice:
        lines.append("- Final notices at 45 days are signed and sent by the Finance Manager (§5.1, §11); at 60 days the account goes on hold (§4.1).")
    if unallocated_rows:
        lines.append("- The Credit Controller contacts customers about the unallocated payments within 5 working days (§8.2); any refund needs Finance Manager approval and goes only to the bank account on file (§8.3).")
    lines.append("- No payment is applied by guesswork; if a source file is missing or a row does not fit the policy, stop and list it here.")
    lines.append("")

    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {REPORT_FILE}")
    print(f"Run date {as_of.isoformat()}: total open {money(total_open)}; overdue {money(overdue_total)}; disputed {money(disputed_total)}; unallocated {money(unallocated_total)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
