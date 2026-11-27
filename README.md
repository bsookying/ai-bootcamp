# AI Agent Builder Bootcamp

Welcome! This repository is a **self-paced, AI-coached bootcamp** designed to take you from *"I know what LLMs and agents can do"* to **building real AI agents and shipping a portfolio that gets noticed**—whether you're aiming for a **full-time job**, **freelance clients**, or **building an audience as a content creator**.

You don't need a computer science degree. You just need curiosity, this repository, and **Antigravity** + **Claude Code** (you'll get hands-on experience with **both**!).

---

## How to Start (3 Minutes, Literally One Prompt)

1. **Create your own copy:** Click the green **"Use this template"** button at the top right of this GitHub page → **"Create a new repository"** → name it `ai-bootcamp` (Private or Public—your choice!).
2. **Clone *your* new repo** to your computer (see commands at the bottom if you need a hand) and open that folder in **Antigravity** (or run `claude` inside that folder with **Claude Code**).
3. **Copy and paste this exact prompt** into the chat:

```text
Read AGENTS.md and start my AI Bootcamp from Phase 0.
```

That's it. Your AI coach will explain everything in plain English, ask you a few questions about *your* goals (zero pressure—you decide your own path), and walk you step-by-step through setting up your workspace, trying **both Antigravity and Claude Code** on the same project, learning how agents really work, and building your first 3 portfolio projects.

---

## What You'll Build & Learn

This bootcamp is organized into **4 clear phases** so you never feel lost or stuck in "tutorial hell":

| Phase | Focus | What You Walk Away With |
| :--- | :--- | :--- |
| **Phase 0** | **Pick Your Lane & Day-0 Glossary** | Clarity on your track (**Full-Time Job**, **Freelancing**, **Content Creation**, or **Hybrid**) saved in `docs/my-profile.md`, plus plain-English 5-part cards for `.env`, Git, APIs, MCP, and more ([`docs/00b-setup-and-glossary.md`](./docs/00b-setup-and-glossary.md)). |
| **Phase 1** | **Folders, AI Rules, Portability & OKF** | A clean `projects/` setup, **Global vs. Project Rules**, **GitHub portability** (switch computers in 3 commands), **OKF** AI-efficient docs, and a live **Antigravity ↔ Claude Code handoff**. |
| **Phase 2** | **How Agents Actually Work** | Hands-on mastery of the real building blocks: a **50-line agent from scratch** (no black-box magic), **MCP (Model Context Protocol)** tools, and the **Production Trio** (Evals, Guardrails, Tracing). |
| **Phase 3** | **The Portfolio Factory** | **3 real-world portfolio projects** (not generic "chat with a PDF" clones), graded against a **10-Point Portfolio Readiness Scorecard** with demo videos, diagrams, and eval metrics. |
| **Bonus** | **Everyday AI Productivity** | Practical daily playbooks ([`docs/05-ai-personal-productivity.md`](./docs/05-ai-personal-productivity.md)) for learning faster, job-search prep, life admin, and spotting tasks to automate. |

---

## Why This Repo Is Structured Like This

Most beginners get stuck because they:
1. Watch 30 hours of YouTube tutorials without building anything end-to-end.
2. Keep messy folders full of half-finished scripts they forget about a week later.
3. Have to re-explain their project to their AI assistant every time they start a new chat.

This repo solves all three by combining **guided hands-on building** with **Open Knowledge Format (OKF)** documentation in `docs/`. Every time you finish a session, you update your `docs/log.md`—so tomorrow, Antigravity picks up right where you left off.

---

## Repository Map

* [`AGENTS.md`](./AGENTS.md) — The coaching playbook **Antigravity** follows when mentoring you.
* [`CLAUDE.md`](./CLAUDE.md) — Auto-loaded instructions so **Claude Code** follows the exact same coaching playbook seamlessly.
* [`prompts/start-bootcamp.md`](./prompts/start-bootcamp.md) — The Day-1 kickoff prompt + handy prompts for future sessions.
* [`docs/index.md`](./docs/index.md) — Progressive-disclosure map of all bootcamp guides (OKF format).
* [`docs/log.md`](./docs/log.md) — Your chronological learning & build journal.
* [`templates/`](./templates/) — Ready-to-use templates for OKF concept docs, your personal profile, and recruiter-ready project READMEs.
* [`projects/`](./projects/) — Where your hands-on labs and portfolio projects live.

---

## First-Time Git Setup (Cloning Your Own Copy)

After clicking **"Use this template"** → **"Create a new repository"**, replace `YOUR_USERNAME` below with your GitHub username:

```bash
# 1. Create a clean folder for all your coding/AI projects
mkdir -p ~/projects
cd ~/projects

# 2. Clone YOUR new copy of the repo
git clone https://github.com/YOUR_USERNAME/ai-bootcamp.git
cd ai-bootcamp
```

Then open `~/projects/ai-bootcamp` in **Antigravity** and paste the one prompt above!
