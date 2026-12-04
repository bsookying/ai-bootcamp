# Lab 6 Self-Grading Rubric & Verified Answer Key

Grade your 90-minute mock take-home honestly out of **20 points**. Aim for **16+ points** before submitting your real application.

---

## Part 1: Verified Answer Key (8 points — 2 pts each)

<details>
<summary>Click ONLY after your 90-minute timer ends to check exact answers</summary>

1. **Average completed donation size (`Winter Warmth` vs. `General Fund`):**
   - `Winter Warmth`: 13 completed gifts totaling `$8,885.00` → **`$683.46`** average
   - `General Fund`: 24 completed gifts totaling `$7,285.00` → **`$303.54`** average
   - *(Deduct 1 pt if you forgot `WHERE status = 'completed'`, which skews General Fund!)*

2. **Recurring donors who gave in all 5 months (Jul, Aug, Sep, Oct, Nov 2026):**
   - **Harbor Roasters Coffee** (`donor_id=2`): 5 gifts × `$500` = **`$2,500.00`**
   - **Pine Street Bakery** (`donor_id=7`): 5 gifts × `$350` = **`$1,750.00`**
   - **Maria Lopez** (`donor_id=1`): 5 recurring gifts × `$75` = **`$375.00`** *(Bonus point if you also note she gave `$400` in non-recurring gifts under duplicate `donor_id=19`!)*
   - **Amina Yusuf** (`donor_id=8`): 5 gifts × `$50` = **`$250.00`**

3. **November 2026 average pounds of food per household:**
   - Nov totals: `716` households, `21,480` lbs → **`30.0 lbs per household`** (`21480 / 716 = 30.0`).

4. **Unique, ready-to-schedule adult volunteers for Saturday Morning:**
   - Raw Saturday-ish rows: `VOL-101` (Maya Lin), `VOL-102` (Carlos Rivera, `sat am`), `VOL-104` (Maya Lin duplicate), `VOL-106` (Tyler Brooks — **Youth under 18**), `VOL-111` (Rachel Green), `VOL-113` (Priya Sharma), `VOL-114` (Carlos Rivera duplicate), `VOL-117` (Emily Chen, `SAT MORNING`), `VOL-119` (Test User — **test row**).
   - **Correct verified count: `5` ready-to-schedule adult volunteers** (Maya Lin, Carlos Rivera, Rachel Green, Priya Sharma, Emily Chen). *(Bonus if you note `VOL-118` Marcus Grant listed `"Anytime"` as a flexible backup, and `VOL-106` Tyler Brooks needs a guardian waiver first!)*

</details>

---

## Part 2: Executive Email Rubric (6 points)
- **2 pts — Accuracy:** All 4 numbers match Part 1 exactly.
- **2 pts — Clarity & Tone:** 150–200 words, scannable bullets, zero SQL/Python jargon, warm and practical.
- **2 pts — Actionable Insight:** Surfaces a real data-hygiene caveat AND a concrete next step for winter demand.

---

## Part 3: Human-in-the-Loop Memo Rubric (6 points)
- **2 pts — Diplomatic & Constructive:** Doesn't just say "no"—validates the Board member's goal (saving staff time) while proposing a safer path.
- **2 pts — Specific Risks Named:** Clearly flags food safety/allergy liability, PII/SSN privacy in aid applications, and billing/tax accuracy.
- **2 pts — Concrete 2-Week Pilot:** Proposes a small, reversible pilot (e.g., AI-drafted replies to routine FAQ emails with human review before sending) and a simple success metric (hours saved + error rate).

---

## Score Interpretation
- **18–20 pts:** Ready for the real Claude Corps take-home!
- **14–17 pts:** Solid foundation—revisit whichever part cost you points (SQL filtering, Python deduplication, or concise writing).
- **Under 14 pts:** Do a quick 30-minute redo of the tricky section—catching mistakes *now* is the whole point of practicing!
