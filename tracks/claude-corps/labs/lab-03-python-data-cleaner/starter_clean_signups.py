"""Lab 3 Starter Script: Clean Harborlight Pantry's messy volunteer signups CSV.

Works out-of-the-box in Google Colab or local Python 3 (uses only the Python standard library!).
In Google Colab: upload `messy_volunteer_signups.csv` to the Files pane, then run this script.
"""

import csv
from pathlib import Path

# Works whether you run in Google Colab (file in current folder) or locally from this repo
LOCAL_CSV = Path("messy_volunteer_signups.csv")
REPO_CSV = Path(__file__).resolve().parents[2] / "datasets" / "messy_volunteer_signups.csv" if "__file__" in globals() else LOCAL_CSV
INPUT_PATH = LOCAL_CSV if LOCAL_CSV.exists() else REPO_CSV


def clean_name(raw_name: str) -> str:
    """Trim extra spaces and convert to Title Case."""
    return " ".join(raw_name.strip().split()).title()


def clean_email(raw_email: str) -> str:
    """Trim spaces and lowercase email."""
    return raw_email.strip().lower()


def main() -> None:
    with INPUT_PATH.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"Loaded {len(rows)} raw volunteer signups from {INPUT_PATH.name}\n")

    # Preview the first 5 rows after basic name + email cleaning
    for row in rows[:5]:
        name = clean_name(row["full_name"])
        email = clean_email(row["email"])
        print(f"  {row['signup_id']} | {name:<18} | {email:<24} | shift={row['preferred_shift']!r}")

    print("\nNext steps (pair with Claude to build these one by one!):")
    print("  1. Standardize preferred_shift labels (e.g., 'sat am' -> 'Saturday Morning')")
    print("  2. Format 10-digit phone numbers as (XXX) XXX-XXXX (flag incomplete ones)")
    print("  3. Drop the staff test row (test@test.com) and deduplicate by email")
    print("  4. Write clean_volunteers.csv AND needs_human_review.csv (with review_reason)")


if __name__ == "__main__":
    main()
