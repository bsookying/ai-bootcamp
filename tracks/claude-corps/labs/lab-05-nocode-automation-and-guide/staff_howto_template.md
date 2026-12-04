# How to Use the Harborlight Intake Alert System

**Written for:** Pantry Coordinators & Front-Desk Staff  
**Last Updated:** [YYYY-MM-DD] · **Maintained by:** [Your Name]

---

## What This Tool Does (In One Sentence)
Whenever someone submits the Harborlight Intake Form, their info is saved in our Google Sheet automatically—and if they mark **Urgent** or **Youth (Under 18)**, the coordinator gets an instant email alert.

---

## Daily 2-Minute Check
1. Open the Google Sheet: `[Link to Sheet]`
2. Look at the **Triage Status** column:
   - **Needs Human Follow-Up**: Call or email them today (especially Youth guardian waivers or 48-hour food needs).
   - **Standard Queue**: Review once on Thursday afternoon when building the weekly shift schedule.
3. Once you've handled a row, change **Triage Status** to **`Done`**.

---

## What This Tool Does NOT Do (Important Safety Rules)
- It does **not** automatically reply to community members—a real staff member always makes the first contact.
- It does **not** collect Social Security numbers, medical records, or financial account details. If a neighbor types private info into the Notes box, delete that cell and follow up by phone.

---

## How to Test That It's Still Working
1. Open the intake form (`[Link to Form]`) and submit a test entry with your own name and **`Urgent Need`** selected.
2. Confirm you receive an alert email within 2 minutes.
3. Delete your test row from the bottom of the Google Sheet.

---

## How to Pause or Turn Off the Email Alerts (If Anything Goes Wrong)
1. Open the Google Sheet → click **Extensions → Apps Script** at the top.
2. Click the **Triggers** icon (looks like a small clock) on the left menu.
3. Click the three dots (`⋮`) next to `onFormSubmit` → click **Delete trigger**.
4. *(Your Google Form and Sheet will keep collecting responses normally—only the automatic emails stop!)*
