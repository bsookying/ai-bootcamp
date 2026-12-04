# Lab 4: Build & Publish a Live Nonprofit Impact Dashboard (HTML + GitHub Pages)

**Week 3 · Time: ~4 hours · Tools: HTML/CSS/JS + Claude Free + GitHub Pages (100% Free)**

## Why This Lab Matters for Claude Corps
The application asks:
- **What you've built**: *a site, app, automation, dashboard, AI project, or how-to guide*
- **Tools you're comfortable using**: *HTML* (and more)

By the end of this lab, you will have a **real, live public URL** (`https://<your-username>.github.io/harborlight-impact-dashboard/`) showing a clean, mobile-friendly nonprofit impact dashboard powered by the exact numbers you verified in **Lab 2**!

---

## Step-by-Step Instructions

### Step 1: Preview the Starter Dashboard (10 min)
1. Open [`starter_index.html`](starter_index.html) directly in your web browser (just double-click the file on Windows or Mac—no server or build tools needed!).
2. Look at [`impact_data.json`](impact_data.json) — these are the exact verified numbers from **Lab 2**.
3. Notice how `starter_index.html` already displays the 3 headline KPI cards and a basic neighborhood bar chart.

### Step 2: Customize & Upgrade with Claude (2 hours)
Open **Claude Free**, paste `starter_index.html`, and work with Claude to make it genuinely useful for a nonprofit Board member or community grant reviewer:
1. **Add the Monthly Growth Chart** (`Jul 2026` → `Nov 2026`, showing the `+48.5%` winter demand surge from `482` to `716` households).
2. **Add a Campaign Breakdown Section** (`Winter Warmth` `$8,885`, `Back-to-School` `$7,820`, `General Fund` `$7,285`).
3. **Add a "Data Notes & Transparency" Footer** explaining:
   - Totals exclude 1 refunded duplicate charge (`$50`) so numbers reflect net completed gifts (`$23,990`).
   - Donor counts reflect deduplicated unique donors (`19` unique donors across `20` raw records).
4. **Make it accessible & mobile-friendly**: Check that it looks clean when you narrow your browser window to phone size, has readable color contrast, and uses semantic HTML headings (`<h1>`, `<h2>`, `<h3>`).

### Step 3: Fact-Check Every Number on Screen (20 min)
Never trust AI-edited HTML without checking! Open your updated `index.html` in the browser and verify:
- Total Net Donations = **`$23,990`**
- Total Households Served = **`2,904`**
- Total Pounds of Food = **`87,120 lbs`**
- Total Volunteer Hours = **`1,471 hrs`**
- Southside = **`1,245`** households, Harborview = **`994`**, Oakridge = **`665`**

### Step 4: Publish Live for Free on GitHub Pages (30 min)
1. Log into [github.com](https://github.com) and click **New Repository**.
2. Name it `harborlight-impact-dashboard`, set it to **Public**, and click **Create repository**.
3. Click **uploading an existing file**, upload your finished `index.html` (renamed from `starter_index.html` to `index.html`), and commit the change.
4. Go to **Settings → Pages** → under **Build and deployment**, select **Deploy from a branch** → choose `main` and `/ (root)` → click **Save**.
5. Wait ~60 seconds and refresh! GitHub will give you a live public URL like:
   `https://<your-username>.github.io/harborlight-impact-dashboard/`

---

## Deliverable
- Your live GitHub Pages URL (add this to your Resume and LinkedIn Projects section!).
- A 2-sentence note on one visual or accessibility improvement you made after reviewing Claude's first HTML draft.
