# 4-Week Sprint Curriculum (`~8–10 hours/week`)

This schedule is built for a complete beginner working alongside a job or classes. Every session ends with a **tangible output**—never passive video-watching.

> **Want a personal AI coach to walk you through every step?** Copy and paste the ready-made coach prompt in [AGY_COACH_PROMPT.md](AGY_COACH_PROMPT.md) into **Antigravity (AGY)**.
>
> **Golden Rule of This Sprint:** Never copy-paste AI output without verifying it. In every lab, your job is to act like a thoughtful junior teammate: let AI do the heavy lifting, check its math and edge cases yourself, and document where a human must stay in charge.

---

## Week 1: AI Fluency, Certificates & Human-in-the-Loop Judgment

### Why You're Learning This & How It Applies in the Real World
Anyone can type a casual question into an AI chat—that is **not** what gets people hired into AI roles. What real employers and nonprofits desperately need are people who know **where AI helps and where AI is dangerous**.

In the real world, a nonprofit inbox has routine questions mixed right next to a parent reporting a severe food allergy, a client accidentally emailing their Social Security number, or a frustrated donor who got double-charged. If someone blindly plugs AI into that inbox, people get hurt and trust is destroyed. Week 1 trains the #1 skill every AI team looks for: **structured prompting paired with human-in-the-loop judgment**—plus knocks out both required Anthropic Academy certificates early.

**Goal:** Finish both required Anthropic Academy courses and build your first real AI workflow with documented guardrails.

| Day | Time | Task | Deliverable |
| :--- | :--- | :--- | :--- |
| **Day 1** | 1.5 hr | Set up personal email, Claude Free, GitHub, and Anthropic Academy accounts. Open your [Progress Tracker Issue](submissions/README.md) and check eligibility on [checklist_tracker.md](application-kit/checklist_tracker.md). | Accounts + Progress Issue ready |
| **Day 2–3** | 3 hrs | Complete **Claude 101** on Anthropic Academy. Take brief notes on prompting habits that actually improved your outputs. | `Claude_101_Certificate.pdf` + screenshot in `submissions/` |
| **Day 4–5** | 3 hrs | Complete **AI Fluency** on Anthropic Academy. Pay special attention to evaluation, limitations, and human oversight. | `AI_Fluency_Certificate.pdf` + screenshot in `submissions/` |
| **Day 6–7** | 2 hrs | Complete [Lab 1: Messy Inbox Triage & Human-in-the-Loop Audit](labs/lab-01-ai-fluency-triage/README.md). | Completed `PROOF_OF_WORK.md` catching 3+ AI risks |

**Week 1 Checkpoint:** Both certificates saved, Lab 1 proof uploaded to [`submissions/week-1-certs-and-lab-01/`](submissions/week-1-certs-and-lab-01/PROOF_OF_WORK.md), and mentor tagged for Week 1 sign-off.

---

## Week 2: Practical Data Skills (SQL & Python — Zero Local Install Required)

### Why You're Learning This & How It Applies in the Real World
Nearly every organization—nonprofits, startups, and Fortune 500 companies alike—runs on **messy data** trapped in databases and spreadsheets. Donors get entered twice under slightly different emails, refunds sit in the same column as real donations, and volunteer signups have broken phone numbers and typos.

In the real world, you don't need to be a senior software engineer to solve this. **SQL** is how you ask a database clean questions (like *"How much did we actually raise after refunds?"*), and **Python** is how you clean a messy spreadsheet in 5 seconds instead of 3 hours by hand. With AI as your pair-programmer, even a complete beginner can use both—**as long as you know how to spot bad data and verify the math.** That exact skill is what separates people who "play with AI" from people who deliver real work (and pass technical take-home assessments).

**Goal:** Go from "I've never written SQL or Python" to answering real nonprofit questions with verified queries and a working data-cleaning script.

| Day | Time | Task | Deliverable |
| :--- | :--- | :--- | :--- |
| **Day 8–9** | 2.5 hrs | Start [Lab 2: Nonprofit Board Insights with SQL](labs/lab-02-sql-donor-insights/README.md). Load `harborlight_pantry.db` into free browser SQLite (`sqliteonline.com`) and run Queries 1–3. | First 3 SQL queries running and verified |
| **Day 10** | 2 hrs | Finish Lab 2 (Queries 4–5 + catching the duplicate donor trap) and write the 1-page Grant Impact Brief. | `my_board_queries.sql` + Grant Impact Brief |
| **Day 11–13** | 3.5 hrs | Complete [Lab 3: Cleaning Messy Volunteer Signups with Python](labs/lab-03-python-data-cleaner/README.md) in free **Google Colab**. | `clean_volunteers.csv` + `needs_human_review.csv` + script |
| **Day 14** | 1 hr | Review Week 2: write down 3 plain-English sentences explaining what SQL and Python are good for (for your recruiter call). | Week 2 `PROOF_OF_WORK.md` + mentor ping |

