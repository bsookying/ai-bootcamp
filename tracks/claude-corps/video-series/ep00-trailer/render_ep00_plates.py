"""Render 6 crisp 1920x1080 HTML/CSS studio plates + README video cover for Episode 0:
Road to Claude Corps — Meet Happy Cooper (AI Agent Builder Bootcamp Start Here).

Run with:
    python render_ep00_plates.py
"""

from __future__ import annotations

from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
MEDIA_DIR = HERE / "media"
REPO_ASSETS = HERE.parents[3] / "assets"

BASE_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1920px; height: 1080px; overflow: hidden;
    background: radial-gradient(circle at 18% 15%, #16243d 0%, #0b1220 55%, #070b14 100%);
    color: #f8fafc;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    display: flex; align-items: center; justify-content: center;
    position: relative;
  }
  .grid-bg {
    position: absolute; inset: 0;
    background-image:
      linear-gradient(rgba(56, 189, 248, 0.05) 1px, transparent 1px),
      linear-gradient(90deg, rgba(56, 189, 248, 0.05) 1px, transparent 1px);
    background-size: 72px 72px;
  }
  .frame {
    position: relative; z-index: 2;
    width: 1740px; height: 920px;
    background: rgba(15, 23, 42, 0.82);
    border: 2px solid rgba(56, 189, 248, 0.35);
    border-radius: 32px;
    padding: 64px 76px;
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.55);
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .pill {
    display: inline-flex; align-items: center; gap: 12px;
    padding: 10px 24px; border-radius: 999px;
    font-size: 22px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase;
    background: rgba(56, 189, 248, 0.14); border: 1.5px solid rgba(56, 189, 248, 0.5);
    color: #7dd3fc; width: fit-content;
  }
  .pill.amber { background: rgba(245, 158, 11, 0.16); border-color: rgba(245, 158, 11, 0.55); color: #fcd34d; }
  .pill.green { background: rgba(34, 197, 94, 0.15); border-color: rgba(34, 197, 94, 0.55); color: #86efac; }
  h1 { font-size: 74px; line-height: 1.08; font-weight: 800; letter-spacing: -0.02em; }
  h2 { font-size: 56px; line-height: 1.12; font-weight: 800; letter-spacing: -0.02em; }
  .sub { font-size: 32px; color: #cbd5e1; line-height: 1.4; max-width: 1450px; }
  .accent { color: #38bdf8; }
  .amber-text { color: #fbbf24; }
  .green-text { color: #4ade80; }
  .footer {
    display: flex; justify-content: space-between; align-items: center;
    padding-top: 24px; border-top: 1px solid rgba(148, 163, 184, 0.2);
    font-size: 24px; color: #94a3b8; font-weight: 600;
  }
  .card {
    background: rgba(30, 41, 59, 0.72);
    border: 1.5px solid rgba(148, 163, 184, 0.22);
    border-radius: 22px; padding: 32px;
  }
"""


def wrap(body_html: str, extra_css: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><style>{BASE_CSS}\n{extra_css}</style></head>
<body><div class="grid-bg"></div>{body_html}</body></html>"""


PLATES: dict[str, str] = {
    "plate_01_meet_happy.png": wrap(
        """
        <div class="frame" style="justify-content:center; align-items:center; text-align:center; gap:36px;">
          <div class="pill amber">EPISODE 0  •  NEW YOUTUBE SERIES</div>
          <h1 style="font-size:92px;">Road to <span class="accent">Claude Corps</span></h1>
          <p class="sub" style="font-size:38px; max-width:1280px;">
            Follow <strong style="color:#fff;">Happy Cooper</strong>: 4 weeks breaking into AI <span class="amber-text">by doing</span>—from zero coding background to a real portfolio and fellowship application.
          </p>
          <div style="display:flex; gap:24px; margin-top:16px;">
            <div class="card" style="padding:22px 34px; border-color:rgba(56,189,248,0.45);"><div style="font-size:28px; font-weight:700; color:#7dd3fc;">$0 Paid Tools</div></div>
            <div class="card" style="padding:22px 34px; border-color:rgba(34,197,94,0.45);"><div style="font-size:28px; font-weight:700; color:#86efac;">Zero Coding Required</div></div>
            <div class="card" style="padding:22px 34px; border-color:rgba(245,158,11,0.45);"><div style="font-size:28px; font-weight:700; color:#fcd34d;">100% Open-Source Labs</div></div>
          </div>
        </div>
        """
    ),
    "plate_02_claude_corps_stakes.png": wrap(
        """
        <div class="frame">
          <div style="display:flex; flex-direction:column; gap:18px;">
            <div class="pill">THE OPPORTUNITY  •  ANTHROPIC × CODEPATH</div>
            <h2>Why <span class="accent">Claude Corps</span> (Cohort 3)?</h2>
            <p class="sub">A 12-month, full-time paid fellowship placing early-career builders at nonprofits across the US—built for people who show up and use AI responsibly.</p>
          </div>
          <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:26px;">
            <div class="card" style="border-color:rgba(34,197,94,0.5);">
              <div style="font-size:22px; color:#94a3b8; font-weight:700; text-transform:uppercase;">Paid Fellowship</div>
              <div style="font-size:60px; font-weight:800; color:#4ade80; margin:14px 0;">$85,000</div>
              <div style="font-size:24px; color:#cbd5e1;">Full-time + benefits for 12 months</div>
            </div>
            <div class="card" style="border-color:rgba(56,189,248,0.5);">
              <div style="font-size:22px; color:#94a3b8; font-weight:700; text-transform:uppercase;">Largest Cohort Yet</div>
              <div style="font-size:60px; font-weight:800; color:#38bdf8; margin:14px 0;">700</div>
              <div style="font-size:24px; color:#cbd5e1;">Fellows starting August 2027</div>
            </div>
            <div class="card" style="border-color:rgba(245,158,11,0.5);">
              <div style="font-size:22px; color:#94a3b8; font-weight:700; text-transform:uppercase;">Rolling Deadline</div>
              <div style="font-size:52px; font-weight:800; color:#fbbf24; margin:20px 0 14px;">Feb 28, 2027</div>
              <div style="font-size:24px; color:#cbd5e1;">Earlier is better — apply in Jan!</div>
            </div>
            <div class="card" style="border-color:rgba(168,85,247,0.5);">
              <div style="font-size:22px; color:#94a3b8; font-weight:700; text-transform:uppercase;">Who Can Apply</div>
              <div style="font-size:48px; font-weight:800; color:#c084fc; margin:22px 0 14px;">No CS Degree</div>
              <div style="font-size:24px; color:#cbd5e1;">Real action + AI judgment beats pedigree</div>
            </div>
          </div>
          <div class="footer">
            <span>Build right alongside Happy Cooper with the exact same free repo</span>
            <span class="accent">github.com/bsookying/ai-bootcamp</span>
          </div>
        </div>
        """
    ),
    "plate_03_four_week_sprint.png": wrap(
        """
        <div class="frame">
          <div style="display:flex; flex-direction:column; gap:14px;">
            <div class="pill green">THE 4-WEEK HANDS-ON SPRINT  •  HARBORLIGHT COMMUNITY PANTRY</div>
            <h2>6 Real Labs. Zero Passive Lectures.</h2>
            <p class="sub">Every lab tackles messy nonprofit data with hidden traps—so Happy learns to verify AI instead of trusting it blindly.</p>
          </div>
          <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:24px;">
            <div class="card" style="border-top:6px solid #38bdf8;">
              <div style="font-size:24px; font-weight:800; color:#38bdf8;">WEEK 1</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0 16px;">Certs & HITL Audit</div>
              <ul style="font-size:23px; color:#cbd5e1; line-height:1.55; padding-left:22px;">
                <li>Claude 101 + AI Fluency certs</li>
                <li>Lab 1: 15-email pantry inbox</li>
                <li>Catch allergy, PII & billing traps</li>
              </ul>
            </div>
            <div class="card" style="border-top:6px solid #a855f7;">
              <div style="font-size:24px; font-weight:800; color:#c084fc;">WEEK 2</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0 16px;">SQL & Python</div>
              <ul style="font-size:23px; color:#cbd5e1; line-height:1.55; padding-left:22px;">
                <li>Lab 2: Browser SQLite queries</li>
                <li>Catch $50 refund & duplicate donor</li>
                <li>Lab 3: Colab volunteer cleaner</li>
              </ul>
            </div>
            <div class="card" style="border-top:6px solid #22c55e;">
              <div style="font-size:24px; font-weight:800; color:#4ade80;">WEEK 3</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0 16px;">Build & Ship</div>
              <ul style="font-size:23px; color:#cbd5e1; line-height:1.55; padding-left:22px;">
                <li>Lab 4: Live GitHub Pages dashboard</li>
                <li>Lab 5A: Forms → Sheets alert</li>
                <li>Lab 5B: 1-page Staff How-To Guide</li>
              </ul>
            </div>
            <div class="card" style="border-top:6px solid #f59e0b;">
              <div style="font-size:24px; font-weight:800; color:#fbbf24;">WEEK 4</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0 16px;">Test & Apply</div>
              <ul style="font-size:23px; color:#cbd5e1; line-height:1.55; padding-left:22px;">
                <li>Lab 6: 90-min Mock Take-Home</li>
                <li>Authentic ≤350-word essays</li>
                <li>20-min scenario drills & Submit!</li>
              </ul>
            </div>
          </div>
          <div class="footer">
            <span>All tools 100% free: Claude Free • Anthropic Academy • Google Colab • sqliteonline • GitHub Pages</span>
            <span class="green-text">tracks/claude-corps/</span>
          </div>
        </div>
        """
    ),
    "plate_04_agy_coach.png": wrap(
        """
        <div class="frame">
          <div style="display:flex; flex-direction:column; gap:14px;">
            <div class="pill">YOUR PERSONAL AI COACH  •  ZERO GUESSING</div>
            <h2>Learn Away From Your Desk. <span class="accent">Build With a Coach.</span></h2>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1.25fr; gap:32px; align-items:stretch;">
            <div class="card" style="display:flex; flex-direction:column; gap:20px; border-color:rgba(34,197,94,0.45);">
              <div class="pill green" style="font-size:18px;">STEP 1  •  GOOGLE NOTEBOOKLM</div>
              <div style="font-size:36px; font-weight:800;">Map & Listen Anywhere</div>
              <p style="font-size:25px; color:#cbd5e1; line-height:1.5;">
                Drop the bootcamp guides into a free NotebookLM notebook to generate a visual <strong>Mind Map</strong> and listen to a <strong>commute Audio Overview</strong> before you ever touch code.
              </p>
            </div>
            <div class="card" style="background:#0a0f1c; border:2px solid rgba(56,189,248,0.5); font-family:'Cascadia Code', Consolas, monospace; display:flex; flex-direction:column; gap:18px;">
              <div style="display:flex; gap:10px; align-items:center;">
                <span style="width:14px;height:14px;border-radius:50%;background:#ef4444;display:inline-block;"></span>
                <span style="width:14px;height:14px;border-radius:50%;background:#f59e0b;display:inline-block;"></span>
                <span style="width:14px;height:14px;border-radius:50%;background:#22c55e;display:inline-block;"></span>
                <span style="margin-left:12px; color:#94a3b8; font-size:20px;">Antigravity (AGY) — Bootcamp Coach Mode</span>
              </div>
              <div style="font-size:23px; color:#38bdf8;">&gt; Read AGENTS.md and start my 4-Week Claude Corps Sprint.</div>
              <div style="font-size:22px; color:#e2e8f0; line-height:1.55;">
                <span style="color:#4ade80; font-weight:700;">[COACH]</span> Welcome! Here is how we'll work together:<br/>
                • <strong>One step at a time</strong> (5–15 min per step)<br/>
                • <strong>Plain English first</strong> — real-world "Why" before "How"<br/>
                • <strong>Zero spoilers</strong> — you catch the data & safety traps<br/>
                • <strong>Never writes your essays</strong> — coaches your own voice
              </div>
            </div>
          </div>
          <div class="footer">
            <span>Powered by AGENTS.md + tracks/claude-corps/AGY_COACH_PROMPT.md</span>
            <span class="accent">Works in Antigravity & Claude Code</span>
          </div>
        </div>
        """
    ),
    "plate_05_show_your_work.png": wrap(
        """
        <div class="frame">
          <div style="display:flex; flex-direction:column; gap:14px;">
            <div class="pill amber">ACCOUNTABILITY  •  SHOW YOUR WORK</div>
            <h2>Nothing Counts Until You <span class="amber-text">Prove It</span>.</h2>
          </div>
          <div style="display:grid; grid-template-columns:1.1fr 1fr; gap:32px;">
            <div class="card" style="border-color:rgba(245,158,11,0.45); display:flex; flex-direction:column; gap:16px;">
              <div style="font-size:26px; font-weight:800; color:#fcd34d;">GitHub Progress Tracker Issue</div>
              <div style="font-size:23px; color:#e2e8f0; line-height:1.7;">
                ☑ Week 1: Claude 101 + AI Fluency + Lab 1 Audit<br/>
                ☑ Week 2: SQL Board Queries + Colab Volunteer Cleaner<br/>
                ☐ Week 3: Live GitHub Pages Dashboard + Automation<br/>
                ☐ Week 4: 90-Min Mock Take-Home + Submit Early!
              </div>
              <div style="background:rgba(56,189,248,0.1); border-left:4px solid #38bdf8; padding:14px 18px; border-radius:10px; font-size:21px; color:#cbd5e1;">
                <strong>@bsookying</strong> Finished Lab 2! Caught the $50 refund &amp; Maria Lopez duplicate in <code>PROOF_OF_WORK.md</code>.
              </div>
            </div>
            <div class="card" style="background:#0a0f1c; border-color:rgba(34,197,94,0.5); font-family:'Cascadia Code', Consolas, monospace; display:flex; flex-direction:column; justify-content:space-between;">
              <div>
                <div style="font-size:21px; color:#94a3b8; margin-bottom:14px;">$ python scripts/check_progress.py --claude-corps</div>
                <div style="font-size:22px; line-height:1.65; color:#e2e8f0;">
                  <span style="color:#4ade80;">[PASS]</span> .env is safely ignored<br/>
                  <span style="color:#4ade80;">[PASS]</span> Week 1: Certs + Lab 1 Audit<br/>
                  <span style="color:#4ade80;">[PASS]</span> Week 2: Lab 2 SQL + Lab 3 Python<br/>
                  <span style="color:#fbbf24;">[TODO]</span> Week 3: Live Dashboard + Guide
                </div>
              </div>
              <div style="padding-top:16px; border-top:1px solid rgba(148,163,184,0.2); font-family:'Segoe UI',sans-serif; font-size:22px; color:#7dd3fc;">
                <strong>After Week 4?</strong> Roll straight into Phases 2–3 in the same repo: build a 50-line agent, MCP tools &amp; 3 portfolio apps.
              </div>
            </div>
          </div>
          <div class="footer">
            <span>Browser drag-and-drop friendly • Zero Git CLI required on Day 1</span>
            <span class="amber-text">Includes MENTOR_GUIDE.md for 5-min reviews</span>
          </div>
        </div>
        """
    ),
    "plate_06_start_now.png": wrap(
        """
        <div class="frame" style="justify-content:space-between;">
          <div style="display:flex; flex-direction:column; gap:14px;">
            <div class="pill green">START EPISODE 1 WITH HAPPY TODAY</div>
            <h2>3 Minutes to Launch Your Sprint</h2>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:28px;">
            <div class="card" style="border-color:rgba(56,189,248,0.5);">
              <div style="font-size:52px; font-weight:800; color:#38bdf8;">01</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0;">Copy the Free Template</div>
              <p style="font-size:23px; color:#cbd5e1; line-height:1.5;">Go to <strong>github.com/bsookying/ai-bootcamp</strong> and click the green <strong>"Use this template"</strong> button.</p>
            </div>
            <div class="card" style="border-color:rgba(245,158,11,0.5);">
              <div style="font-size:52px; font-weight:800; color:#fbbf24;">02</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0;">Open Your Tracker</div>
              <p style="font-size:23px; color:#cbd5e1; line-height:1.5;">Open the <strong>4-Week Progress Tracker Issue</strong> and invite a mentor or accountability partner.</p>
            </div>
            <div class="card" style="border-color:rgba(34,197,94,0.5);">
              <div style="font-size:52px; font-weight:800; color:#4ade80;">03</div>
              <div style="font-size:30px; font-weight:700; margin:10px 0;">Paste One Prompt</div>
              <p style="font-size:22px; color:#86efac; font-family:'Cascadia Code',Consolas,monospace; background:#0a0f1c; padding:14px; border-radius:12px; margin-top:8px;">Read AGENTS.md and start my 4-Week Claude Corps Sprint.</p>
            </div>
          </div>
          <div class="footer">
            <span>Subscribe to follow Happy Cooper's Week 1–4 journey!</span>
            <span class="accent">@learnaiwithhappy  •  github.com/bsookying/ai-bootcamp</span>
          </div>
        </div>
        """
    ),
}

COVER_HTML = wrap(
    """
    <div class="frame" style="justify-content:center; align-items:center; text-align:center; gap:28px;">
      <div class="pill amber">START HERE  •  2-MINUTE SERIES TRAILER</div>
      <h1 style="font-size:84px;">AI Agent Builder Bootcamp</h1>
      <p class="sub" style="font-size:34px; color:#7dd3fc; font-weight:600;">
        Featuring <span style="color:#fff;">Happy Cooper's</span> 4-Week Road to Claude Corps
      </p>
      <div style="width:136px; height:136px; border-radius:50%; background:linear-gradient(135deg,#38bdf8,#2563eb); display:flex; align-items:center; justify-content:center; box-shadow:0 0 60px rgba(56,189,248,0.55); margin:10px 0;">
        <div style="width:0; height:0; border-top:32px solid transparent; border-bottom:32px solid transparent; border-left:52px solid #ffffff; margin-left:12px;"></div>
      </div>
      <div style="display:flex; gap:18px; flex-wrap:wrap; justify-content:center;">
        <div class="card" style="padding:16px 26px;"><span style="font-size:22px; font-weight:700;">Phases 0–3: Build AI Agents</span></div>
        <div class="card" style="padding:16px 26px; border-color:rgba(245,158,11,0.55);"><span style="font-size:22px; font-weight:700; color:#fcd34d;">4-Week Claude Corps Sprint</span></div>
        <div class="card" style="padding:16px 26px; border-color:rgba(34,197,94,0.55);"><span style="font-size:22px; font-weight:700; color:#86efac;">Show-Your-Work Tracker</span></div>
      </div>
      <div style="font-size:22px; color:#94a3b8; margin-top:6px;">
        Antigravity AI Coach  •  Google NotebookLM  •  100% Free GitHub Template Bootcamp
      </div>
    </div>
    """
)


def main() -> None:
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    REPO_ASSETS.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except Exception:
            browser = p.chromium.launch(channel="msedge")
        page = browser.new_page(viewport={"width": 1920, "height": 1080})

        for filename, html in PLATES.items():
            out_path = MEDIA_DIR / filename
            page.set_content(html, wait_until="load")
            page.screenshot(path=str(out_path))
            print(f"Rendered {out_path.name}")

        cover_path = REPO_ASSETS / "start-here-video-cover.png"
        page.set_content(COVER_HTML, wait_until="load")
        page.screenshot(path=str(cover_path))
        print(f"Rendered {cover_path}")

        browser.close()


if __name__ == "__main__":
    main()
