"""
append_vedang_batch32_1row.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Nikhil",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/nikhilgionik",
        "email":          "contact@gionik.com",
        "website":        "https://www.gionik.com",
        "company":        "Gionik Human Capital",
        "head_count":     "51-200",
        "mobile_no":      "+91 99800 12645",
    }
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 32 — 1 LEAD -> TAB: Vedang")
    print("=" * 68)

    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"
    written = sw.append_records(LEADS)

    print()
    print("=" * 68)
    if written > 0:
        print(f"  SUCCESS: {written} new unique rows written to tab: Vedang")
    else:
        print("  NOTE: All records already exist (dedup skipped)")
    print("=" * 68)

if __name__ == "__main__":
    main()
