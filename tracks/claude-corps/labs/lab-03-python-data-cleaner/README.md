# Lab 3: Cleaning Messy Volunteer Signups with Python (Google Colab)

**Week 2 · Time: ~3.5 hours · Tools: Free Google Colab + Claude Free / Antigravity (Zero Local Install)**

[![Open Starter in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bsookying/ai-bootcamp/blob/main/tracks/claude-corps/labs/lab-03-python-data-cleaner/lab03_starter.ipynb) **Starter Notebook** *(zero file upload — pulls the CSV straight from GitHub!)*  
[![Open Solution in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bsookying/ai-bootcamp/blob/main/tracks/claude-corps/labs/lab-03-python-data-cleaner/lab03_solution.ipynb) **Verified Solution Notebook** *(peek only after trying it yourself!)*

## Why This Lab Matters for Claude Corps
Nonprofits live in messy CSV spreadsheets. Being able to open **Google Colab** (free in your browser), pair-program a short Python script with Claude, and turn a messy file into a clean sheet + a **"needs human review"** list is a superpower—and one of the most common tasks in AI fellowships and technical take-homes.

---

## Scenario
Harborlight's volunteer signup form exported [`datasets/messy_volunteer_signups.csv`](../../datasets/messy_volunteer_signups.csv) (20 rows). Before the coordinator can email Saturday's shift list, the file has real-world problems:
- Messy names with extra spaces or ALL CAPS (`"  SAMANTHA   COLE"`, `"carlos rivera"`)
- Duplicate signups with different email capitalization (`MAYA.LIN@EXAMPLE.COM` and `maya.lin@example.com`; `carlos.r@example.com` twice)
- Inconsistent shift labels (`sat am`, `SAT MORNING`, `Saturday Morning`, `Thurs PM`, `Tue AM`)
- Inconsistent phone formats (`(206) 555-0142`, `206.555.0188`, `2065550199`, `555-0163` missing area code, `not provided`)
- A fake staff test row (`VOL-119`, `Test User`, `test@test.com`)
- **Human-in-the-loop rows** that should NOT be auto-scheduled without a person checking them:
  - Youth volunteers under 18 (`VOL-106`, `VOL-115`) — need guardian waivers!
  - Missing shift preference (`VOL-109`)
  - Missing email (`VOL-108`) — prefers text!

---

## Step-by-Step Instructions

### Step 1: Open Google Colab & Upload the CSV (10 min)
1. Go to [colab.research.google.com](https://colab.research.google.com/) and click **+ New notebook**.
2. On the left sidebar, click the **Folder icon (Files)**, then click the **Upload** button and upload `datasets/messy_volunteer_signups.csv`.

### Step 2: Run the Starter Script (15 min)
1. Open [`starter_clean_signups.py`](starter_clean_signups.py) in this repo, copy its code, and paste it into a Colab code cell.
2. Press **Shift + Enter** (or the Play button) to run it.
3. Read the printed output! Even if you've never written Python before, notice how readable each step is.

### Step 3: Upgrade the Script with Claude (2 hours)
Paste `starter_clean_signups.py` and the first 10 rows of `messy_volunteer_signups.csv` into **Claude Free**, and ask Claude to help you add each feature **one at a time** (don't ask for everything at once—test after each change!):

1. **Normalize names & emails**: Trim whitespace, collapse double spaces (`"  SAMANTHA   COLE"` → `"Samantha Cole"`), lowercase all emails.
2. **Standardize shift names**: Map `sat am` / `SAT MORNING` → `Saturday Morning`, `Thurs PM` → `Thursday Afternoon`, `Tue AM` / `tuesday morning` → `Tuesday Morning`.
3. **Standardize 10-digit US phone numbers**: Format as `(206) 555-0142`. If a phone has only 7 digits (`555-0163`) or `"not provided"`, keep it flagged instead of inventing an area code!
4. **Drop the staff test row** (`test@test.com`) and **deduplicate by lowercase email** (keeping the first signup and printing which duplicate IDs were removed).
5. **Split into TWO output files (Human-in-the-Loop!)**:
   - `clean_volunteers.csv` — Ready to schedule right away.
   - `needs_human_review.csv` — Rows with a `review_reason` column explaining *why* a human coordinator needs to look (e.g., `Youth under 18 (needs guardian waiver)`, `Missing shift preference`, `Missing email (contact by text)`, `Incomplete phone number`).

### Step 4: Inspect Both Output CSVs by Eye (30 min)
Download both `clean_volunteers.csv` and `needs_human_review.csv` from Colab and open them in Google Sheets or Excel.
- Count the rows: `removed test (1) + removed duplicates (2) + clean + needs_review` should equal **`20`**!
- Check: Did your script accidentally drop `Devon Washington` (`VOL-108`) just because his email was blank? *(Classic beginner bug when deduplicating by email — make sure empty emails are NOT treated as duplicates of each other!)*

---

## Self-Check Numbers

<details>
<summary>Click to verify your row counts after finishing Step 4</summary>

Out of **20** raw rows:
- **1** test row removed (`VOL-119`)
- **2** duplicate signups removed (`VOL-104` Maya Lin, `VOL-114` Carlos Rivera)
- **17** unique real volunteers remaining:
  - **12** ready-to-schedule adults in `clean_volunteers.csv` (or 11 if you also flag `VOL-116` missing phone / `VOL-118` `"Anytime"` — either choice is great as long as you document your rule!)
  - **5–7** flagged rows in `needs_human_review.csv` (including both Youth under 18 `VOL-106` & `VOL-115`, missing shift `VOL-109`, missing email `VOL-108`, and 7-digit phone `VOL-107`).

</details>

---

## Deliverable
- Your upgraded `clean_signups.py` (or `.ipynb` Colab notebook)
- `clean_volunteers.csv` and `needs_human_review.csv`
- A 3-bullet note explaining **one bug or edge case you caught** while testing your script.
