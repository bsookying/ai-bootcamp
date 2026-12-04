# Lab 2: Answering Nonprofit Board Questions with SQL (Zero Install)

**Week 2 · Time: ~4.5 hours · Tools: Free Browser SQLite (`sqliteonline.com`) + Claude Free**

## Why This Lab Matters for Claude Corps
The application asks which tools you're comfortable using (including **SQL**), and the take-home assessment includes realistic technical tasks using AI tools.

**Good news for beginners:** You do *not* need to memorize SQL syntax from scratch. You need to know how to:
1. Understand what tables and columns exist.
2. Ask Claude to help write clear SQL queries.
3. **Spot data traps** (like refunded transactions or duplicate people) so you don't hand the Board wrong numbers!

---

## Scenario
Harborlight Community Pantry's Executive Director has a Board meeting tomorrow and a grant report due Friday. She hands you the pantry's SQLite database: [`datasets/harborlight_pantry.db`](../../datasets/harborlight_pantry.db).

It has 3 tables:
- **`donors`**: `donor_id`, `full_name`, `email`, `donor_type`, `neighborhood`, `joined_date`
- **`donations`**: `donation_id`, `donor_id`, `donation_date`, `amount_usd`, `campaign`, `is_recurring`, `status`
- **`distributions`**: `dist_id`, `dist_date`, `neighborhood`, `households_served`, `pounds_food`, `volunteer_hours`

---

## Step 1: Open the Database in Your Browser (5 min, Zero Install)

1. Go to [sqliteonline.com](https://sqliteonline.com/) (free, runs right in your browser).
2. Click **File → Open DB** in the top-left menu.
3. Select `datasets/harborlight_pantry.db` from this repo.
4. On the left sidebar, you'll see the 3 tables: `donors`, `donations`, and `distributions`.

*(Optional alternative: if you have Python installed locally, you can also run queries from Python or use Google Colab.)*

---

## Step 2: Explore Before You Calculate (20 min)
Open [`starter_queries.sql`](starter_queries.sql) and run the first two exploration queries in `sqliteonline.com`:
- Look at all distinct values of `status` in `donations`. **Notice anything?** (Hint: remember Robert Klein's double charge from Lab 1!)
- Look at `donors` sorted by email. **Notice any duplicate person or missing emails?**

---

## Step 3: Answer the 5 Board & Grant Questions (2.5 hours)
Use Claude Free as your SQL pair-programmer! Tell Claude the exact table names and column names above, describe each question in plain English, run the SQL in `sqliteonline.com`, and verify the results.

1. **Total Net Donations**: How many *completed* donations did Harborlight receive, and what is the total dollar amount? *(Trap: exclude refunded rows!)*
2. **Top Campaign**: Which fundraising campaign (`General Fund`, `Back-to-School`, `Winter Warmth`) raised the most money, and how many gifts did each receive?
3. **Donations by Donor Type**: Break down total completed donations by `donor_type` (`Foundation`, `Local Business`, `Individual`). How many *unique* donors are in each group?
4. **The Duplicate Donor Trap**: Find the individual donor who appears under **two different `donor_id`s** with the same email (different capitalization!). What is their true combined total?
5. **Neighborhood Demand & Growth**:
   - Which neighborhood (`Harborview`, `Oakridge`, `Southside`) had the most households served and pounds of food distributed from July–November 2026?
   - Show the monthly trend (`2026-07` through `2026-11`) of `households_served` and `pounds_food`. By roughly what percentage did demand grow from July to November?

---

## Step 4: Verify Your Numbers! (15 min)
Never trust your first SQL query without double-checking. Compare your results against the ground-truth check below (or run `python labs/lab-02-sql-donor-insights/verify_answers.py` if you have Python).

<details>
<summary>Click to verify your exact answers</summary>

- **Q1 (Completed Donations):** `45` gifts totaling **`$23,990.00`** *(if you got 46 gifts / `$24,040.00`, you forgot `WHERE status = 'completed'`!)*
- **Q2 (By Campaign):**
  - `Winter Warmth`: 13 gifts — **`$8,885.00`**
  - `Back-to-School`: 8 gifts — **`$7,820.00`**
  - `General Fund`: 24 gifts — **`$7,285.00`**
- **Q3 (By Donor Type):**
  - `Foundation`: 2 donors — **`$12,500.00`**
  - `Local Business`: 4 donors — **`$8,650.00`**
  - `Individual`: 13 unique donors *(14 raw rows!)* — **`$2,840.00`**
- **Q4 (Duplicate Donor):** `Maria Lopez` (`donor_id=1`, `$375`) and `M. Lopez` (`donor_id=19`, `$400`) both use `maria.lopez@example.com` → **`$775.00` combined** (top individual donor!).
- **Q5 (Distributions Jul–Nov 2026):**
  - Total: **`2,904` households**, **`87,120` lbs of food**, **`1,471` volunteer hours**
  - Top neighborhood: **Southside** (`1,245` households, `37,350` lbs)
  - Monthly trend: `2026-07` (`482` households) → `2026-11` (`716` households) — a **`+48.5%` increase** heading into winter!

</details>

---

## Step 5: Write a 1-Page Grant Impact Brief (45 min)
Ask Claude to help turn your **verified numbers** (only the numbers you checked!) into a crisp 1-page Board & Grant Impact Brief (`my_grant_brief.md`) that includes:
- 3 headline numbers
- 1 key operational insight (e.g., Southside has the highest demand and winter demand is up 48.5%)
- 1 data-hygiene note for staff (the duplicate donor record and 2 donors missing emails)

## Deliverable
- `my_board_queries.sql` (your 5 working SQL queries)
- `my_grant_brief.md` (your verified 1-page summary — you will turn these exact metrics into a live web dashboard in **Lab 4**!)
