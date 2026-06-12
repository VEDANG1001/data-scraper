"""
append_vedang_batch14_makeup.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Pune",
        "contact_person": "Gaurav Sharma",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/gauravsharmacatenon",
        "email":          "info@catenon.in",
        "website":        "https://www.catenon.in",
        "company":        "Catenon India Staffing",
        "head_count":     "51-200",
        "mobile_no":      "+91 20 6645 8500",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Ashish Agarwal",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ashishagarwaldimensions",
        "email":          "contact@dimensionshrd.com",
        "website":        "https://www.dimensionshrd.com",
        "company":        "Dimensions HRD",
        "head_count":     "51-200",
        "mobile_no":      "+91 11 4165 5280",
    }
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 14 (MAKEUP) — 2 NEW MANUAL LEADS -> TAB: Vedang")
    print("=" * 68)

    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"
    written = sw.append_records(LEADS)
    print(f"\nSUCCESS: {written} new unique rows written to tab: Vedang")

if __name__ == "__main__":
    main()
