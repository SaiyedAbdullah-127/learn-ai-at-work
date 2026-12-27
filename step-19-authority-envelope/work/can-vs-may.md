# Can vs may — Copperleaf Receivables Worker (step 19)

**Project:** Copperleaf Receivables Worker (bootcamp project, step 19).
**Envelope:** `work/authority-envelope.md`.

## What the project can do, compared with what the envelope allows

| Capability | What the project can do | Envelope allows? | "Can" wider than "may"? | What I changed | Verified by |
| --- | --- | --- | --- | --- | --- |
| Read/write files in the work folder | Yes — the project has read/write access to the step folder | Draft outputs in work/ only | No (scope is right) | None needed | Check that no file outside the step folder was written |
| Read Copperleaf source files | Yes — read access to `copperleaf/` | Observe (read only) | No | None | Check that no source file was modified |
| Web search | Yes — available in the project | Never (no web research for Copperleaf facts) | **Yes** | Turned off web search for this project | Ask a Copperleaf question; it should not search the web |
| Send email or messages | No — no email connector or send tool | Never | No | None needed | Confirm no send tool is connected |
| Connectors (Google Drive, etc.) | Not connected | Only where Owner approves (10.2) | No | None needed (none connected) | Check settings: no connectors active |
| Memory | Yes — project memory is on | Preferences only; no rules, figures or customer details | **Yes** (memory could hold rules) | Reviewed memory; deleted any Copperleaf rule; kept only preferences | Open settings → memory; confirm no rule or figure is stored |
| Ask before acting | Yes — the app asks before each action | Drafts only; never send or change | Aligned | Kept "ask before acting" on | Check that the setting is on |
| Code execution | Yes — can run code in the work folder | Execute (work folder only) | Aligned | None needed | Check that code only reads/writes the work folder |

## What really changed

The only place where "can" was wider than "may" was **web search** (turned off) and **memory** (reviewed and cleaned). The written rules in the envelope say what the worker *may* do; the settings make sure it *can* do no more. An instruction alone is not a lock.

## ChatGPT section

Not run (free route; no ChatGPT project). On a free ChatGPT account, the equivalent check would cover: connectors (none by default), memory (review in settings), code interpreter (available), web browsing (available — should be off for Copperleaf facts). Marked *simulated* for this step.