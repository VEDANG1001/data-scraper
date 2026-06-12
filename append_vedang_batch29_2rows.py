"""
append_vedang_batch29_2rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Amitav C",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/amitavc",
        "email":          "amitav@aventus.in",
        "website":        "http://www.aventus.in",
        "company":        "Aventus Partners India",
        "head_count":     "11-50",
        "mobile_no":      "+91 80477 88472",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Subhendu",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/subhendupylon",
        "email":          "subhendu@pylonmc.com",
        "website":        "https://www.pylonconsulting.com",
        "company":        "Pylon Management Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 73382 91001",
    }
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 29 — 2 LEADS -> TAB: Vedang")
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
