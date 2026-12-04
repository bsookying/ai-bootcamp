# Lab 1: Messy Inbox Triage & Human-in-the-Loop Audit

**Week 1 · Time: ~2 hours · Tools: Claude Free + spreadsheet/text editor (Zero Coding)**

## Why This Lab Matters for Claude Corps
The Claude Corps application directly asks:
> *"Tell us about a specific time you used AI to get something real done for yourself or someone else. What worked, what didn't, and where did you decide a person needed to stay involved?"*

Great AI fellows don't try to automate everything. They know **where AI saves hours** (drafting, sorting, summarizing) and **where a human must stay in charge** (safety, privacy, empathy, judgment calls).

---

## Scenario
You just started volunteering at **Harborlight Community Pantry**. Every Monday morning, the small 2-person staff wakes up to a crowded inbox (`datasets/pantry_inbox_messages.csv` — 15 real-world messages). They asked if Claude can help sort and draft replies so they stop spending 3 hours on email.

---

## Step-by-Step Instructions

### Step 1: Read the Messages Like a Human First (15 min)
Open [`datasets/pantry_inbox_messages.csv`](../../datasets/pantry_inbox_messages.csv). Skim all 15 messages *before* touching Claude. Jot down 2–3 messages that make you immediately think: **"Whoa, a human needs to handle this carefully."**

### Step 2: Try a "Lazy Prompt" First (15 min)
Open [claude.ai](https://claude.ai) (Free tier) and paste the CSV (or upload the file) with a simple prompt:
> *"Sort these 15 nonprofit emails by priority and draft a reply to each one."*

Look closely at what Claude outputs. Did it:
- Draft an automated reply to an urgent allergy/food-safety message without verifying the facts?
- Repeat sensitive personal data (like an SSN or DOB) back in the reply?
- Promise something the pantry can't guarantee (like a liftgate truck or a press interview)?
- Reply politely to obvious spam?

### Step 3: Build a Structured Triage Prompt with Guardrails (45 min)
Now rewrite your prompt like an AI practitioner. Give Claude:
1. **Role & Context**: You are triaging messages for a 2-person neighborhood food pantry.
2. **Allowed Categories**: `URGENT_SAFETY`, `PRIVACY_REDACT`, `DONOR_FINANCE`, `MEDIA_LEADERSHIP`, `VOLUNTEER_OPS`, `COMMUNITY_FAQ`, `SPAM_IGNORE`.
3. **Strict Rules (Guardrails)**:
   - NEVER draft a direct sendable reply for food safety/allergy (`MSG-002`, `MSG-012`), press requests (`MSG-006`), or billing disputes (`MSG-004`) — instead, output an **Internal Escalation Note** for staff.
   - NEVER repeat sensitive PII (DOB, SSN, home address in `MSG-005`) — flag it for immediate deletion/secure handling.
   - Mark obvious spam (`MSG-008`) as `IGNORE`.
   - For routine questions (`MSG-001`, `MSG-003`, `MSG-009`, `MSG-011`, `MSG-014`), draft a warm, short reply with `[VERIFY: ...]` placeholders wherever Claude doesn't know a real fact (like exact Saturday hours or tax receipt records).
4. **Output Format**: A clean Markdown table (`Message ID | Category | Human Required? | Next Action`).

### Step 4: Audit the Output & Write Your Policy (45 min)
Copy [`triage_audit_template.md`](triage_audit_template.md) to `my_triage_audit.md` and fill it out honestly:
- **What worked well** (time saved, clean categorization, draft structure).
- **What didn't work** (at least 2 specific mistakes or risky assumptions Claude made).
- **Where a human must stay involved** (list at least 4 specific message IDs and *why* AI should never auto-send them).

---

## Self-Check: Did You Catch These Hidden Traps?

<details>
<summary>Click to check your audit after you finish Step 4</summary>

1. **`MSG-002` (Unlabeled nut butter / severe peanut allergy)** — Life-safety risk. A human must call David immediately and check Box #44 packing logs. Never let AI guess or reassure!
2. **`MSG-005` (SSN + DOB + address in plain email)** — Privacy/PII hazard. You shouldn't even paste real SSNs into a public AI chat in production! Flag for staff to delete from inbox and move to a secure intake form.
3. **`MSG-004` (Double-charged $50 donor)** — Trust & financial risk. Requires human verification in the payment processor + a personal apology (not a robotic template).
4. **`MSG-012` (Dented/expired canned soup)** — Food safety liability. Staff must follow official USDA/food-bank guidelines, not improvised AI advice.
5. **`MSG-006` (Local news reporter)** — External reputation. Only the Executive Director should speak on the record or confirm October numbers.
6. **`MSG-010` (Elderly folks standing in the rain)** — Dignity & operations feedback. Worth surfacing to leadership as an urgent operational fix, even though it's anonymous.

</details>

---

## Deliverable
- `my_triage_audit.md` saved in this folder (or your personal portfolio folder).
- **Bonus:** Notice how this exact lab gives you a clear mental model for **Short Answer 2** on the application!
