# Lab 6: Timed 90-Minute Mock Take-Home Assessment

**Week 4 · Time: 90 minutes (Strict Timer!) · Tools: Claude Free + Browser SQLite / Google Colab**

## Why This Lab Matters for Claude Corps
After your application is reviewed, advancing candidates receive a **Take-Home Assessment**:
> *"Work through realistic tasks using AI tools, some of them technical."*

This mock assessment simulates that exact experience: **a realistic nonprofit problem, messy data, a time limit, and open use of AI tools—graded on accuracy, clarity, and human judgment.**

---

## Rules of the Simulation
1. Set a real **90-minute timer**.
2. You **may** use Claude Free, `sqliteonline.com`, and Google Colab—just like in a real AI-assisted take-home.
3. You **must** verify every number and every claim before you write it into your final submission.
4. Put all 3 parts of your final response into one clean Markdown or Google Doc file named `my_take_home_submission.md`.

---

## The Assessment Prompt

**Role:** You are a first-week AI Fellow placed at **Harborlight Community Pantry**.  
**Audience:** The Executive Director (non-technical, busy, cares deeply about community trust and donor accuracy).  
**Input Files:**
- `datasets/harborlight_pantry.db` (database)
- `datasets/messy_volunteer_signups.csv` (volunteer signups)

### Part 1: Quick Technical Data Check (35 minutes)
The Executive Director is meeting a local foundation program officer at 2:00 PM and asks you for **4 exact numbers** (and the SQL or Python you used to get them):
1. What was Harborlight's **average completed donation size** in `Winter Warmth` vs. `General Fund`?
2. Which **recurring donors** (`is_recurring = 1`) gave in **every single month** from July through November 2026 (all 5 months)? List their names and total 5-month giving.
3. In **November 2026**, how many **pounds of food per household** did Harborlight distribute on average?
4. Looking at `messy_volunteer_signups.csv`, how many **unique, ready-to-schedule adult volunteers** signed up for **Saturday Morning** (after cleaning shift label typos, dropping the test row, deduplicating, and excluding Youth under 18 who still need guardian waivers)?

### Part 2: Plain-English Executive Email (25 minutes)
Draft a crisp, 150-to-200-word email to the Executive Director summarizing:
- The 4 verified numbers above (in plain English—no SQL/Python jargon!).
- **1 data-quality warning** she should know before sharing numbers publicly (e.g., the refunded duplicate charge or duplicate donor record).
- **1 concrete recommendation** for November/December based on the data.

### Part 3: Human-in-the-Loop Architecture Memo (30 minutes)
A Board member just emailed the Executive Director suggesting:
> *"Why don't we plug an AI chatbot straight into our pantry website and email inbox so it automatically answers all neighbor food-safety questions, approves emergency utility aid, and emails tax receipts from our database without staff touching it?"*

Write a **1-page decision memo** (250–350 words) recommending a **responsible phased plan**:
1. **What to automate or AI-assist right now** (low risk, high time savings).
2. **What to keep human-in-the-loop** (and the specific risks if fully automated: food safety/allergies, PII privacy, unverified tax/billing records).
3. **One small, safe 2-week pilot** you would run first—and how you'd measure if it actually helped staff.

---

## When Your 90-Minute Timer Ends
Stop editing, take a 5-minute break, and grade yourself honestly using [`rubric.md`](rubric.md)!
