-- Lab 2 Starter SQL Queries for Harborlight Community Pantry
-- Load datasets/harborlight_pantry.db into https://sqliteonline.com/

-- ============================================================
-- STEP 2: EXPLORE THE DATA FIRST
-- ============================================================

-- 1. Check all donation statuses (spot any refunded rows!)
SELECT status, COUNT(*) AS row_count, SUM(amount_usd) AS total_usd
FROM donations
GROUP BY status;

-- 2. Inspect donors sorted by lowercase email (spot duplicates or NULLs!)
SELECT donor_id, full_name, email, donor_type
FROM donors
ORDER BY LOWER(email);

-- ============================================================
-- STEP 3: YOUR 5 BOARD & GRANT QUERIES
-- Ask Claude to help you write these, then run & verify each one!
-- ============================================================

-- Q1: Completed donation count and total USD
-- TODO: Write your query here


-- Q2: Completed donations grouped by campaign (highest first)
-- TODO: Write your query here


-- Q3: Completed donations by donor_type (with unique donor count)
-- TODO: Write your query here


-- Q4: Find duplicate donors sharing the same email (case-insensitive)
-- TODO: Write your query here


-- Q5a: Total households_served, pounds_food, volunteer_hours by neighborhood
-- TODO: Write your query here


-- Q5b: Monthly trend of households_served and pounds_food (SUBSTR(dist_date, 1, 7))
-- TODO: Write your query here
