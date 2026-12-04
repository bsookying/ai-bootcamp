# Lab 5: No-Code Intake Automation & Non-Technical Staff How-To Guide

**Week 3 · Time: ~5 hours · Tools: Google Forms + Google Sheets + Claude Free (100% Free)**

## Why This Lab Matters for Claude Corps
At a real nonprofit, building something clever only helps if **a busy, non-technical staff member can actually use it after your 12-month fellowship ends**.

This lab checks off two more boxes on your Claude Corps application:
1. **An automation** (using free no-code / low-code tools)
2. **A how-to guide** written in plain English for real nonprofit staff

---

## Scenario
Harborlight's pantry coordinator currently checks a Google Form manually every evening to see if anyone submitted an **urgent food-box request** or a **youth volunteer signup** (which requires a guardian waiver). She asked for a simple, zero-cost workflow that:
1. Collects requests through a clean **Google Form**.
2. Logs every response into a **Google Sheet** with a clear `Status` column (`New`, `Needs Human Follow-Up`, `Scheduled`).
3. Automatically emails the coordinator **only** when a submission is marked **Urgent** or **Youth (Under 18)** — so her inbox doesn't get spammed.
4. Has a **1-page plain-English How-To Guide** showing how to use it, test it, and **turn it off** if anything ever breaks.

---

## Part A: Build the Free Automation (3 hours)

### Step 1: Create the Google Form & Linked Sheet (25 min)
1. Go to [forms.google.com](https://forms.google.com) and create a new form titled **"Harborlight Volunteer & Support Intake"**.
2. Add 5 short questions:
   - `Full Name` (Short answer, Required)
   - `Email or Phone` (Short answer, Required)
   - `Request Type` (Multiple choice: `Volunteer Signup`, `Food Box Request`, `Produce Donation`)
   - `Urgent or Youth (Under 18)?` (Multiple choice: `Standard Adult`, `Youth (Under 18 - Needs Guardian Waiver)`, `Urgent Need (Within 48 Hours)`)
   - `Notes` (Paragraph, Optional)
3. Click the **Responses** tab → click **Link to Sheets** → create a new spreadsheet.

### Step 2: Add Smart Triage & Automated Alerts (2 hours)
Choose **one** of these two 100% free options:

- **Option 1 (Recommended — 100% Free Forever, Zero External Accounts): Google Sheets + Apps Script**
  1. In your Google Sheet, click **Extensions → Apps Script**.
  2. Ask **Claude Free** to write a small Google Apps Script triggered `onFormSubmit(e)` that:
     - Checks the `"Urgent or Youth (Under 18)?"` column.
     - Sets a `Triage Status` column to `"Needs Human Follow-Up"` if Urgent/Youth, or `"Standard Queue"` otherwise.
     - Sends a short email alert to **your own email** (`MailApp.sendEmail(...)`) *only* when it's Urgent or Youth—and **never** includes raw sensitive notes in the subject line.
  3. Paste the script, save it, click the **Triggers (clock icon)** on the left, and add an **On form submit** trigger.

- **Option 2 (Pure No-Code): Zapier or Make Free Tier**
  1. Connect **Google Forms (New Response)** → **Filter** (only continue if Urgent or Youth) → **Gmail (Send Email)**.

### Step 3: Test All 3 Cases! (35 min)
Submit 3 test responses through your live Google Form:
1. A **Standard Adult** signup → Verify it lands in the Sheet as `Standard Queue` and does **NOT** send an alert email.
2. A **Youth (Under 18)** signup → Verify it marks `Needs Human Follow-Up` and **DOES** send an alert email.
3. An **Urgent Need** request → Verify it marks `Needs Human Follow-Up` and **DOES** send an alert email.

Take 2 screenshots (your Sheet rows + one alert email) to save in your portfolio folder!

---

## Part B: Write the 1-Page Staff How-To Guide (2 hours)

Copy [`staff_howto_template.md`](staff_howto_template.md) to `my_staff_howto_guide.md` and fill it out so a brand-new staff member who has **never seen Apps Script or automation** can follow it calmly in 3 minutes.

**Plain-English Test:** Read your guide out loud (or hand it to a friend). Remove any jargon like "trigger payload," "JSON," or "webhook"—replace it with exact button names and what the person will actually see on screen.

---

## Deliverable
- Working Google Form + Sheet automation (with 2 verification screenshots)
- `my_staff_howto_guide.md` (1-page plain-English guide including a "How to Pause/Turn Off" section!)
