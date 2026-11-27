---
type: Guide
title: Phase 1 — Project Folders, AI Rules, Portability & OKF
description: Why clean project folders, Global vs. Project rules, GitHub portability, and Open Knowledge Format (OKF) make both you and your AI agents dramatically faster and sharper.
tags: [phase-1, okf, documentation, project-structure, portability, ai-efficiency, global-rules]
timestamp: 2026-11-27T07:57:00-08:00
---

# Phase 1 — Project Folders, AI Rules, Portability & OKF

> **Why You're Learning This:** Most beginners jump straight into prompting code in a messy folder—then wonder why their AI gets confused, burns through quota/tokens, forgets yesterday's decisions, or breaks when they switch laptops. Organizing your workspace is the #1 force multiplier in AI engineering.
>
> **How You Apply It:** Every project you build (for your portfolio, a job, or a client) will use this exact folder layout, rule layering, GitHub sync, and OKF documentation—so hiring managers see pro-level engineering habits and your AI agents work at 10x speed.
>
> **Estimated Time:** ~45 minutes total (can be split into three 15-minute sessions).
>
> **What "Done" Looks Like:** You have a clean `projects/` root folder, understand Global vs. Project rules + GitHub portability, created your first OKF concept doc (`docs/my-first-agent-idea.md`), logged it in `docs/log.md`, and completed the **Two-Tool Handoff** between Antigravity and Claude Code.

---