**Week 2 Checkpoint:** Both [`week-2-lab-02-sql`](submissions/week-2-lab-02-sql/PROOF_OF_WORK.md) and [`week-2-lab-03-python`](submissions/week-2-lab-03-python/PROOF_OF_WORK.md) signed off—you can honestly check **SQL** and **Python** on your application and back it up live.

---

## Week 3: Build & Ship Real Artifacts (Web Dashboard, Automation & How-To Guide)

### Why You're Learning This & How It Applies in the Real World
In the AI business, **showing beats telling**. Saying *"I'm interested in AI"* on a resume blends into the crowd; handing someone a **live public URL** of a dashboard you built—and a working workflow a non-technical teammate can actually use—puts you in the top 5% immediately.

In real nonprofit and operations jobs, two things happen all the time:
1. Leadership needs a clean, mobile-friendly **web page or dashboard** to show donors and grantmakers their impact (that's **HTML + GitHub Pages**).
2. Staff are drowning in repetitive manual copy-pasting between forms, spreadsheets, and email—*and* they stop using fancy tools the moment nobody explains how to run or pause them (that's **No-Code Automation + a Plain-English Staff How-To Guide**).

**Goal:** Build and publish real things a nonprofit staff member could actually use tomorrow.

| Day | Time | Task | Deliverable |
| :--- | :--- | :--- | :--- |
| **Day 15–17** | 4 hrs | Complete [Lab 4: Live Nonprofit Impact Dashboard](labs/lab-04-html-dashboard/README.md). Customize the HTML/CSS/JS dashboard with Claude and publish it free on **GitHub Pages**. | Live public URL (`https://<you>.github.io/...`) |
| **Day 18–19** | 3 hrs | Complete [Lab 5 (Part A): No-Code Intake Automation](labs/lab-05-nocode-automation-and-guide/README.md) using Google Forms + Google Sheets + a Claude-generated Apps Script (or Make/Zapier free tier). | Working automated intake sheet + alert screenshots |
| **Day 20–21** | 2 hrs | Complete [Lab 5 (Part B): Staff How-To Guide](labs/lab-05-nocode-automation-and-guide/README.md). Write a 1-page guide a non-technical coordinator can follow without calling you. | `my_staff_howto_guide.md` + Week 3 `PROOF_OF_WORK.md` |

**Week 3 Checkpoint:** You have shipped a **live site/dashboard**, an **automation**, an **AI project**, and a **how-to guide**—all verified in [`submissions/`](submissions/README.md) and ready for your resume and LinkedIn.

---

## Week 4: Mock Take-Home, Short Answers & Interview Readiness

### Why You're Learning This & How It Applies in the Real World
Knowing the skills is only half the game—the other half is **performing calmly under a real clock and communicating like a trusted teammate**.

In real hiring pipelines (including Claude Corps), you will face:
1. **A timed take-home assessment** where you have to combine messy data, AI tools, and clear writing under time pressure without making sloppy mistakes.
2. **Short written answers** where generic AI-sounding fluff gets rejected, while specific, honest human stories stand out.
3. **A workplace scenario interview** where there is no code at all—just real human tension (a teammate afraid AI will take their job, a boss rushing to upload private client data into a free chat, or competing requests with messy data). Practicing those conversations out loud *now* makes you calm and clear when it counts.

**Goal:** Simulate the real selection process, polish your application, and hit **Submit** weeks ahead of the February 28, 2027 deadline.

| Day | Time | Task | Deliverable |
| :--- | :--- | :--- | :--- |
| **Day 22–23** | 2.5 hrs | Take [Lab 6: 90-Minute Mock Take-Home Assessment](labs/lab-06-simulated-take-home/README.md) under a real timer, then grade yourself with the rubric. | Self-scored mock take-home (`__/20`) |
| **Day 24–25** | 2.5 hrs | Draft both ≤350-word short answers using [short_answers_workshop.md](application-kit/short_answers_workshop.md). Read them out loud to make sure they sound like *you*. | Final Short Answers 1 & 2 |
| **Day 26** | 1.5 hr | Update your resume (1 page, PDF) with your Week 1–3 projects + live dashboard URL + LinkedIn URL. | Updated `Resume.pdf` |
| **Day 27** | 1 hr | Final pre-flight check with [checklist_tracker.md](application-kit/checklist_tracker.md) and **submit your application** at `codepath.org/claude-corps`! | Application submitted early |
| **Day 28** | 1.5 hr | Practice the 25-min recruiter call and 20-min workplace scenario drills in [interview_scenario_prep.md](application-kit/interview_scenario_prep.md) with your mentor or AGY Coach. | Interview-ready + final sign-off |
