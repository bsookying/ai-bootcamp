# Project Name — Clear One-Line Value Proposition

> **60-Second Demo Video:** [Watch the live walkthrough on Loom / YouTube](https://example.com/your-demo-link)

*(Replace with a 2–3 sentence plain-English summary: What annoying real-world problem does this agent solve, who is it for, and what measurable result does it deliver?)*

---

## Key Results (Measured, Not Guessed)

| Metric | Result |
| :--- | :--- |
| **Time Saved** | Cuts manual workflow from ~20 min to ~45 sec |
| **Eval Pass Rate** | `92%` (`23 / 25` real-world test cases) |
| **Average Cost per Run** | `~$0.03` |
| **Safety Guardrail** | Human-in-the-loop approval required before external actions |

---

## How It Works (Architecture)

```mermaid
flowchart LR
    A["Messy Input (Email / URL / Doc)"] --> B["Agent Loop (LLM + Structured Output)"]
    B --> C["Tools / MCP Servers"]
    C --> B
    B --> D{"Human Approval Gate"}
    D -->|Approved| E["Final Action / Saved Output"]
    D -->|Rejected| F["Logged & Discarded"]
```

---

## Quickstart (Run Locally)

```bash
# 1. Clone and enter the folder
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# 2. Copy the environment template and add your API key(s)
cp .env.example .env

# 3. Install dependencies and run
pip install -r requirements.txt
python src/main.py
```

---

## Running the Eval Suite

```bash
python evals/run_evals.py
```

See [`docs/eval-results.md`](./docs/eval-results.md) for detailed test cases, failure modes, and what was improved.

---

## Documentation (OKF)

* [`docs/index.md`](./docs/index.md) — Full project documentation map
* [`docs/log.md`](./docs/log.md) — Chronological engineering & build log
