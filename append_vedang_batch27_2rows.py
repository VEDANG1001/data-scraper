"""
append_vedang_batch27_2rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Rajiv Inamdar",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/rajivinamdar",
        "email":          "rajiv.inamdar@lhsmail.in",
        "website":        "http://www.lhsmail.in",
        "company":        "Lighthouse Partners India",
        "head_count":     "11-50",
        "mobile_no":      "+91 11 4063 0445",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Vikas Khosla",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vikaskhoslaeta",
        "email":          "vikas@eta.in",
        "website":        "https://www.eta.in",
        "company":        "Executive Tracks Associates",
        "head_count":     "51-200",
        "mobile_no":      "+91 124 437 3860",
    }
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 27 — 2 LEADS -> TAB: Vedang")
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
