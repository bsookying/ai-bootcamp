---
type: Guide
title: Phase 1 — Project Folders & Open Knowledge Format (OKF)
description: Plain-English guide to organizing your coding projects cleanly and using OKF documentation so both humans and AI agents can work at peak speed.
tags: [phase-1, okf, documentation, project-structure, workspace-hygiene]
timestamp: 2026-11-27T07:27:00-08:00
---

# Phase 1 — Project Folders & Open Knowledge Format (OKF)

Before we write a single line of agent code, we're going to set up two habits that instantly separate hobbyists from professional AI builders:

1. **Clean Project Folders** (so your computer never turns into a graveyard of `test2_final_v3.py` files on your Desktop).
2. **Open Knowledge Format (OKF)** (a simple documentation system that gives both *you* and *Antigravity* instant, reliable memory of everything you build).

---

## Part 1: Why Project Folders Matter

### The Problem Most Beginners Hit
When people start experimenting with AI, they usually drop scripts on their Desktop or in `Downloads`, mix two projects in one folder, or forget which folder had the working version. Two weeks later, they open a chat with an AI coding tool and spend 20 minutes trying to figure out what's where.

### The Pro Rule: One Home for All Projects
Create **one single root folder** where every coding and AI project lives:
* **On macOS / Linux:** `~/projects/` (e.g., `/Users/yourname/projects/`)
* **On Windows:** `C:\Users\<yourname>\projects\`

Inside `projects/`, **every project gets its own clean subfolder** using lowercase `kebab-case` (hyphens, no spaces—because spaces in folder names cause annoying headaches in terminal commands):

```text
projects/
├── ai-bootcamp/                 # This bootcamp repo
├── 01-messy-ops-agent/          # Your Portfolio Project 1
├── 02-custom-mcp-server/        # Your Portfolio Project 2
└── 03-domain-eval-agent/        # Your Portfolio Project 3
```

### Anatomy of a Clean Project Folder
Every serious GitHub repository follows a predictable layout so anyone (a hiring manager, a teammate, or an AI agent) knows where to look in 5 seconds:

```text
my-agent-project/
├── README.md           # The "front door": what it does, demo video, how to run it
├── .gitignore          # Tells Git which files to NEVER upload (like .env secrets!)
├── .env.example        # Safe template showing which API keys are needed (NO real keys)
├── .env                # Your REAL API keys (stays ONLY on your computer—never pushed!)
├── docs/               # Your OKF documentation bundle (architecture, decisions, log)
│   ├── index.md        # Table of contents for docs/
│   ├── log.md          # Chronological journal of what changed and why
│   └── architecture.md # How the agent works under the hood
├── src/                # Your actual agent code
└── evals/              # Test cases that prove your agent actually works reliably
```

> **Security Golden Rule (`.env`):** Never paste an API key directly into code, and never upload `.env` to GitHub. Automated bots scrape GitHub 24/7 looking for leaked keys and will rack up charges in minutes. Keeping `.env` in `.gitignore` protects you automatically.

---

## Part 2: What Is OKF (Open Knowledge Format)?

### Plain-English Analogy
Think of **OKF** as a **structured engineering notebook** designed to be effortlessly readable by **both humans and AI agents**.

Without OKF:
* Every time you start a new chat in Antigravity, the AI has amnesia—you have to re-explain your goals, architecture, and past bugs.
* When a hiring manager opens your GitHub repo, they only see raw code with no explanation of *why* you made your design choices.

With OKF:
* Antigravity reads `docs/index.md` and `docs/log.md` in 2 seconds and **instantly remembers your whole project**.
* Hiring managers see clean, structured thinking—which is rare and hugely impressive for a self-taught builder.

---

### The 3 Building Blocks of OKF

OKF only has **three simple pieces**—all plain Markdown (`.md`) files inside your `docs/` folder:

#### 1. Concept Documents (`<topic>.md`)
Every normal doc starts with a tiny **YAML frontmatter** block at the very top (between `---` lines). This is just structured metadata—like a library card for the file:

```yaml
---
type: Guide
title: My First Agent Idea
description: One-sentence summary of what this document covers.
tags: [agent, planning, portfolio]
timestamp: 2026-11-27T08:00:00-08:00
---

# My First Agent Idea

Your normal Markdown notes, diagrams, and decisions go right here!
```

* **Only one strict rule:** Every concept file MUST have `type:` in its frontmatter (e.g., `Guide`, `Architecture`, `Profile`, `Playbook`, `Eval Report`).

#### 2. `index.md` (The Map — *No Frontmatter*)
`index.md` is a clean table of contents that groups your docs under headings with 1-line descriptions. It lets an AI agent scan *what exists* without reading every single file until needed ("progressive disclosure").

```markdown
# Project Documentation

* [Architecture Overview](./architecture.md) - How the agent loop and tools fit together
* [Eval Results](./eval-results.md) - Accuracy and cost metrics across 25 test cases
```

#### 3. `log.md` (The Journal — *No Frontmatter*)
`log.md` is a reverse-chronological diary (newest date at the top, using `YYYY-MM-DD`) of what you built, fixed, or decided each session:

```markdown
# Directory Update Log

## 2026-11-27
* **Built**: Created initial 50-line agent loop with weather and search tools.
* **Fixed**: Handled malformed JSON responses from the tool parser.
* **Next Step**: Add 10 eval test cases.
```

---

## Part 3: Your Hands-On Phase 1 Checklist

Your AI coach will walk you through each of these steps one by one right now:

1. **Verify your root projects folder** (`~/projects` on Mac or `C:\Users\<name>\projects` on Windows).
2. **Inspect this repo's live OKF files** (`docs/index.md`, `docs/log.md`, and your newly created `docs/my-profile.md`) so you can see how they connect.
3. **Create your first OKF Concept Doc** (`docs/my-first-agent-idea.md`) using `templates/okf-concept-template.md`, brainstorming one annoying real-world task you'd love an agent to automate.
4. **Register it** in `docs/index.md` and log your progress in `docs/log.md`.
5. **The "Two-Tool Handoff" Challenge (Try Both Antigravity AND Claude Code!):**
   * **Why try both?** Companies use different AI coding tools, and knowing both **Antigravity** and **Claude Code** shows you understand the *engineering workflow*, not just one button in one app.
   * **How it works:** Whichever tool you started in, wrap up your session by updating `docs/log.md`. Then open the **other** tool in this exact same `ai-bootcamp` folder (`claude` in your terminal for Claude Code, or open the folder in Antigravity) and paste:
     ```text
     Read AGENTS.md, docs/my-profile.md, and docs/log.md, then tell me where we left off and walk me through our next step.
     ```
   * Watch how the second AI agent immediately knows your goals, your profile, and your last step—**that** is the magic of clean project folders + OKF!
6. **Practice the 30-Second Wrap-Up Habit:** At the end of every future session, ask Antigravity or Claude Code to update `docs/log.md` before closing.

Once you've done this once, you have a pro documentation workflow you can reuse on every project—with *any* AI coding tool—for the rest of your career!
