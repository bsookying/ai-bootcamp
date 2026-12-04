# Claude Corps Launchpad

A free, 4-week, hands-on lab curriculum built for complete beginners preparing for the **Claude Corps Fellowship (Cohort 3)** — a 12-month, full-time, paid nonprofit fellowship ($85,000 + benefits) run by Anthropic and CodePath.

> **Rolling Deadline:** Applications close **February 28, 2027**, and are reviewed on a rolling basis (earlier is better). This 4-week sprint is designed so you finish with **both Anthropic Academy certificates, 4 real portfolio artifacts, practical HTML/SQL/Python/no-code fluency, and a complete application** ready to submit early.

---

## Who This Is For

- **Zero coding background required.** Every lab starts from scratch using plain English and **100% free tools** (Claude Free, Anthropic Academy, Google Colab, SQLite in the browser, Google Forms/Sheets, and GitHub Pages).
- You already use AI chat occasionally and want to turn that into **real, verifiable work**—building things, checking AI's mistakes, and knowing when a human needs to stay in the loop.

---

## The 4-Week Sprint Map

All 6 hands-on labs follow one realistic nonprofit partner: **Harborlight Community Pantry**, a neighborhood food pantry and mutual aid organization with messy spreadsheets, busy staff, and real community stakes.

| Week | Focus | Hands-On Labs & Official Prep | What You Walk Away With |
| :--- | :--- | :--- | :--- |
| **Week 1** | **AI Fluency & Human Judgment** | • Complete **AI Fluency** & **Claude 101** on Anthropic Academy<br>• [Lab 1: Messy Inbox Triage & Human-in-the-Loop Audit](labs/lab-01-ai-fluency-triage/README.md) | 2 official certificates + a real AI audit showing what worked, what failed, and where a human must stay involved |
| **Week 2** | **Practical Data (SQL & Python)** | • [Lab 2: Nonprofit Board Insights with SQL](labs/lab-02-sql-donor-insights/README.md)<br>• [Lab 3: Cleaning Messy Volunteer Signups with Python](labs/lab-03-python-data-cleaner/README.md) | Verified SQL queries on a real SQLite database + a working Python data-cleaning script in Google Colab |
| **Week 3** | **Build & Ship Real Artifacts** | • [Lab 4: Live Nonprofit Impact Dashboard (HTML + GitHub Pages)](labs/lab-04-html-dashboard/README.md)<br>• [Lab 5: No-Code Intake Automation & Staff How-To Guide](labs/lab-05-nocode-automation-and-guide/README.md) | A live public dashboard URL + a working no-code automation + a plain-English how-to guide |
| **Week 4** | **Apply & Interview Ready** | • [Lab 6: 90-Minute Mock Take-Home Assessment](labs/lab-06-simulated-take-home/README.md)<br>• [Application Kit & Interview Prep](application-kit/README.md) | Completed mock assessment, polished ≤350-word short answers, and 4 practiced workplace interview scenarios |

---

## How This Maps to the Claude Corps Application

| Application Requirement | Where You Build It Here |
| :--- | :--- |
| **Anthropic Academy Certificates** (*AI Fluency* + *Claude 101*) | Week 1 + [Application Checklist](application-kit/checklist_tracker.md) |
| **Experience: What you've built** *(site, app, automation, dashboard, AI project, how-to guide)* | Labs 1, 3, 4, and 5 |
| **Experience: Tools you're comfortable using** *(Python, SQL, HTML, no-code)* | Labs 2 (SQL), 3 (Python), 4 (HTML), 5 (No-Code) |
| **Short Answer 1 & 2** *(≤350 words each)* | [Short Answers Workshop](application-kit/short_answers_workshop.md) |
| **Take-Home Assessment** *(realistic tasks using AI tools, some technical)* | [Lab 6: Mock Take-Home Assessment](labs/lab-06-simulated-take-home/README.md) |
| **25-Min Recruiter Call & 20-Min Final Workplace Scenario** | [Interview & Scenario Prep](application-kit/interview_scenario_prep.md) |

