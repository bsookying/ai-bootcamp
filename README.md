# AI Agent Builder Bootcamp *(Featuring Happy Cooper's Road to Claude Corps)*

## Start Here (~2 min): Watch Episode 0 — Happy Cooper's Road to Claude Corps

Before reading or clicking anything else, hit play on our **2-minute 23-second Episode 0 Trailer** to hear **Happy Cooper's** story and see how this free bootcamp works:

[![Watch Episode 0 — Happy Cooper's Road to Claude Corps](./assets/start-here-video-cover.png)](https://youtu.be/lAUQLlpouUo)

* **Watch on YouTube (1-Click):** **[Episode 0: Road to Claude Corps — Breaking Into AI by Doing](https://youtu.be/lAUQLlpouUo)** *(2:23 — replace link once new Ep 0 upload is live)*
* **Offline Audio Backup (Updated Ep 0):** [`Build_AI_Agents_with_a_Terminal_Coach.m4a`](./Build_AI_Agents_with_a_Terminal_Coach.m4a)
* **Series Summary:** [`tracks/claude-corps/video-series/SERIES_SUMMARY.md`](./tracks/claude-corps/video-series/SERIES_SUMMARY.md)
* **Why start here?** In just over 2 minutes, you'll hear why Happy Cooper is learning AI **by doing in public** for Anthropic & CodePath's **Claude Corps** fellowship—and how you can clone this exact repo to build right alongside him.

---

Welcome! This repository is a **self-paced, AI-coached bootcamp** designed to take you from *"I've been messing around with AI and love it"* to **shipping real, verifiable AI work**—whether you're aiming for:
1. **The 4-Week Claude Corps Fellowship Sprint ([`tracks/claude-corps/`](./tracks/claude-corps/README.md)):** 100% free, zero-install hands-on prep for Anthropic & CodePath's **$85,000/year paid nonprofit AI fellowship** (Cohort 3 rolling deadline: **February 28, 2027**).
2. **The General AI Agent Builder Track (Phases 0–3):** Build a 50-line agent from scratch, connect **MCP (Model Context Protocol)** tools, add evals & guardrails, and ship a 3-project portfolio for a **full-time job**, **freelancing**, or **content creation**.

You don't need a computer science degree or prior coding experience. You just need curiosity, this repository, and **Antigravity** (if you're on **Google AI Pro**, you already have **both Gemini and Claude models** built right in—no separate Claude subscription needed!).

---

## How to Start (Step-by-Step, Zero Assumptions)

### Step 0 (Warm-Up Lab — ~5 min, Zero Code!): Map the Bootcamp in Google NotebookLM
Before you even touch a terminal, let's build your **visual big-picture map** using **Google NotebookLM** (free with any Google account):

1. Go to [notebooklm.google.com](https://notebooklm.google.com/) and click **Create new** → name your notebook **`AIBootcamp`**.
2. Copy **all the text from this `README.md`** page (tip: click the **`Raw`** button near the top right of this file on GitHub, press `Ctrl+A` / `Cmd+A` to select all, and `Ctrl+C` / `Cmd+C` to copy).
3. Back in NotebookLM, click **Add sources** → choose **Copied text** → paste everything in and click **Insert**.
4. In NotebookLM's **Studio** panel, click **Mind Map**.
   * **Why a Mind Map first?** When you're learning something brand new, staring at a wall of text can feel overwhelming. A Mind Map lets your brain see the **entire journey at once**—where you're starting, where you're going, and how every phase connects. Even better: you can **click any branch to zoom in** and immediately chat with NotebookLM about just that topic!
5. **Explore & Prove It (Lab 0 Exercise):** Click one Mind Map branch that sparks your curiosity, chat with it for 60 seconds, and try at least one other Studio option (like **Audio Overview** podcast mode or **Study Guide**). Once you clone your repo in Step 2 below, you'll drop 3 quick bullets on what you discovered into `proof/phase0-notebooklm-mindmap.md` to earn your first verified `[PASS]`!

---

### Step 1 (~1 min): Create Your Own Private or Public Copy on GitHub
Click the green **"Use this template"** button at the top right of this GitHub page → **"Create a new repository"** → name it `ai-bootcamp` (Private or Public—your choice!).
* **Why do this first?** It gives you *your own* clean copy where you can save your personal profile, learning journal, and projects without mixing them with anyone else's.

### Step 2 (~3 min): Download It & Open the Folder in Antigravity (or Claude Code)
New to opening folders or using a terminal? No worries—here is the exact click-by-click path:
1. **Download ("clone") your new repo** using the quick copy-paste commands in [First-Time Setup & Portability](#first-time-setup--portability) right below (~2 min).
2. **Open that folder in Antigravity:** Launch **Antigravity** → click **File → Open Folder** → select your new `ai-bootcamp` folder inside `projects/` (~1 min).
   * *(Optional: if you already have Anthropic's standalone **Claude Code** CLI, `CLAUDE.md` is included too—just type `claude` in that folder, though no separate subscription is required!)*

### Step 3 (~5 min): Paste Your First Prompt (Here's What Will Happen)
Before you paste anything, here is **what this prompt does** and **what you should expect to see**:
* **What it does:** It tells Antigravity (or Claude Code) to read our coaching manual (`AGENTS.md`) and switch into **Bootcamp Coach Mode**—plain English, high context, zero jargon.
* **Expected result:** Your AI coach will greet you, briefly explain the main AI career lanes (**Full-Time Job Stability**, **Freelancing**, **Content Creation**, or **Hybrid**), and ask you **1–2 simple questions at a time** (never a giant intimidating survey). By the end of a relaxed 5-minute chat, it will automatically create your personalized plan in `docs/my-profile.md` and walk you smoothly into Phase 1.

Now go ahead and **copy and paste the kickoff prompt for your track** into the chat:

* **Option A — 4-Week Claude Corps Fellowship Sprint (Complete Beginners / Follow Happy Cooper):**
  ```text
  Read AGENTS.md and start my 4-Week Claude Corps Sprint.
  ```
  *(Want to track your progress with a mentor? Open the **"4-Week Claude Corps Progress & Show-Your-Work Tracker"** Issue on GitHub — see [`tracks/claude-corps/submissions/README.md`](./tracks/claude-corps/submissions/README.md) and [`MENTOR_GUIDE.md`](./tracks/claude-corps/MENTOR_GUIDE.md).)*

* **Option B — General AI Agent Builder Bootcamp (Phases 0–3):**
  ```text
  Read AGENTS.md and start my AI Bootcamp from Phase 0.
  ```

---

## How Every Phase Works (The 4-Step Interactive Loop)

Instead of passively watching 30 hours of videos, every phase in this bootcamp follows the same **4-Step Interactive Loop**—connecting **Google NotebookLM** (away from your desk) with **Antigravity / Claude Code** (at your keyboard):

```mermaid
flowchart LR
    A["1. MAP & LISTEN (~10 min)<br/>Add phase doc to NotebookLM (AIBootcamp)<br/>Mind Map + Audio Overview on commute"] --> B["2. BUILD TOGETHER (~15-60 min)<br/>Antigravity or Claude Code<br/>One micro-step at a time + plain-English Why"]
    B --> C["3. TEACH IT BACK (~5 min)<br/>Coach asks 2-3 real-world scenarios<br/>Explain in your own words -> PASS in log.md"]
    C --> D["4. PROVE & PORT (~2 min)<br/>Save proof/ receipt -> check_progress.py<br/>git push -> Portable anywhere!"]
    D --> A
```

---

## What You'll Build & Learn

This bootcamp is organized into **4 clear phases** (plus **Everyday AI Habits**) so you never feel lost or stuck in "tutorial hell":

| Phase | Focus | Est. Time | What You Walk Away With |
| :--- | :--- | :--- | :--- |
| **Phase 0** | **Pick Your Lane & Day-0 Glossary** | **~20 min** | Clarity on your track (**Full-Time Job**, **Freelancing**, **Content Creation**, or **Hybrid**) saved in `docs/my-profile.md`, plus plain-English 5-part cards for `.env`, Git, APIs, MCP, and more ([`docs/00b-setup-and-glossary.md`](./docs/00b-setup-and-glossary.md)). |
| **Phase 1** | **Folders, AI Rules, Portability & OKF** | **~45 min** | A clean `projects/` setup, **Global vs. Project Rules**, **GitHub portability** (switch computers in 3 commands), **OKF** AI-efficient docs, and a live **Gemini ↔ Claude model handoff** inside Antigravity. |
| **Phase 2** | **How Agents Actually Work** | **~4–6 hrs** *(split over 1 wk)* | Hands-on mastery of the real building blocks: a **50-line agent from scratch** (no black-box magic), **MCP (Model Context Protocol)** tools, and the **Production Trio** (Evals, Guardrails, Tracing). |
| **Phase 3** | **The Portfolio Factory** | **~2–4 wks** *(5–8 hrs/wk)* | **3 real-world portfolio projects** (not generic "chat with a PDF" clones), graded against a **10-Point Portfolio Readiness Scorecard** with demo videos, diagrams, and eval metrics. |
| **Bonus** | **Everyday AI Habits & Productivity** | **~15 min setup** | Practical daily playbooks + **recurring AI tasks** (like a scheduled Gemini AI Job Scout & morning learning recap) to build real AI habits every day ([`docs/05-ai-personal-productivity.md`](./docs/05-ai-personal-productivity.md)). |
| **Mastery** | **NotebookLM & Proof of Work** | **~10 min / phase** | Turn your docs into commute-friendly **Google NotebookLM** podcasts, pass the **Teach-It-Back Gate** in your own words, save `proof/` receipts, and run `python scripts/check_progress.py` ([`docs/06-notebooklm-and-proof-of-work.md`](./docs/06-notebooklm-and-proof-of-work.md)). |
| **Fast Track** | **4-Week Claude Corps Fellowship Sprint** | **4 wks** *(8–10 hrs/wk)* | 100% free, zero-install hands-on sprint for **Claude Corps Cohort 3** (deadline Feb 28, 2027): 6 realistic nonprofit labs (AI Fluency/HITL, SQL, Python/Colab, HTML/GitHub Pages Dashboard, No-Code Automation, 90-Min Mock Take-Home), Application Kit, Mentor Guide, and GitHub Progress Issue ([`tracks/claude-corps/`](./tracks/claude-corps/README.md)). |

---

## Why This Repo Is Structured Like This

Most beginners get stuck because they:
1. Watch 30 hours of YouTube tutorials without building anything end-to-end.
2. Keep messy folders full of half-finished scripts they forget about a week later.
3. Have to re-explain their project to their AI assistant every time they start a new chat.

This repo solves all three by combining **guided hands-on building** with **Open Knowledge Format (OKF)** documentation in `docs/`. Every time you finish a session, you update your `docs/log.md`—so tomorrow, Antigravity or Claude Code picks up right where you left off.

---

## Repository Map

* [`Build_AI_Agents_with_a_Terminal_Coach.m4a`](./Build_AI_Agents_with_a_Terminal_Coach.m4a) — **Start Here Voice Overview (~2 min):** A quick, plain-English audio walkthrough of what you'll build in this bootcamp.
* [`AGENTS.md`](./AGENTS.md) — **Your Coaching Playbook (for Antigravity).** A *playbook* is simply a step-by-step instruction manual written in plain English—just like a coach's playbook in sports—that tells your AI *how* to mentor you, what rules to follow, and what order to teach each phase.
* [`CLAUDE.md`](./CLAUDE.md) — **Claude Code's Auto-Loader.** Claude Code automatically reads this file on startup and points straight to `AGENTS.md`, so both tools follow the exact same coaching playbook seamlessly.
* [`prompts/start-bootcamp.md`](./prompts/start-bootcamp.md) — The Day-1 kickoff prompt + handy copy-paste prompts for resuming sessions, wrapping up your OKF log, and asking for plain-English explanations.
* [`docs/index.md`](./docs/index.md) — Progressive-disclosure map of all bootcamp guides (OKF format).
* [`docs/log.md`](./docs/log.md) — Your chronological learning & build journal.
* [`templates/`](./templates/) — Ready-to-use starter files for OKF concept docs, your personal profile, and recruiter-ready project READMEs.
* [`proof/`](./proof/) — Tangible receipts proving you completed each phase (NotebookLM takeaways, real agent run logs, live portfolio links).
* [`scripts/check_progress.py`](./scripts/check_progress.py) — Automated Python progress checker that verifies your OKF docs, `.env` safety, phase receipts, and Claude Corps lab submissions (`--claude-corps`).
* [`tracks/claude-corps/`](./tracks/claude-corps/README.md) — **4-Week Claude Corps Fellowship Sprint** (6 hands-on nonprofit labs, real messy CSV & SQLite datasets, `AGY_COACH_PROMPT.md`, `MENTOR_GUIDE.md`, `submissions/` proof-of-work templates, and Cohort 3 Application/Interview Kit).
* [`projects/`](./projects/) — Where your hands-on labs and portfolio projects live.

---

## First-Time Setup & Portability

### Why We Set It Up This Way (The Portability Superpower)
Instead of saving random files on your Desktop, we keep everything inside a clean `projects/` folder synced to **your GitHub account**. That makes your entire bootcamp **100% portable**:
* Work on a **Windows PC** today and switch to a **MacBook** tomorrow? Run `git clone` (first time) or `git pull` (after that) and **pick up the exact minute you left off in under 30 seconds**.
* Laptop crashes or you get a new computer? Your code, your AI coaching rules, and your entire OKF learning journal (`docs/my-profile.md` & `docs/log.md`) are all safely backed up in GitHub.

### Step-by-Step Clone Commands
1. **Open your terminal:**
   * **On Windows:** Press the **Windows key**, type `PowerShell`, and press Enter.
   * **On Mac:** Press **Command (`⌘`) + Space**, type `Terminal`, and press Enter.
2. **Copy and paste these commands** (replace `YOUR_USERNAME` with your GitHub username):

```bash
# 1. Create one clean home folder for all your AI projects ("mkdir" = make directory)
mkdir -p ~/projects

# 2. Move into that folder ("cd" = change directory)
cd ~/projects

# 3. Download YOUR copy of the bootcamp from GitHub
git clone https://github.com/YOUR_USERNAME/ai-bootcamp.git

# 4. Step inside the newly downloaded folder
cd ai-bootcamp
```

### What to Expect, How to Prove Setup Worked & What to Do Next

* **How you know it worked:** You'll see a short message like `Cloning into 'ai-bootcamp'... done.`, and your terminal prompt will now end with `ai-bootcamp` (meaning you're inside your new project folder).
* **Prove your setup worked (5 seconds):** Run our built-in checker right in that terminal:
  ```bash
  python scripts/check_progress.py    # use python3 on Mac
  ```
  It automatically verifies that **Git**, **Python 3.10+**, your **clean `projects/` folder**, **`.env` safety**, and **your own GitHub template copy** (`YOUR_USERNAME/ai-bootcamp`) are all `[PASS]`—giving you instant proof you nailed Day-0 Setup!
* **What to do next:**
  1. **Open the folder in Antigravity:** Launch **Antigravity** → click **File → Open Folder** → pick `projects/ai-bootcamp`. *(Or if you want to start in **Claude Code**, just type `claude` right here in this terminal and press Enter.)*
  2. **Paste your kickoff prompt:**
     ```text
     Read AGENTS.md and start my AI Bootcamp from Phase 0.
     ```
  3. **Follow your coach:** Your AI coach will greet you in plain English, ask 1–2 quick questions about your goals, create your personalized `docs/my-profile.md`, and guide you step-by-step from there—no guessing required!
