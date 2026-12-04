"""Build the Harborlight Community Pantry SQLite database for Lab 2 & Lab 6.

Run with:
    python datasets/seed_database.py

Creates:
    datasets/harborlight_pantry.db

Tables:
    - donors        (20 rows — includes 1 intentional duplicate donor & 2 missing emails)
    - donations     (46 rows — includes 1 refunded/negative adjustment row to catch!)
    - distributions (36 rows — weekly pantry distributions across 3 neighborhoods)
"""

from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "harborlight_pantry.db"


def seed() -> None:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE donors (
            donor_id INTEGER PRIMARY KEY,
            full_name TEXT NOT NULL,
            email TEXT,
            donor_type TEXT NOT NULL,      -- 'Individual', 'Local Business', 'Foundation'
            neighborhood TEXT NOT NULL,
            joined_date TEXT NOT NULL
        );

        CREATE TABLE donations (
            donation_id INTEGER PRIMARY KEY,
            donor_id INTEGER NOT NULL,
            donation_date TEXT NOT NULL,   -- YYYY-MM-DD
            amount_usd REAL NOT NULL,
            campaign TEXT NOT NULL,        -- 'General Fund', 'Back-to-School', 'Winter Warmth'
            is_recurring INTEGER NOT NULL, -- 1 = yes, 0 = no
            status TEXT NOT NULL,          -- 'completed' or 'refunded'
            FOREIGN KEY (donor_id) REFERENCES donors(donor_id)
        );

        CREATE TABLE distributions (
            dist_id INTEGER PRIMARY KEY,
            dist_date TEXT NOT NULL,       -- YYYY-MM-DD
            neighborhood TEXT NOT NULL,    -- 'Harborview', 'Oakridge', 'Southside'
            households_served INTEGER NOT NULL,
            pounds_food REAL NOT NULL,
            volunteer_hours REAL NOT NULL
        );
        """
    )

    # Note: Donor 1 and Donor 19 are intentionally the SAME person ("Maria Lopez" / "M. Lopez")
    # with the same email in different casing — a real-world data trap for Lab 2!
    donors = [
        (1, "Maria Lopez", "maria.lopez@example.com", "Individual", "Harborview", "2025-02-14"),
        (2, "Harbor Roasters Coffee", "giving@harborroasters.example.com", "Local Business", "Harborview", "2025-01-10"),
        (3, "David Kim", "dkim@example.com", "Individual", "Oakridge", "2025-03-22"),
        (4, "Cascadia Mutual Foundation", "grants@cascadiamutual.example.org", "Foundation", "Downtown", "2024-11-01"),
        (5, "Grace Chen", "gchen@example.com", "Individual", "Southside", "2025-04-05"),
        (6, "Robert Klein", "rklein@example.com", "Individual", "Oakridge", "2026-08-29"),
        (7, "Pine Street Bakery", "hello@pinestbakery.example.com", "Local Business", "Southside", "2025-06-18"),
        (8, "Amina Yusuf", "amina.y@example.com", "Individual", "Harborview", "2025-09-12"),
        (9, "Thomas Wright", None, "Individual", "Southside", "2025-10-03"),
        (10, "Oakridge Credit Union", "community@oakridgecu.example.org", "Local Business", "Oakridge", "2025-01-25"),
        (11, "Sandra Patel", "spatel.home@example.com", "Individual", "Harborview", "2026-01-11"),
        (12, "James O'Neill", "joneill@example.com", "Individual", "Oakridge", "2026-02-19"),
        (13, "Bayview Civic Fund", "awards@bayviewcivic.example.org", "Foundation", "Downtown", "2025-05-01"),
        (14, "Keiko Tanaka", "ktanaka@example.com", "Individual", "Harborview", "2026-03-08"),
        (15, "Victor Alvarez", None, "Individual", "Southside", "2026-04-17"),
        (16, "Greenleaf Grocery Co-op", "partners@greenleaf.example.com", "Local Business", "Harborview", "2025-07-04"),
        (17, "Hannah Brooks", "hbrooks@example.com", "Individual", "Oakridge", "2026-05-20"),
        (18, "Nadia Hassan", "nhassan@example.com", "Individual", "Southside", "2026-06-15"),
        (19, "M. Lopez", "MARIA.LOPEZ@EXAMPLE.COM", "Individual", "Harborview", "2026-09-01"),
        (20, "Caleb Foster", "cfoster@example.com", "Individual", "Downtown", "2026-07-22"),
    ]
    cur.executemany("INSERT INTO donors VALUES (?, ?, ?, ?, ?, ?)", donors)

    # Donations across Q3 & Q4 2026 (Jul - Nov 2026)
    # Note: Donation 45 is Robert Klein's duplicate charge that was refunded (-50.00, status='refunded')
    # and Donation 44 is the duplicate $50 charge (status='refunded') so learners check status='completed'!
    donations = [
        (1, 1, "2026-07-05", 75.00, "General Fund", 1, "completed"),
        (2, 2, "2026-07-08", 500.00, "General Fund", 1, "completed"),
        (3, 3, "2026-07-12", 100.00, "Back-to-School", 0, "completed"),
        (4, 4, "2026-07-15", 5000.00, "Back-to-School", 0, "completed"),
        (5, 5, "2026-07-20", 150.00, "General Fund", 0, "completed"),
        (6, 7, "2026-07-25", 350.00, "General Fund", 1, "completed"),
        (7, 8, "2026-07-28", 50.00, "General Fund", 1, "completed"),
        (8, 10, "2026-08-01", 1200.00, "Back-to-School", 0, "completed"),
        (9, 1, "2026-08-05", 75.00, "General Fund", 1, "completed"),
        (10, 2, "2026-08-08", 500.00, "General Fund", 1, "completed"),
        (11, 5, "2026-08-14", 150.00, "Back-to-School", 0, "completed"),
        (12, 9, "2026-08-18", 200.00, "Back-to-School", 0, "completed"),
        (13, 11, "2026-08-21", 120.00, "Back-to-School", 0, "completed"),
        (14, 16, "2026-08-24", 800.00, "Back-to-School", 0, "completed"),
        (15, 7, "2026-08-25", 350.00, "General Fund", 1, "completed"),
        (16, 8, "2026-08-28", 50.00, "General Fund", 1, "completed"),
        (17, 6, "2026-09-01", 50.00, "General Fund", 1, "completed"),
        (18, 19, "2026-09-02", 250.00, "Back-to-School", 0, "completed"),
        (19, 1, "2026-09-05", 75.00, "General Fund", 1, "completed"),
        (20, 2, "2026-09-08", 500.00, "General Fund", 1, "completed"),
        (21, 12, "2026-09-12", 85.00, "General Fund", 0, "completed"),
        (22, 13, "2026-09-15", 3500.00, "General Fund", 0, "completed"),
        (23, 14, "2026-09-19", 100.00, "General Fund", 1, "completed"),
        (24, 7, "2026-09-25", 350.00, "General Fund", 1, "completed"),
        (25, 8, "2026-09-28", 50.00, "General Fund", 1, "completed"),
        (26, 6, "2026-10-01", 50.00, "General Fund", 1, "completed"),
        (27, 1, "2026-10-05", 75.00, "General Fund", 1, "completed"),
        (28, 2, "2026-10-08", 500.00, "Winter Warmth", 1, "completed"),
        (29, 15, "2026-10-10", 60.00, "Winter Warmth", 0, "completed"),
        (30, 16, "2026-10-14", 900.00, "Winter Warmth", 0, "completed"),
        (31, 17, "2026-10-16", 125.00, "Winter Warmth", 0, "completed"),
        (32, 14, "2026-10-19", 100.00, "General Fund", 1, "completed"),
        (33, 18, "2026-10-22", 75.00, "Winter Warmth", 0, "completed"),
        (34, 7, "2026-10-25", 350.00, "Winter Warmth", 1, "completed"),
        (35, 8, "2026-10-28", 50.00, "General Fund", 1, "completed"),
        (36, 20, "2026-10-30", 300.00, "Winter Warmth", 0, "completed"),
        (37, 6, "2026-11-01", 50.00, "General Fund", 1, "completed"),
        (38, 6, "2026-11-01", 50.00, "General Fund", 1, "refunded"),
        (39, 1, "2026-11-05", 75.00, "Winter Warmth", 1, "completed"),
        (40, 2, "2026-11-08", 500.00, "Winter Warmth", 1, "completed"),
        (41, 4, "2026-11-10", 4000.00, "Winter Warmth", 0, "completed"),
        (42, 10, "2026-11-12", 1500.00, "Winter Warmth", 0, "completed"),
        (43, 19, "2026-11-14", 150.00, "Winter Warmth", 0, "completed"),
        (44, 14, "2026-11-19", 100.00, "General Fund", 1, "completed"),
        (45, 7, "2026-11-25", 350.00, "Winter Warmth", 1, "completed"),
        (46, 8, "2026-11-28", 50.00, "General Fund", 1, "completed"),
    ]
    cur.executemany("INSERT INTO donations VALUES (?, ?, ?, ?, ?, ?, ?)", donations)

    # Monthly-style biweekly distributions across 3 neighborhoods (Jul - Nov 2026)
    distributions = [
        (1, "2026-07-04", "Harborview", 82, 2460.0, 44.0),
        (2, "2026-07-04", "Oakridge", 54, 1620.0, 30.0),
        (3, "2026-07-04", "Southside", 96, 2880.0, 52.0),
        (4, "2026-07-18", "Harborview", 88, 2640.0, 46.0),
        (5, "2026-07-18", "Oakridge", 58, 1740.0, 32.0),
        (6, "2026-07-18", "Southside", 104, 3120.0, 54.0),
        (7, "2026-08-01", "Harborview", 91, 2730.0, 48.0),
        (8, "2026-08-01", "Oakridge", 62, 1860.0, 34.0),
        (9, "2026-08-01", "Southside", 112, 3360.0, 58.0),
        (10, "2026-08-15", "Harborview", 95, 2850.0, 48.0),
        (11, "2026-08-15", "Oakridge", 65, 1950.0, 35.0),
        (12, "2026-08-15", "Southside", 118, 3540.0, 60.0),
        (13, "2026-09-05", "Harborview", 90, 2700.0, 45.0),
        (14, "2026-09-05", "Oakridge", 60, 1800.0, 33.0),
        (15, "2026-09-05", "Southside", 115, 3450.0, 58.0),
        (16, "2026-09-19", "Harborview", 94, 2820.0, 46.0),
        (17, "2026-09-19", "Oakridge", 63, 1890.0, 34.0),
        (18, "2026-09-19", "Southside", 122, 3660.0, 62.0),
        (19, "2026-10-03", "Harborview", 102, 3060.0, 50.0),
        (20, "2026-10-03", "Oakridge", 68, 2040.0, 36.0),
        (21, "2026-10-03", "Southside", 131, 3930.0, 64.0),
        (22, "2026-10-17", "Harborview", 108, 3240.0, 52.0),
        (23, "2026-10-17", "Oakridge", 72, 2160.0, 38.0),
        (24, "2026-10-17", "Southside", 138, 4140.0, 66.0),
        (25, "2026-11-07", "Harborview", 118, 3540.0, 56.0),
        (26, "2026-11-07", "Oakridge", 79, 2370.0, 40.0),
        (27, "2026-11-07", "Southside", 149, 4470.0, 72.0),
        (28, "2026-11-21", "Harborview", 126, 3780.0, 60.0),
        (29, "2026-11-21", "Oakridge", 84, 2520.0, 42.0),
        (30, "2026-11-21", "Southside", 160, 4800.0, 76.0),
    ]
    cur.executemany("INSERT INTO distributions VALUES (?, ?, ?, ?, ?, ?)", distributions)

    conn.commit()
    DB_PATH.write_bytes(conn.serialize())
    conn.close()
    print(f"Created {DB_PATH} successfully ({DB_PATH.stat().st_size:,} bytes).")


if __name__ == "__main__":
    seed()
