"""
append_vedang_batch25_1row.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Sanjay Shetty",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjayshetty",
        "email":          "sanjay.shetty@rgf-professional.com",
        "website":        "https://www.rgf-professional.com",
        "company":        "RGF Professional Recruitment India",
        "head_count":     "201-500",
        "mobile_no":      "+91 11 3098 2455",
    }
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 25 — 1 LEAD -> TAB: Vedang")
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
