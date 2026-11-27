---
type: Reference
title: Day 0 — Setup Checklist & Plain-English AI Glossary
description: Step-by-step tool check for Windows/Mac plus deep-dive 5-part callout cards explaining .env, Git/GitHub, APIs, Tokens, Context Windows, JSON, MCP, Evals, and AI Rules.
tags: [setup, glossary, terminology, env, git, api, mcp, beginner-friendly]
timestamp: 2026-11-27T07:56:00-08:00
---

# Day 0 — Setup Checklist & Plain-English AI Glossary

> **Why You're Learning This:** Most self-taught beginners don't quit because AI is "too hard"—they stall on Day 1 because tutorials throw around words like `.env`, `API`, `Context Window`, and `Git push` without ever explaining what they actually do.
>
> **How You Apply It:** Keep this page bookmarked as your plain-English translator. Whenever Antigravity or Claude Code mentions a term you're fuzzy on, check its 5-part card below so you always understand *what* it is, *how AI uses it*, and *how you'll interact with it*.
>
> **Estimated Time:** ~15 minutes (5 min tool check + 10 min skimming the 5-part concept cards; bookmark as a reference anytime).
>
> **What "Done" Looks Like:** You've verified Git, Python, Antigravity, and Claude Code on your machine—and you understand what `.env` is so you never accidentally leak an API key.

---

## Part 1: Quick Setup Check & Install Links (Windows & macOS — ~5–10 min)

You only need **3 core tools** for this entire bootcamp (assuming **Google AI Pro**, **Antigravity** already includes **both Gemini and Claude Sonnet/Opus 5.5 models** under one plan—no separate Claude Code purchase needed!). Run the quick check command in PowerShell (Windows) or Terminal (Mac):

