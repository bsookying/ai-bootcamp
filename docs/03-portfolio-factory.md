---
type: Guide
title: Phase 3 — The Portfolio Factory
description: How to build 3 real-world AI agent portfolio projects (skipping generic chatbots) and package them so hiring managers and clients actually pay attention.
tags: [phase-3, portfolio, projects, demos, evals, github]
timestamp: 2026-11-27T07:29:00-08:00
---

# Phase 3 — The Portfolio Factory

Here is the honest truth about breaking into AI without a traditional CS degree: **nobody cares about certificates—everybody cares about proof you can ship working, reliable systems.**

Skip the generic *"Chat with my PDF"* wrapper—thousands of beginners have that exact tutorial repo. Instead, you are going to build **3 distinct, real-world portfolio projects** tailored to your background and chosen track.

---

## Your 3 Standout Portfolio Projects

### Project 1: The "Messy Ops" Agent
* **What it proves:** You can take messy, real-world unstructured input, use tools to gather context, produce clean structured output, and include a **Human-in-the-Loop approval gate**.
* **Examples:**
  * Takes a company URL or job posting → researches key facts → outputs a structured brief + drafts a tailored outreach/prep note behind an `[Approve / Edit / Reject]` gate.
  * Takes a messy customer support email or bug report → classifies priority, checks docs/FAQ tools → drafts a reply for human approval.

### Project 2: A Custom MCP Server
* **What it proves:** You know how to extend modern AI agents (Claude Desktop, Antigravity, custom agents) using the industry-standard **Model Context Protocol**.
* **Examples:**
  * An open-source MCP server that wraps a useful public API (finance, weather, sports, local transit, real estate, GitHub ops) or automates a tedious local workflow.
  * *Bonus:* MCP servers are super shareable on GitHub, Reddit, and X—real people may actually install and star your repo!

### Project 3: The Evaluated Domain Agent (Your Crown Jewel)
* **What it proves:** You think like a **production engineer**, not a toy-demo hobbyist.
* **How to pick it:** Combine AI agents with an industry, past job, or hobby you *already understand deeply* (real estate, recruiting, e-commerce, fitness coaching, trades, legal intake, gaming, finance).
* **The secret ingredient:** Pair it with a **25–30 test-case eval suite** (`evals/`) that measures:
  * Pass rate / accuracy (%)
  * Average runtime (seconds)
  * Average cost per run ($)
  * Known failure modes & how you mitigated them

---

## How to Package Every Repo (The "5-Second Rule")

Hiring managers and busy founders spend **less than 60 seconds** on a GitHub repo—and they almost **never** clone and run your code on the first pass. Package every project using `templates/project-readme-template.md` so it shines instantly:

1. **60–90 Second Demo Video at the Very Top:** Record a crisp Loom or YouTube screen walkthrough showing the agent solving a real messy input end-to-end. Put the link/thumbnail right under the repo title.
2. **One-Glance Architecture Diagram:** A simple Mermaid flowchart (`Input → Agent Loop → Tools/MCP → Guardrail → Output`) so anyone understands the system in 5 seconds.
3. **Real Numbers:** *"Cuts manual research from 20 min to 45 sec · $0.03/run · 92% pass rate across 30 eval cases."*
4. **Clean OKF `docs/` Folder:** Shows clear architectural thinking, trade-offs, and a chronological `log.md`.

---

## The Fastest Shortcut: 1 Real-World Pilot

Once Project 1 or 3 works, offer to build a small version **for free or cheap** for:
* A friend who owns a small business,
* A local shop/contractor, or
* A tedious weekly task at your current job.

One real-world case study (*"Automated weekly quote follow-ups for a local service business, saving 5 hours/week"*) carries more weight in an interview—or a freelance pitch—than ten toy demos.
