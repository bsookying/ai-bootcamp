# AGY + Google Colab (`colab-mcp`) — Episode 1 Starter Kit

[![Open Smoke Test in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bsookying/ai-bootcamp/blob/main/colab-mcp-starter/ep01_smoke_test.ipynb)

Follow-along companion kit for **"Connect Your AI Agent to Free Cloud Python (Colab MCP)"** on [`@LearnAIwithHappy`](https://www.youtube.com/@learnaiwithhappy).

---

## Prerequisites
- **Antigravity (AGY)** installed and working
- A free **Google account** (or **Google AI Pro / Ultra**, which already bundles monthly Colab Compute Units!)

---

## Step 1: Install `uv` (Gives You `uvx`)

### macOS (Homebrew)
```bash
brew install uv
uvx --version
```

### Windows (PowerShell)
```powershell
winget install astral-sh.uv
uvx --version
```

---

## Step 2: Add `colab-mcp` to Antigravity

### Option A — The Agentic Way (1 Prompt)
Paste this directly into Antigravity:
> *"Add Google's official `colab-mcp` server (`uvx git+https://github.com/googlecolab/colab-mcp`) to my `~/.gemini/config/mcp_config.json` and show me the diff so I can verify it."*

### Option B — Verify the Exact 6-Line JSON Block
Your `~/.gemini/config/mcp_config.json` should include [`mcp_config.snippet.json`](mcp_config.snippet.json):
```json
"colab-mcp": {
  "command": "uvx",
  "args": [
    "git+https://github.com/googlecolab/colab-mcp"
  ],
  "disabled": false
}
```
> **macOS Homebrew PATH note:** If AGY says it can't find `uvx`, set `"command": "/opt/homebrew/bin/uvx"` and add `"env": { "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin" }`.

Reload Antigravity—`colab-mcp` will appear with its starter tool: `open_colab_browser_connection`.

---

## Step 3: Connect & Run Your First Cloud Cell
1. Open [colab.research.google.com](https://colab.research.google.com/) and click **+ New notebook** (or click the **Open in Colab** badge at the top of this page).
2. Tell Antigravity:
   > *"Connect to my Google Colab session, add a Python cell that prints the Python, pandas, numpy, and matplotlib versions, and run it."*
3. Approve the browser connection prompt (`open_colab_browser_connection` returns `true`), unlocking all **7 notebook tools**:
   `get_cells` · `add_text_cell` · `add_code_cell` · `update_cell` · `delete_cell` · `move_cell` · `run_code_cell`.

---

## Check Your Colab Credits (Google AI Pro / Ultra)
Inside any Colab notebook, click **Runtime → View resources** (top-right RAM/Disk bar) to see your live **Compute Units** balance.
- Standard **CPU** runtimes handle 100% of this series at zero credit cost.
- Always disconnect **GPU** runtimes (`Runtime → Disconnect and delete runtime`) when finished so you don't burn credits idle.

---

## Next Up in the Series
- **Lab 3 (Episode 2 & 3):** [Harborlight Community Pantry Volunteer Signup Cleaner](../tracks/claude-corps/labs/lab-03-python-data-cleaner/README.md)
