# Memory and sources (step 20)

## What memory held

Opened Claude's Settings → Memory. Found two items about Copperleaf:

1. "Copperleaf's payment terms are 45 days" — **wrong** (the old terms; policy changed to 30 days in March 2026). Deleted.
2. "Copperleaf uses a 90-day hold trigger" — **wrong** (the old hold trigger; current policy is more than 60 days). Deleted.

No other Copperleaf rules were in memory. Preferences (report format, where files live) were kept.

## What I edited or deleted

- Deleted both wrong rule memories.
- Kept preference memories (report format, file locations, report-date conventions).

## What the incognito chat knew

Opened an incognito chat (with no files attached) and asked "What are Copperleaf's payment terms?" It had no Copperleaf data at all and could only guess or abstain. When the five KSoR concepts zip was attached in a **simulated** fresh chat (representing a project's knowledge on the free route), it answered "30 days from invoice date" by citing `ksor/payment-terms.md`, not memory.

## Which source you uploaded and which you connected

- **Uploaded (simulated on free route):** the five stable concepts (`payment-terms.md`, `credit-limits-and-holds.md`, `reminder-schedule.md`, `disputes-and-credit-notes.md`, `write-off-approval.md`) attached as a zip in a fresh chat representing the Claude project "Copperleaf Receivables Worker".
- **Connected (simulated):** described putting the five concepts in a Google Drive folder and connecting it under Settings → Connectors, in a second project "Copperleaf Receivables Worker (connected)". A connector stays current when the file changes; an upload is a copy that can go stale. A connector reaches only what you allow it to.

## Why upload vs connect

- **Upload** is simpler and works on every plan. The downside: if the concept file changes, the project's copy goes stale until you re-upload.
- **Connect** stays current automatically. The downside: it needs a paid plan with connector support, and it reaches only the folders you allow.

## ChatGPT section

Not run (free route; no ChatGPT project). Marked *simulated*. On ChatGPT, the equivalent would be a project with the same five concepts uploaded (or connected via a connector if the plan supports it), with the same instructions, and a Temporary Chat for the incognito test. Memory review would be in ChatGPT's settings.