| Tool | What It Is (Plain English) | Quick Check Command | If Missing — Install Here |
| :--- | :--- | :--- | :--- |
| **Git** | Time-machine & sync engine that backs up your folders to GitHub. | `git --version` | **Win:** [git-scm.com/download/win](https://git-scm.com/download/win) *(accept defaults)* · **Mac:** `xcode-select --install` |
| **Python 3.10+** | The #1 programming language for building AI agents and eval scripts. | `python --version` *(Mac: `python3 --version`)* | **Win:** [python.org/downloads](https://www.python.org/downloads/) *(check **"Add Python to PATH"**!)* · **Mac:** `brew install python` or [python.org](https://www.python.org/downloads/) |
| **Antigravity** | Your visual, workspace-aware AI coding agent (reads `AGENTS.md`, includes both **Gemini** and **Claude** models on Google AI Pro!). | Open this folder in Antigravity | Download from your Antigravity installer |
| *(Optional)* **Claude Code CLI** | Anthropic's standalone terminal coding agent (auto-reads `CLAUDE.md`). **Not required**—only if you already have a separate Anthropic subscription. | `claude --version` | [docs.anthropic.com/claude-code](https://docs.anthropic.com/en/docs/claude-code/overview) |

---

## Part 2: Deep-Dive Concept Cards (The 8 Things You'll Touch Every Week)

Every card answers the exact 5 questions that actually matter in real life: **What is it? · What does it do? · How does AI use it? · What's important to know? · How you'll interact with it.**

---

> ### Callout: What Is `.env`? (Your Project's Secret Vault)
>
> * **What is it?** A plain text file named `.env` (short for *environment variables*) that sits inside your project folder. Notice the leading dot—on Mac/Linux, files starting with `.` are hidden by default.
> * **What does it do?** It stores secret settings and passwords—like your `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`—in `KEY=value` pairs *outside* of your actual code files.
> * **How does AI use it?** When your Python agent runs, it loads `.env` behind the scenes so it can authenticate with Claude, OpenAI, or external tools (like Slack or Google) without hard-coding secrets into your scripts. Antigravity and Claude Code know to read `.env.example` (the safe template) to see *which* keys your project expects, while keeping your real secrets safe.
> * **What's important to know?**
>   1. **NEVER upload `.env` to GitHub.** Automated bots scan public GitHub repos 24/7 and steal leaked API keys within seconds. That's why `.env` is always listed inside `.gitignore` (which tells Git to ignore it).
>   2. **`.env` vs. `.env.example`:** `.env.example` IS safe to push to GitHub because it only has fake placeholder text (`OPENAI_API_KEY=your_key_here`). `.env` has your *real* key and stays strictly on your computer.
> * **How you will interact with it:** Whenever you start a new project (or clone your repo onto a new computer), you copy `.env.example` → `.env`, paste your real API key(s) into `.env`, save it, and never touch it again unless you add a new service.

---

> ### Callout: What Are Git & GitHub? (Your Portable Save-Game System)
>
> * **What is it?** **Git** is version-control software on your computer; **GitHub** is the cloud website that stores your Git repositories ("repos").
> * **What does it do?** Every time you finish a milestone, you take a labeled snapshot (**`git commit`**) and upload it to GitHub (**`git push`**). If you break something, you can rewind. If you switch computers, you download your exact latest state (**`git pull`**).
> * **How does AI use it?** Antigravity and Claude Code can inspect your `git status` and `git diff` to see exactly what changed, write clean multi-line commit messages for you, and avoid overwriting your work.
> * **What's important to know?** Pushing your code + `AGENTS.md` + `CLAUDE.md` + OKF `docs/` makes your entire workspace **100% portable**—you can move from a Windows PC to a Mac (or recover from a dead laptop) in 3 commands and pick up the exact minute you left off.
> * **How you will interact with it:** You'll mostly use 4 commands (or ask your AI coach to run them for you): `git status`, `git add`, `git commit`, and `git push` / `git pull`.

---

> ### Callout: What Is an API (and an API Key)?
>
> * **What is it?** **API** (*Application Programming Interface*) is a structured "waiter" that lets one piece of software talk to another. An **API Key** is the secret badge that proves who you are and who gets billed.
> * **What does it do?** Instead of you manually opening Claude.ai or ChatGPT in a browser and clicking buttons, your Python script sends a request straight to the AI provider's API and gets an answer back in milliseconds.
> * **How does AI use it?** Every real AI agent you build runs by calling an LLM API in a loop—and calling *other* APIs (weather, CRM, calendar, databases) as tools.
> * **What's important to know?** Web subscriptions (like Claude Pro or ChatGPT Plus) are **separate** from API billing. APIs are pay-as-you-go—and for learning/portfolio projects, running hundreds of tests usually costs **pennies to a few dollars** if you set a $5–$10 monthly spending cap in your provider's dashboard.
> * **How you will interact with it:** You'll create a developer account, set a small monthly budget cap, generate an API key, and paste it into your local `.env` file.

---

> ### Callout: What Is Google AI Studio? (Your `$0` Free API Key & Sandbox)
>
> * **What is it?** Google's free web workbench (`aistudio.google.com`) for testing Gemini models, prototyping structured outputs/tools visually, and generating a free `GEMINI_API_KEY`.
> * **What does it do?** Lets you experiment with system prompts, JSON schemas, tool calling, and even upload videos/PDFs right in your browser—then click **`Get code`** to export working Python code. It also includes **Stream Realtime**, where you can share your screen and talk live to Gemini if you get stuck on an error.
> * **How does AI use it?** Your Phase 2 Python agents call the Gemini API using the free `GEMINI_API_KEY` you generate here, so you can run real agents and 25-case eval suites without putting down a credit card.
> * **What's important to know?** Free-tier keys are perfect for learning and personal portfolio testing (note: Google's free tier may use prompts to improve models, so never paste private personal/employer secrets—stick to public or sample data!).
> * **How you will interact with it (~2 min):** Visit [aistudio.google.com/apikey](https://aistudio.google.com/apikey) → click **Create API key** → paste it into your local `.env` file as `GEMINI_API_KEY=...`.

---

> ### Callout: What Are Tokens & the Context Window?
>
> * **What is it?** A **token** is a chunk of text (roughly ¾ of an English word). The **Context Window** is the AI model's short-term working memory—the maximum number of tokens it can "see" at once in a single conversation.
> * **What does it do?** Every file you open, every message you send, and every reply the AI writes uses up tokens in the context window.
> * **How does AI use it?** When the context window is clean and focused, the AI is sharp, fast, and cheap. When it's stuffed with 40 messy, unrelated files, the AI gets slower, costs more quota/money, and starts forgetting earlier instructions.
> * **What's important to know?** This is *exactly* why **clean project folders + OKF (`docs/index.md`)** are a superpower: instead of making AI read every file in your repo, it reads a tiny 20-line map first and only opens the 1–2 files it actually needs!
> * **How you will interact with it:** You'll start fresh chats for new tasks, rely on `docs/log.md` to carry memory across chats, and avoid dumping giant unrelated files into a prompt.

---

> ### Callout: What Is JSON (Structured Output)?
>
> * **What is it?** **JSON** (*JavaScript Object Notation*) is a simple, universal format for organizing data as labeled key-value pairs—like `{"priority": "high", "summary": "Call sheet updated"}`.
> * **What does it do?** Humans like reading paragraphs; software needs predictable fields. JSON lets your agent hand clean data directly to a spreadsheet, database, email tool, or website without breaking.
> * **How does AI use it?** You give the LLM a strict schema (e.g., using Python's `Pydantic`) so it *must* respond in valid JSON instead of chatty prose.
> * **What's important to know?** Learning structured outputs is one of the fastest ways to make an agent feel "production-grade" instead of flaky.
> * **How you will interact with it:** You'll define small data shapes (like what fields a lead brief or eval test case should have) and inspect JSON files when debugging your agents.

---

> ### Callout: What Is MCP (Model Context Protocol)?
>
> * **What is it?** Think of **MCP** as **USB-C for AI agents**—an open standard for plugging external tools and data sources into any AI agent.
> * **What does it do?** Instead of writing custom glue code for every app, you build (or install) one MCP server and instantly give Claude, Antigravity, or your own Python agent safe, structured access to tools (GitHub, databases, Slack, local scripts, custom APIs).
> * **How does AI use it?** The AI discovers what tools an MCP server offers, decides *when* to call one, passes structured arguments, and reads the tool's response to decide its next step.
> * **What's important to know?** Knowing how to **build a small custom MCP server** is one of the highest-signal portfolio projects you can show a hiring manager right now.
> * **How you will interact with it:** In Phase 2 & 3, you'll first connect an existing MCP server and then build your own as Portfolio Project #2.

---

> ### Callout: What Are Evals & Guardrails?
>
> * **What is it?** **Evals** are automated report cards for AI agents (20–30 real test cases you run every time you change a prompt or model). **Guardrails** are safety rules—especially **Human-in-the-Loop (HITL)** approval gates before an agent takes a risky action.
> * **What does it do?** Evals prove your agent works reliably (e.g., *"92% pass rate at $0.03/run"* instead of *"it worked once on my laptop"*). Guardrails stop an agent from sending an embarrassing email or deleting data without your OK.
> * **How does AI use it?** You can even use a fast LLM ("LLM-as-a-judge") inside your eval script to grade your agent's outputs against expected criteria automatically.
> * **What's important to know?** Almost *zero* beginner portfolios include evals. Adding a simple 25-case eval script immediately makes you stand out like a pro.
> * **How you will interact with it:** You'll write a small list of tricky test inputs (including edge cases), run `python evals/run_evals.py`, and put the real pass rate right in your project `README.md`.

---

> ### Callout: Global Rules vs. Project-Level Rules (`AGENTS.md` / `CLAUDE.md`)
>
> * **What is it?** Plain Markdown instruction files that tell your AI coding agent *how* you want it to behave.
> * **What does it do?**
>   * **Global Rules** (stored in your user home folder, e.g., `~/.gemini/GEMINI.md` or `~/.claude/CLAUDE.md`) apply to **every project** you open (your personal style: *"explain simply, write clear commits, never leak secrets"*).
>   * **Project-Level Rules** (`AGENTS.md` and `CLAUDE.md` stored **inside** a specific repo) apply **only to that project** (its tech stack, folder rules, and goals).
> * **How does AI use it?** Every time you start a new chat, Antigravity and Claude Code automatically read both layers so you don't have to repeat yourself.
> * **What's important to know?** Because Project-Level Rules live *inside* your Git repo, they travel with your project to GitHub—meaning any collaborator (or your second laptop, or a different AI tool!) gets the exact same smart behavior automatically.
> * **How you will interact with it:** You'll keep personal habits in Global Rules and project-specific instructions in each repo's `AGENTS.md` / `CLAUDE.md`.

---

## Part 3: Quick-Scan Mini-Glossary

| Term | Plain-English Meaning |
| :--- | :--- |
| **Terminal / CLI** | The text window where you type short commands (`git pull`, `python main.py`, `claude`) to control your computer directly. |
| **Repository (Repo)** | A project folder tracked by Git (usually synced to GitHub). |
| **Branch** | A safe "parallel universe" copy of your code where you can test big changes without breaking `main`. |
| **Hallucination** | When an AI confidently makes up a fact, URL, or code function that doesn't exist. |
| **Tool Calling** | An LLM's ability to ask your code to run a real function (like searching the web or querying a database) and hand back the result. |
| **Markdown (`.md`)** | Simple plain-text formatting (`# Heading`, `**bold**`, `- bullets`) used for READMEs and OKF docs. |
| **OKF** | *Open Knowledge Format*—a lightweight standard (`index.md`, `log.md`, YAML frontmatter) that gives humans and AI agents instant project memory. |
