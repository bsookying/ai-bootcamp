---
type: Guide
title: Mastering Topics With Google NotebookLM & Proof of Work
description: How to turn your bootcamp docs into Audio Overview podcasts and study guides in Google NotebookLM, plus the 3-layer Proof-of-Work system that verifies real mastery.
tags: [notebooklm, learning, proof-of-work, verification, study-habits]
timestamp: 2026-11-27T08:17:00-08:00
---

# Mastering Topics With Google NotebookLM & Proof of Work

> **Why You're Learning This:** Reading a guide once doesn't wire it into your brain—and checking off a box doesn't prove to yourself (or a mentor/hiring manager) that you actually learned it. **Google NotebookLM** lets you absorb tough concepts effortlessly on commutes or between shifts, while **Proof of Work** guarantees every phase turns into real, verifiable skill.
>
> **How You Apply It:** Drop your bootcamp docs + key articles into NotebookLM to generate Audio Overviews and Mind Maps, then prove mastery of each phase through the **Teach-It-Back Gate**, concrete **Phase Receipts (`proof/`)**, and **`python scripts/check_progress.py`**.
>
> **What "Done" Looks Like:** You've built your own free NotebookLM Study Notebook for this bootcamp, dropped a short 3-bullet reflection in `proof/phase1-notebooklm-notes.md`, and run `python scripts/check_progress.py` to see your live scorecard.

---

## Part 1: Your Study Superpower — Google NotebookLM

### What Is Google NotebookLM?
Think of **Google NotebookLM** (`notebooklm.google.com`, free with a Google account) as a **personal AI tutor grounded strictly in the sources *you* give it**—so it doesn't ramble off-topic or hallucinate random internet noise.

Even better: because all of our bootcamp guides in `docs/` are clean Markdown (OKF), you can upload them straight into NotebookLM!

### 3-Minute Setup
1. Go to [notebooklm.google.com](https://notebooklm.google.com/) and click **New Notebook** → name it **`AI Agent Bootcamp`**.
2. Click **Add Sources** and upload:
   * Your bootcamp guides from `docs/` (`00b-setup-and-glossary.md`, `01-project-folders-and-okf.md`, `02-agent-building-roadmap.md`, `03-portfolio-factory.md`)
   * Link to Anthropic's *"Building Effective Agents"*: `https://www.anthropic.com/research/building-effective-agents`
   * Link to Model Context Protocol docs: `https://modelcontextprotocol.io/`
3. Use its **3 killer features** to master every topic fast:
   * **Audio Overview (Podcast Mode):** Generates a 10-minute two-host audio conversation breaking down your uploaded docs. Listen while commuting, walking, cooking, or between shifts!
   * **Mind Map & Study Guide:** Visually shows how concepts connect (e.g., how `.env` → APIs → Agent Loop → MCP → Evals fit together).
   * **Grounded Q&A:** Ask *"Explain MCP vs. a normal API like I'm brand new"* and get answers cited directly to your sources.

---

## Part 2: The 3-Layer Proof-of-Work System

We don't do fake `[x] I read this` checkboxes. Every phase produces **real, verifiable proof** committed to your GitHub repo:

### Layer 1: The "Teach-It-Back" Gate (In Your Own Words)
After studying a phase (and listening to your NotebookLM Audio Overview), paste this into **Antigravity** or **Claude Code**:

```text
Quiz me on Phase [0/1/2/3] using the Teach-It-Back Gate in AGENTS.md. Don't unlock the next phase until I explain the core concepts in my own words.
```

Your AI coach will ask **2–3 practical, real-world scenario questions** (for example: *"Your teammate wants to push `.env` to GitHub so everyone has the API key—what do you tell them and why?"*). Once you nail them **in your own plain English**, your coach writes a timestamped `Phase X PASS` entry into `docs/log.md` along with your own short summary.

### Layer 2: Tangible Phase Receipts (`proof/`)
Each phase leaves behind one concrete artifact inside your repo:

| Phase | Required Proof Artifact | What It Proves |
| :--- | :--- | :--- |
| **Phase 0** | `docs/my-profile.md` (filled out, no template blanks) | You picked a real career lane, domain/interest, and 3-project plan. |
| **Phase 1** | `docs/my-first-agent-idea.md` + `proof/phase1-notebooklm-notes.md` + `Phase 1 PASS` in `docs/log.md` | You can organize folders, write valid OKF docs, study with NotebookLM, and hand off between Antigravity & Claude Code. |
| **Phase 2** | Code in `projects/00-first-agent/` + `proof/phase2-agent-run.txt` + `Phase 2 PASS` in `docs/log.md` | You actually ran a real agent loop, MCP tool, and eval script on your own computer. |
| **Phase 3** | `proof/phase3-portfolio-links.md` (real GitHub repo URLs + 60–90s demo video links) | You shipped polished, recruiter-ready portfolio projects. |

### Layer 3: Automated Local Progress Checker
Run this one command anytime (uses standard Python—zero extra installs):

```bash
python scripts/check_progress.py
```
*(Use `python3 scripts/check_progress.py` on Mac/Linux.)*

It automatically verifies your real files, checks your OKF YAML frontmatter, confirms `.env` is **not** leaked in Git, and prints your live **Bootcamp Progress Scorecard** (`✅` / `⏳`) with your exact next step!

---

# Citations
[1] [Google NotebookLM](https://notebooklm.google.com/)
[2] [Anthropic Engineering — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)
