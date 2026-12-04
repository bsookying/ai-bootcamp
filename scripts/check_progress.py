#!/usr/bin/env python3
"""
AI Agent Builder Bootcamp — Automated Proof-of-Work Progress Checker
Uses Python standard library only (zero pip installs required).

Run from the repo root:
    python scripts/check_progress.py      # Windows
    python3 scripts/check_progress.py     # macOS / Linux
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def has_valid_okf_frontmatter(path: Path) -> bool:
    """Return True if file starts with YAML frontmatter containing a non-empty type: field."""
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8", errors="ignore")
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        return False
    frontmatter = match.group(1)
    return bool(re.search(r"^type:\s*\S+", frontmatter, re.MULTILINE))


def contains_template_placeholders(path: Path) -> bool:
    """Detect unfilled placeholders from templates/profile-template.md."""
    if not path.is_file():
        return True
    text = path.read_text(encoding="utf-8", errors="ignore")
    markers = ["*(e.g.,", "*(Tailored idea", "*(1–2 sentences", "YYYY-MM-DD"]
    return any(m in text for m in markers)


def env_is_safe() -> tuple[bool, str]:
    """Ensure .gitignore ignores .env and .env is NOT tracked by git."""
    gitignore = ROOT / ".gitignore"
    if not gitignore.is_file():
        return False, "Missing .gitignore file."
    gi_text = gitignore.read_text(encoding="utf-8", errors="ignore")
    if not re.search(r"^\.env\s*$", gi_text, re.MULTILINE):
        return False, ".env is not listed in .gitignore!"

    try:
        res = subprocess.run(
            ["git", "ls-files", ".env"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0 and res.stdout.strip():
            return False, "DANGER: .env is currently tracked by Git! Run: git rm --cached .env"
    except Exception:
        pass
    return True, ".env is safely ignored and not tracked in Git."


def log_contains(pattern: str) -> bool:
    log_path = ROOT / "docs" / "log.md"
    if not log_path.is_file():
        return False
    text = log_path.read_text(encoding="utf-8", errors="ignore")
    return bool(re.search(pattern, text, re.IGNORECASE))


def check_day_0_setup() -> list[tuple[bool, str, str]]:
    """Verify the learner cloned their own template copy and has Python 3.10+ + Git working."""
    py_ok = sys.version_info >= (3, 10)
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

    remote_url = ""
    git_ok = False
    try:
        res = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0:
            git_ok = True
            remote_url = res.stdout.strip()
    except Exception:
        pass

    own_copy = bool(remote_url) and "bsookying/ai-bootcamp" not in remote_url.lower()
    in_projects_dir = ROOT.parent.name.lower() in {"projects", "repos"}

    return [
        (
            git_ok and py_ok,
            f"Git & Python 3.10+ working locally (Python {py_ver})",
            "Install Git and Python 3.10+ (see docs/00b-setup-and-glossary.md).",
        ),
        (
            own_copy,
            f"Cloned your own copy from 'Use this template' ({remote_url or 'no origin remote'})",
            "Click 'Use this template' on GitHub so origin points to YOUR_USERNAME/ai-bootcamp (not bsookying/ai-bootcamp).",
        ),
        (
            in_projects_dir,
            f"Stored inside a clean projects/ folder ({ROOT.parent.name}/{ROOT.name})",
            "Move this repo into ~/projects/ai-bootcamp (Mac) or C:\\Users\\<you>\\projects\\ai-bootcamp (Windows).",
        ),
    ]


def check_phase_0() -> list[tuple[bool, str, str]]:
    profile = ROOT / "docs" / "my-profile.md"
    exists = profile.is_file()
    valid_okf = has_valid_okf_frontmatter(profile)
    filled = exists and not contains_template_placeholders(profile)
    nb_lab0 = ROOT / "proof" / "phase0-notebooklm-mindmap.md"
    nb_legacy = ROOT / "proof" / "phase1-notebooklm-notes.md"
    nb_ok = any(
        p.is_file() and len(p.read_text(encoding="utf-8", errors="ignore").strip()) >= 40
        for p in (nb_lab0, nb_legacy)
    )
    return [
        (
            nb_ok,
            "Lab 0: proof/phase0-notebooklm-mindmap.md has your AIBootcamp Mind Map & Studio takeaways",
            "Create your 'AIBootcamp' notebook in Google NotebookLM, generate a Mind Map from README.md, explore Studio options, and save 3 bullets in proof/phase0-notebooklm-mindmap.md.",
        ),
        (
            exists and valid_okf,
            "docs/my-profile.md exists with valid OKF frontmatter (`type:`)",
            "Start Phase 0 in Antigravity or Claude Code to create docs/my-profile.md.",
        ),
        (
            filled,
            "docs/my-profile.md is personalized (no leftover template blanks)",
            "Finish answering the Phase 0 questions so your profile has your real goals.",
        ),
    ]


def check_phase_1() -> list[tuple[bool, str, str]]:
    idea = ROOT / "docs" / "my-first-agent-idea.md"
    index_path = ROOT / "docs" / "index.md"

    idea_ok = has_valid_okf_frontmatter(idea)
    linked = False
    if index_path.is_file():
        linked = "my-first-agent-idea.md" in index_path.read_text(
            encoding="utf-8", errors="ignore"
        )
    pass_gate = log_contains(r"Phase\s*1\s*PASS")

    return [
        (
            idea_ok,
            "docs/my-first-agent-idea.md exists with valid OKF frontmatter",
            "Create docs/my-first-agent-idea.md using templates/okf-concept-template.md.",
        ),
        (
            linked,
            "docs/my-first-agent-idea.md is registered in docs/index.md",
            "Add a link to my-first-agent-idea.md inside docs/index.md.",
        ),
        (
            pass_gate,
            "Phase 1 Teach-It-Back Gate passed (`Phase 1 PASS` in docs/log.md)",
            "Ask your AI coach: 'Quiz me on Phase 1 using the Teach-It-Back Gate in AGENTS.md.'",
        ),
    ]


def check_phase_2() -> list[tuple[bool, str, str]]:
    first_agent_dir = ROOT / "projects" / "00-first-agent"
    has_code = first_agent_dir.is_dir() and any(
        p.suffix in {".py", ".js", ".ts"} for p in first_agent_dir.rglob("*") if p.is_file()
    )
    run_log = ROOT / "proof" / "phase2-agent-run.txt"
    has_run = run_log.is_file() and len(run_log.read_text(encoding="utf-8", errors="ignore").strip()) >= 30
    pass_gate = log_contains(r"Phase\s*2\s*PASS")

    return [
        (
            has_code,
            "projects/00-first-agent/ contains your first working agent code",
            "Build your 50-line agent in projects/00-first-agent/ with your AI coach.",
        ),
        (
            has_run,
            "proof/phase2-agent-run.txt captures real terminal output from your agent",
            "Run your agent and save a snippet of its real output into proof/phase2-agent-run.txt.",
        ),
        (
            pass_gate,
            "Phase 2 Teach-It-Back Gate passed (`Phase 2 PASS` in docs/log.md)",
            "Ask your AI coach: 'Quiz me on Phase 2 using the Teach-It-Back Gate in AGENTS.md.'",
        ),
    ]


def check_phase_3() -> list[tuple[bool, str, str]]:
    links_file = ROOT / "proof" / "phase3-portfolio-links.md"
    has_real_repo = False
    if links_file.is_file():
        text = links_file.read_text(encoding="utf-8", errors="ignore")
        has_github = bool(re.search(r"https://github\.com/[\w-]+/[\w.-]+", text))
        no_example = "example.com" not in text and "YOUR_USERNAME" not in text
        has_real_repo = has_github and no_example
    pass_gate = log_contains(r"Phase\s*3\s*PASS")

    return [
        (
            has_real_repo,
            "proof/phase3-portfolio-links.md lists your real public GitHub portfolio repo(s)",
            "Add your live portfolio repo URL(s) and 60-90s demo video link(s) to proof/phase3-portfolio-links.md.",
        ),
        (
            pass_gate,
            "Phase 3 Portfolio Review passed (`Phase 3 PASS` in docs/log.md)",
            "Have your AI coach grade your project against the 10-Point Scorecard in docs/03-portfolio-factory.md.",
        ),
    ]


def check_claude_corps_sprint() -> list[tuple[bool, str, str]]:
    """Verify completed PROOF_OF_WORK.md files across the 4-Week Claude Corps Sprint."""
    sub_root = ROOT / "tracks" / "claude-corps" / "submissions"
    milestones = [
        ("week-1-certs-and-lab-01", "Week 1: Anthropic Academy certs + Lab 1 Inbox Triage Audit"),
        ("week-2-lab-02-sql", "Week 2: Lab 2 SQL Board Insights & Grant Impact Brief"),
        ("week-2-lab-03-python", "Week 2: Lab 3 Python Volunteer Cleaner (Colab)"),
        ("week-3-lab-04-dashboard", "Week 3: Lab 4 Live Nonprofit Impact Dashboard (GitHub Pages)"),
        ("week-3-lab-05-automation", "Week 3: Lab 5 No-Code Automation & Staff How-To Guide"),
        ("week-4-lab-06-and-application", "Week 4: Lab 6 Mock Take-Home + Cohort 3 Application"),
    ]
    placeholders = ("[Your answer]", "[YYYY-MM-DD]", "[___]", "[your-username]")
    results: list[tuple[bool, str, str]] = []
    for folder, label in milestones:
        proof = sub_root / folder / "PROOF_OF_WORK.md"
        ok = False
        if proof.is_file():
            text = proof.read_text(encoding="utf-8", errors="ignore")
            ok = not any(marker in text for marker in placeholders)
        results.append(
            (
                ok,
                label,
                f"Complete and fill in tracks/claude-corps/submissions/{folder}/PROOF_OF_WORK.md (remove template brackets).",
            )
        )
    return results


def print_section(title: str, checks: list[tuple[bool, str, str]]) -> tuple[int, int, str | None]:
    passed = sum(1 for ok, _, _ in checks if ok)
    total = len(checks)
    badge = "COMPLETE" if passed == total else f"{passed}/{total}"
    print(f"\n=== {title} [{badge}] ===")
    first_hint = None
    for ok, label, hint in checks:
        icon = "[PASS]" if ok else "[TODO]"
        print(f"  {icon} {label}")
        if not ok and first_hint is None:
            first_hint = hint
    return passed, total, first_hint


def main() -> int:
    print("============================================================")
    print("  AI AGENT BUILDER BOOTCAMP — PROOF-OF-WORK SCORECARD")
    print("============================================================")

    sec_ok, sec_msg = env_is_safe()
    sec_icon = "[PASS]" if sec_ok else "[FAIL]"
    print(f"\n=== Security Check (.env Hygiene) ===")
    print(f"  {sec_icon} {sec_msg}")

    claude_corps_only = "--claude-corps" in sys.argv

    if claude_corps_only:
        sections = [
            ("Day 0: First-Time Setup & Portability", check_day_0_setup()),
            ("4-Week Claude Corps Fellowship Sprint", check_claude_corps_sprint()),
        ]
    else:
        sections = [
            ("Day 0: First-Time Setup & Portability", check_day_0_setup()),
            ("Phase 0: Career Track & Profile", check_phase_0()),
            ("Phase 1: Folders, OKF, NotebookLM & Two-Tool Handoff", check_phase_1()),
            ("Phase 2: First Agent, MCP & Production Trio", check_phase_2()),
            ("Phase 3: Portfolio Factory & Demo Packaging", check_phase_3()),
            ("Fast Track (Optional): 4-Week Claude Corps Sprint", check_claude_corps_sprint()),
        ]

    total_passed = 0
    total_checks = 0
    next_hint = None if sec_ok else sec_msg

    for title, checks in sections:
        p, t, hint = print_section(title, checks)
        total_passed += p
        total_checks += t
        if next_hint is None and hint is not None:
            next_hint = hint

    print("\n------------------------------------------------------------")
    print(f"  Overall Progress: {total_passed}/{total_checks} milestones verified")
    if next_hint:
        print(f"  Next Recommended Step: {next_hint}")
    else:
        print("  ALL PHASES COMPLETE! You are ready to ship, interview, and build!")
    print("------------------------------------------------------------\n")
    return 0 if sec_ok else 1


if __name__ == "__main__":
    sys.exit(main())