### NotebookLM Drop-In (~10 min — Do This Before Building!)
Add these 2 files to your **`AIBootcamp`** notebook at [notebook.google.com](https://notebook.google.com/) (via *Add sources → Upload* or *Copied text*):
* `docs/00b-setup-and-glossary.md`
* `docs/01-project-folders-and-okf.md`

Generate a **Mind Map** (or listen to an **Audio Overview** on your commute) and try asking NotebookLM:
1. *"Explain the difference between Global Rules and Project-Level Rules like I'm brand new."*
2. *"Why does `.env` stay out of GitHub while `.env.example` gets pushed?"*

---

## Pillar 1: Why Organizing Project Folders Matters

### The Problem Most Beginners Hit
When people start experimenting with AI, they drop scripts on their Desktop or in `Downloads`, mix two projects in one folder, or keep five copies called `agent_final_v3.py`. Two weeks later, neither *they* nor their AI assistant know which file is real.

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
├── AGENTS.md           # Project-level rules for Antigravity
├── CLAUDE.md           # Project-level rules for Claude Code (points to AGENTS.md)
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

*(New to `.env` or `.gitignore`? Check the dedicated **What Is `.env`?** callout card in [`00b-setup-and-glossary.md`](./00b-setup-and-glossary.md)!)*

---

## Pillar 2: Global Rules vs. Project-Level Rules

One of the biggest "aha!" moments in modern AI development is understanding **where your instructions live**:

```mermaid
flowchart TD
    G["Global Rules (Your Home Folder)<br/>~/.gemini/GEMINI.md or ~/.claude/CLAUDE.md<br/>Personal style: plain English, clean commits, never leak secrets"] --> AI["Your AI Coding Agent<br/>(Antigravity or Claude Code)"]
    P["Project-Level Rules (Inside Each Repo)<br/>AGENTS.md & CLAUDE.md<br/>Specific to THIS project: stack, architecture, goals"] --> AI
    O["OKF Docs (Inside Each Repo)<br/>docs/index.md & docs/log.md<br/>Live memory: what we built, decided, and what's next"] --> AI
```

* **Global Rules** travel with *you* across **every** project—your personal preferences and safety guardrails.
* **Project-Level Rules** (`AGENTS.md` / `CLAUDE.md`) stay *inside* each individual project folder—so when you switch from Project 1 to Project 2, your AI immediately switches into the exact rules for that project without mixing anything up.

---

## Pillar 3: Portability (Pick Up on Any Computer in 3 Commands)

Think about what happens when your code, project-level rules (`AGENTS.md` / `CLAUDE.md`), and OKF `docs/` all live inside a clean GitHub repo:

**Your entire workspace becomes 100% portable.**

If you work on a Windows desktop today and pick up a MacBook tomorrow (or your laptop dies), you don't lose a single note or piece of context. Within **3 commands**, you are back to the *exact minute you left off*:

```bash
git clone https://github.com/YOUR_USERNAME/ai-bootcamp.git
cd ai-bootcamp
# Open in Antigravity or run `claude`, then paste your resume prompt!
```

Already cloned on your second machine? It's literally **one command**:

```bash
git pull origin main
```

Your AI agent reads `AGENTS.md`, `docs/my-profile.md`, and `docs/log.md`—and picks up mid-thought like you never switched machines.

---

## Pillar 4: AI Efficiency & Open Knowledge Format (OKF)

### Why Messy Folders Make AI Slow, Expensive, and Wrong
Every AI model has a limited **Context Window** (short-term working memory) and costs **tokens/quota** for everything it reads.
* **Without structure:** The AI has to search through dozens of random files to guess how your project works—burning your quota, slowing down responses, and increasing hallucinations.
* **With OKF ("Progressive Disclosure"):** The AI reads a tiny **20-line `docs/index.md` map** first, sees *every* document and its 1-line summary, and opens **only the 1 or 2 files it actually needs**. That means faster answers, lower token usage, and dramatically higher accuracy.

### The 3 Simple Building Blocks of OKF

All OKF files are just plain Markdown (`.md`) files inside your `docs/` folder:

1. **Concept Documents (`<topic>.md`):** Start with a tiny **YAML frontmatter** block at the top (like a library card for the file). The only strict rule is every concept file MUST include `type:`:
   ```yaml
   ---
   type: Guide
   title: My First Agent Idea
   description: One-sentence summary of what this document covers.
   tags: [agent, planning, portfolio]
   timestamp: 2026-11-27T08:00:00-08:00
   ---
   ```
2. **`index.md` (The Map — *No Frontmatter*):** Groups your docs under headings with 1-line descriptions so humans and AI agents can scan the whole project in 2 seconds.
3. **`log.md` (The Journal — *No Frontmatter*):** Reverse-chronological diary (`YYYY-MM-DD`, newest first) of what you built, fixed, decided, and what comes next.

---

## Your Hands-On Phase 1 Checklist

Your AI coach will walk you through each of these steps one by one right now:

1. **Verify your root projects folder (~2 min):** `~/projects` on Mac or `C:\Users\<name>\projects` on Windows.
2. **Inspect this repo's live OKF files (~5 min):** `docs/index.md`, `docs/log.md`, and your newly created `docs/my-profile.md` so you can see how they connect.
3. **Create your first OKF Concept Doc (~10 min):** `docs/my-first-agent-idea.md` using `templates/okf-concept-template.md`, brainstorming one annoying real-world task you'd love an agent to automate.
4. **Register it (~3 min):** Add a link in `docs/index.md` and log your progress in `docs/log.md`.
5. **Push to GitHub (~2 min):** (`git add`, `git commit`, `git push`) so your progress is safely backed up and portable.
6. **The "Two-Model Handoff" Challenge (~10 min — Try Both Gemini AND Claude Inside Antigravity!):**
   * On **Google AI Pro**, Antigravity gives you **both Gemini models and Claude Sonnet/Opus 5.5** in two separate quota pools (no extra subscription needed!).
   * Wrap up your current chat by updating `docs/log.md`. Then open a **brand-new chat in Antigravity**, switch the model picker to the **other model family** (e.g., from Gemini → Claude Sonnet 5.5, or optionally into standalone Claude Code CLI if you own it), and paste:
     ```text
     Read AGENTS.md, docs/my-profile.md, and docs/log.md, then tell me where we left off and walk me through our next step.
     ```
   * Watch how a completely different AI model immediately knows your goals, your profile, and your last step—**that** is the real-world power of clean project folders + OKF!
7. **Practice the 30-Second Wrap-Up Habit:** At the end of every future session, ask Antigravity or Claude Code to update `docs/log.md` before closing.
