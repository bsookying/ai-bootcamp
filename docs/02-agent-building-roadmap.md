---
type: Guide
title: Phase 2 — Core AI Agent Building Roadmap
description: The 4-stage hands-on sequence to master how AI agents actually work—without getting trapped in tutorial hell or framework hype.
tags: [phase-2, agents, mcp, evals, guardrails, python, learning-roadmap]
timestamp: 2026-11-27T07:28:00-08:00
---

# Phase 2 — Core AI Agent Building Roadmap

> **Why You're Learning This:** Anyone can paste a prompt into a chat window, but companies pay for builders who understand how agents work under the hood—tools, loops, structured data, MCP, and automated testing.
>
> **How You Apply It:** These 4 stages become the exact technical foundation powering your 3 portfolio projects (and the exact concepts interviewers ask about when evaluating AI builders).
>
> **Estimated Time:** ~4–6 hours total (easily split into four 60–90 minute sessions across a week: Stage 1 ~60 min · Stage 2 ~90 min · Stage 3 ~90 min · Stage 4 ~30 min).
>
> **What "Done" Looks Like:** You've run your own 50-line agent from scratch, connected and built an MCP tool, written a small eval test + human approval gate, and picked your primary stack.

---

### NotebookLM Drop-In (~10 min — Do This Before Building!)
Add these 3 sources to your **`AIBootcamp`** notebook at [notebook.google.com](https://notebook.google.com/):
* `docs/02-agent-building-roadmap.md`
* Website link: `https://www.anthropic.com/research/building-effective-agents`
* Website link: `https://modelcontextprotocol.io/`

Generate a **Mind Map** or **Audio Overview** and try asking NotebookLM:
1. *"What is the real difference between a simple workflow and an autonomous AI agent?"*
2. *"Explain MCP using the USB-C analogy and give me 2 beginner-friendly server ideas."*

Most beginners get stuck watching 30 hours of tutorials or jumping straight into heavy frameworks without understanding what's happening underneath.

You're going to skip that trap by learning in **4 crisp, hands-on stages**—each one building directly on the last.

---

## Stage 1: Build One 50-Line Agent From Scratch (No Frameworks!)

### The "Why"
People make "AI agents" sound like rocket science. Under the hood, a basic agent is just **4 simple pieces**:
1. **An LLM** (the brain—Claude, GPT, or Gemini via an API).
2. **Tools** (regular functions the LLM is allowed to ask you to run—like searching the web, reading a file, or calling an API).
3. **A Loop** (`while` the LLM asks to use a tool → run the tool → hand the result back to the LLM → repeat until it gives a final answer).
4. **Structured Output** (forcing the final answer into clean JSON so other software can reliably use it).

### What You'll Build (~60 min)
* **$0 Free API Key Tip (~2 min):** Grab a free `GEMINI_API_KEY` at [aistudio.google.com/apikey](https://aistudio.google.com/apikey) (no credit card required) and paste it into your local `.env` file—or use Anthropic/OpenAI if you prefer.
* With Antigravity or Claude Code coaching you line-by-line, you'll build a tiny ~50-line script in `projects/00-first-agent/` with 2–3 simple tools. Once you see that loop run with your own eyes, **zero agent frameworks will ever feel mysterious again**.

---

## Stage 2: Learn MCP (Model Context Protocol)

### The "Why"
**Plain-English analogy:** Think of **MCP** as **USB-C for AI agents**.
Before USB-C, every phone, camera, and laptop needed a different custom cable. Before MCP, every AI app had to write custom glue code to talk to GitHub, Slack, Google Drive, or a database. With MCP, you build **one standardized server** and *any* MCP-compatible agent (Claude Desktop, Antigravity, custom Python agents) can plug straight into it.

### What You'll Build
1. Connect an existing MCP server and watch an agent call real tools.
2. Build your own small **Custom MCP Server** (wraps a real public API or a useful local workflow)—this becomes **Portfolio Project #2** and is one of the most in-demand practical skills right now.

---

## Stage 3: The "Production Trio" (What Separates Pros From Hobbyists)

Anyone can make an agent work **once** in a cherry-picked demo. Companies and clients pay for agents that work **reliably 95%+ of the time**. That comes down to three habits:

1. **Evals (Automated Testing for AI):**
   * Instead of eyeballing 2 outputs and hoping for the best, you create a small JSON/CSV list of **20–30 real test cases** (including messy edge cases) and run a script that scores your agent's accuracy.
   * *Why it matters:* When you tweak a prompt or swap models, your eval script tells you immediately if you made it better or broke something.
2. **Guardrails & Human-in-the-Loop (HITL):**
   * Never let an autonomous agent send emails, delete records, or spend money without an explicit **human approval step** (e.g., *"Here is the draft email I prepared—approve to send? [y/N]"*).
3. **Tracing & Cost Control:**
   * Log every tool call, how many seconds it took, and how many cents of tokens it spent. Being able to say *"This workflow averages 14 seconds and $0.03 per run"* makes you sound like a senior engineer immediately.

---

## Stage 4: Pick ONE Stack and Go Deep

Don't try to learn 6 frameworks at once. Match **one** stack to the career track you chose in `docs/my-profile.md`:

* **If you chose Path A (Full-Time Job) or Hybrid:**
  * **Python** + **Pydantic** (for clean structured data) + **MCP** + **one lightweight agent SDK** (Anthropic Agent SDK, OpenAI Agents SDK, or LangGraph).
* **If you chose Path B (Freelancing / AI Agency):**
  * **n8n** (visual workflow automation) + **LLM APIs** + **MCP** + lightweight Python/JS code nodes for custom logic.

---

## Curated Free, High-Signal Resources (Skip the Noise)

You don't need expensive bootcamps. Stick to these gold-standard free resources:

1. **Anthropic — *"Building Effective Agents"*** (engineering blog post): The single best 15-minute read on when to use simple workflows vs. autonomous agents.
2. **DeepLearning.AI Short Courses** (free, 1–2 hours each): Hands-on mini-courses on Agentic Workflows, MCP, and Evals.
3. **Official Cookbooks:** Anthropic Cookbook, OpenAI Cookbook, and the official Model Context Protocol (`modelcontextprotocol.io`) documentation.

---

# Citations
[1] [Anthropic Engineering — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)
[2] [Model Context Protocol Documentation](https://modelcontextprotocol.io/)
[3] [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/)
