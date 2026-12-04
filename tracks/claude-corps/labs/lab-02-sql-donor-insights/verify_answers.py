"""Self-check script for Lab 2: prints verified ground-truth metrics from harborlight_pantry.db.

Run with:
    python labs/lab-02-sql-donor-insights/verify_answers.py
"""

from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parents[2] / "datasets" / "harborlight_pantry.db"


def main() -> None:
    conn = sqlite3.connect(":memory:")
    conn.deserialize(DB_PATH.read_bytes())
    cur = conn.cursor()

    print("=== 1. Donation Totals (Watch out for refunded rows!) ===")
    all_cnt, all_sum = cur.execute(
        "SELECT COUNT(*), SUM(amount_usd) FROM donations"
    ).fetchone()
    ok_cnt, ok_sum = cur.execute(
        "SELECT COUNT(*), SUM(amount_usd) FROM donations WHERE status = 'completed'"
    ).fetchone()
    print(f"All rows (WRONG if unfiltered): {all_cnt} rows, ${all_sum:,.2f}")
    print(f"Completed only (CORRECT):       {ok_cnt} rows, ${ok_sum:,.2f}\n")

    print("=== 2. Completed Donations by Campaign ===")
    for campaign, cnt, total in cur.execute(
        """
        SELECT campaign, COUNT(*), SUM(amount_usd)
        FROM donations
        WHERE status = 'completed'
        GROUP BY campaign
        ORDER BY SUM(amount_usd) DESC
        """
    ):
        print(f"  {campaign:<16} | {cnt:2d} gifts | ${total:,.2f}")

    print("\n=== 3. Completed Donations by Donor Type ===")
    for dtype, raw_cnt, dedup_cnt, total in cur.execute(
        """
        SELECT
            d.donor_type,
            COUNT(DISTINCT d.donor_id),
            COUNT(DISTINCT LOWER(COALESCE(d.email, d.full_name))),
            SUM(n.amount_usd)
        FROM donations n
        JOIN donors d ON n.donor_id = d.donor_id
        WHERE n.status = 'completed'
        GROUP BY d.donor_type
        ORDER BY SUM(n.amount_usd) DESC
        """
    ):
        print(
            f"  {dtype:<16} | raw donors: {raw_cnt:2d} | deduped donors: {dedup_cnt:2d} | ${total:,.2f}"
        )

    print("\n=== 4. Duplicate Donor Trap (Maria Lopez / M. Lopez) ===")
    for row in cur.execute(
        """
        SELECT d.donor_id, d.full_name, d.email, COUNT(*), SUM(n.amount_usd)
        FROM donations n
        JOIN donors d ON n.donor_id = d.donor_id
        WHERE n.status = 'completed'
          AND LOWER(d.email) = 'maria.lopez@example.com'
        GROUP BY d.donor_id
        """
    ):
        print(f"  donor_id={row[0]} | {row[1]} ({row[2]}) | {row[3]} gifts | ${row[4]:,.2f}")

    print("\n=== 5. Distribution Totals by Neighborhood (Jul-Nov 2026) ===")
    for hood, hh, lbs, hrs in cur.execute(
        """
        SELECT neighborhood, SUM(households_served), SUM(pounds_food), SUM(volunteer_hours)
        FROM distributions
        GROUP BY neighborhood
        ORDER BY SUM(households_served) DESC
        """
    ):
        print(f"  {hood:<12} | {hh:4d} households | {lbs:8,.0f} lbs | {hrs:5,.0f} volunteer hrs")

    tot_hh, tot_lbs, tot_hrs = cur.execute(
        "SELECT SUM(households_served), SUM(pounds_food), SUM(volunteer_hours) FROM distributions"
    ).fetchone()
    print(f"  TOTAL        | {tot_hh:4d} households | {tot_lbs:8,.0f} lbs | {tot_hrs:5,.0f} volunteer hrs")

    print("\n=== 6. Monthly Distribution Trend ===")
    for ym, hh, lbs in cur.execute(
        """
        SELECT SUBSTR(dist_date, 1, 7) AS month, SUM(households_served), SUM(pounds_food)
        FROM distributions
        GROUP BY month
        ORDER BY month
        """
    ):
        print(f"  {ym} | {hh:4d} households | {lbs:8,.0f} lbs")


if __name__ == "__main__":
    main()