---

## Quick Start & "Show Your Work" Setup (15 Minutes)

1. **Create your own private copy of this repo (Zero Git Commands Required):**
   - Click the green **"Use this template"** button at the top of GitHub → create a **Private** repo named `my-claude-corps-sprint` → add your mentor as a **Collaborator** (**Settings → Collaborators**).
   - Open the **Issues** tab → click **New issue** → choose **"4-Week Progress & Show-Your-Work Tracker"**. That single pinned Issue is your scoreboard for all 4 weeks!
   - Full browser-only instructions: [submissions/README.md](submissions/README.md) · For mentors: [MENTOR_GUIDE.md](MENTOR_GUIDE.md).
2. **Pick one personal email address** (not a `.edu` address) and use it everywhere: your Claude account, Anthropic Academy, GitHub, and your Claude Corps application.
3. **Create free accounts** (if you don't have them yet):
   - [Claude](https://claude.ai) (Free tier is plenty)
   - [Anthropic Academy](https://anthropic.skilljar.com) (for **AI Fluency** and **Claude 101**)
   - [GitHub](https://github.com) (free — used for your Progress Tracker & Week 3 live dashboard)
   - A Google account (for free **Google Colab**, **Google Forms**, and **Google Sheets**)
4. **Launch Your Personal AI Coach (Optional, Recommended):** Open [AGY_COACH_PROMPT.md](AGY_COACH_PROMPT.md) and paste the coach prompt into **Antigravity (AGY)** to be guided one step at a time through all 4 weeks.
5. **Open the Weekly Schedule**: Read [CURRICULUM.md](CURRICULUM.md) and start **Week 1, Day 1**.

---

## Repository Layout

```text
claude-corps-launchpad/
├── README.md                          # Start here
├── AGY_COACH_PROMPT.md                # Copy-paste prompt to turn Antigravity (AGY) into your step-by-step coach
├── CURRICULUM.md                      # Day-by-day 4-week study plan with real-world "Why" context
├── MENTOR_GUIDE.md                    # 5-minute weekly mentor review cheat sheet
├── .github/ISSUE_TEMPLATE/            # One-click 4-Week Progress Tracker Issue
├── submissions/                       # "Show Your Work" folders + PROOF_OF_WORK.md templates
├── datasets/                          # Realistic messy nonprofit datasets + SQLite DB builder
│   ├── pantry_inbox_messages.csv
│   ├── messy_volunteer_signups.csv
│   ├── seed_database.py
│   └── harborlight_pantry.db          # Pre-built SQLite database for Lab 2 & Lab 6
├── labs/
│   ├── lab-01-ai-fluency-triage/      # Week 1: Prompting & human-in-the-loop audit
│   ├── lab-02-sql-donor-insights/     # Week 2: Zero-install SQLite + SQL with Claude
│   ├── lab-03-python-data-cleaner/    # Week 2: Google Colab Python CSV cleaner
│   ├── lab-04-html-dashboard/         # Week 3: HTML/CSS impact dashboard + GitHub Pages
│   ├── lab-05-nocode-automation-and-guide/ # Week 3: Forms/Sheets automation + How-To Guide
│   └── lab-06-simulated-take-home/    # Week 4: Timed 90-min mock take-home + rubric
├── application-kit/
│   ├── README.md
│   ├── checklist_tracker.md           # Cohort 3 application tracker
│   ├── short_answers_workshop.md      # 350-word prompt worksheets & self-check
│   └── interview_scenario_prep.md     # Recruiter call + 20-min workplace scenario drills
└── docs/                              # Project documentation & session log (OKF v0.2)
```

---

## Official Links

- **Apply:** [codepath.org/claude-corps](https://codepath.org/claude-corps)
- **Program FAQ:** [anthropic.com/claude-corps/fellow](https://anthropic.com/claude-corps/fellow)
- **Questions / Accommodations:** `recruiting@claudecorps.org`
