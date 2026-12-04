# Mentor Guide: 5-Minute Weekly Check-In

This guide is for **you (the mentor)** so you can keep tabs on your friend's progress in ~5 minutes per lab without having to re-read every lab prompt.

---

## One-Time Setup (2 Minutes)
1. Your [`ai-bootcamp`](https://github.com/bsookying/ai-bootcamp) repo is already enabled as a **Template repository**.
2. Send your friend the repo link and tell them to follow [`tracks/claude-corps/submissions/README.md`](submissions/README.md) (click **Use this template** → **Private repo** → add you as a **Collaborator** → open the **Progress Tracker Issue**).

---

## Fast 5-Minute Review Cheat Sheet (What to Check Each Week)

| Week & Lab | What Must Be in `submissions/` | Fast Spot-Check (Green Flag vs. Red Flag) |
| :--- | :--- | :--- |
| **Week 1** (`week-1-certs-and-lab-01`) | Screenshots of **Claude 101** + **AI Fluency** certs + `PROOF_OF_WORK.md` | **Green:** Caught peanut allergy (`MSG-002`), SSN/PII leak (`MSG-005`), double charge (`MSG-004`), and dented can (`MSG-012`).<br>**Red:** Blindly pasted Claude's auto-replies without flagging safety/privacy. |
| **Week 2 · Lab 2** (`week-2-lab-02-sql`) | SQL queries + Grant Impact Brief | **Green:** Net donations = **`$23,990`** (`45` gifts, excluding `$50` refund), spotted duplicate **Maria Lopez / M. Lopez** (`$775` total), Southside = `1,245` households.<br>**Red:** Reported `$24,040` (forgot `status = 'completed'`). |
| **Week 2 · Lab 3** (`week-2-lab-03-python`) | Colab link/script + `clean_volunteers.csv` + `needs_human_review.csv` | **Green:** Dropped `VOL-119` (`Test User`), deduped `VOL-104` & `VOL-114`, kept `VOL-108` (blank email), quarantined Youth under 18 (`VOL-106`, `VOL-115`).<br>**Red:** Auto-scheduled minors or accidentally deleted `VOL-108`. |
| **Week 3 · Lab 4** (`week-3-lab-04-dashboard`) | Live `github.io` URL + mobile screenshot | **Green:** Link actually loads publicly, numbers match Lab 2 (`$23,990`, `2,904` households, `87,120` lbs), readable on a narrow phone screen.<br>**Red:** Placeholder/hallucinated numbers Claude made up. |
| **Week 3 · Lab 5** (`week-3-lab-05-automation`) | Sheet + alert email screenshots + 1-page Staff How-To Guide | **Green:** Standard Adult did *not* trigger an email; Youth/Urgent *did*; guide has a clear "How to Turn Off" section in plain English.<br>**Red:** Guide is full of jargon ("webhook/payload") or has no off-switch. |
| **Week 4 · Lab 6 & App** (`week-4-lab-06-and-application`) | 90-min mock take-home + self-score (`__/20`) + Short Answers 1 & 2 | **Green:** Score ≥16/20 (`$683.46` vs `$303.54`, `30.0` lbs/hh, `5` Sat adult volunteers); short answers are ≤350 words, specific, and sound like *them*—not ChatGPT/Claude prose! |

---

## Best Mentor Question to Ask on Every Review
When you comment on their Progress Tracker Issue, always ask one grounding question:
> *"Show me one thing Claude got wrong or almost got wrong in this lab, and how you caught it."*

That single habit prepares them better for the **Claude Corps application, take-home, and 20-minute final interview** than anything else.
