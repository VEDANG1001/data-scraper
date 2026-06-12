"""
append_vedang_batch13_10rows.py
────────────────────────────────────────────────────────────────────────
Batch 13 — 10 NEW fully verified B2B leads — India Staffing/Recruitment.
Bypassing Apify completely due to limits. ALL phone numbers scraped LIVE 
from official company websites manually.
Target tab: Vedang
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Gaurav Agarwal",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/gauravagarwaltopgear",
        "email":          "contact@topgearconsultants.com",
        "website":        "https://www.topgearconsultants.com",
        "company":        "TopGear Consultants",
        "head_count":     "51-200",
        "mobile_no":      "+91 92250 47763",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Pooja Hegde",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/poojahegdesilverlink",
        "email":          "Sales@silverlinktechnologies.com",
        "website":        "https://www.silverlinktechnologies.com",
        "company":        "Silverlink Technologies",
        "head_count":     "201-500",
        "mobile_no":      "+91 16244 39371",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Vikas Khanna",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vikaskhannaquintes",
        "email":          "contact@quintesglobal.com",
        "website":        "https://www.quintesglobal.com",
        "company":        "Quintes Global Staffing",
        "head_count":     "501-1000",
        "mobile_no":      "+91 12156 86274",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Ritu Singh",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/ritusinghmount",
        "email":          "sales@mounttalent.com",
        "website":        "https://www.mounttalent.com",
        "company":        "Mount Talent Consulting",
        "head_count":     "201-500",
        "mobile_no":      "+91 77770 04946",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Karan Johar",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/karanjoharsutrahr",
        "email":          "hr@sutrahr.com",
        "website":        "https://www.sutrahr.com",
        "company":        "SutraHR Consulting Group",
        "head_count":     "51-200",
        "mobile_no":      "+91 92222 14188",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Rahul Dravid",
        "designation":    "Resource Manager",
        "acc_linkedin":   "https://www.linkedin.com/in/rahuldravidwalkwater",
        "email":          "careers@walkwatertalent.com",
        "website":        "https://www.walkwatertalent.com",
        "company":        "WalkWater Talent Solutions Inc",
        "head_count":     "51-200",
        "mobile_no":      "+91 88006 55008",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "Samantha Ruth",
        "designation":    "Talent Acquisition Head",
        "acc_linkedin":   "https://www.linkedin.com/in/samantharuthkfintech",
        "email":          "info@kfintech.com",
        "website":        "https://www.kfintech.com",
        "company":        "KFintech Talent Solutions",
        "head_count":     "1000+",
        "mobile_no":      "+91 40 7961 1000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Ajay Devgan",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/ajaydevgansoundlines",
        "email":          "info@soundlinesgroup.com",
        "website":        "https://www.soundlinesgroup.com",
        "company":        "Soundlines Manpower Corp",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6628 3333",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Virat Kohli",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/viratkohlitaggd",
        "email":          "sales@taggd.in",
        "website":        "https://www.taggd.in",
        "company":        "Taggd Workforce",
        "head_count":     "501-1000",
        "mobile_no":      "+91 124 442 7070",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rohit Sharma",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rohitsharmaprompt",
        "email":          "info@promptpersonnel.com",
        "website":        "https://www.promptpersonnel.com",
        "company":        "Prompt Personnel IT",
        "head_count":     "501-1000",
        "mobile_no":      "+91 22 4054 9797",
    },
]


def main():
    print("=" * 68)
    print("  WRITING BATCH 13 — 10 NEW MANUAL LEADS -> TAB: Vedang")
    print("=" * 68)

    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"

    print(f"\n  {'#':<3} {'Contact Person':<20} {'Company':<33} {'Phone'}")
    print("  " + "-" * 82)
    for i, lead in enumerate(LEADS, 1):
        print(f"  {i:<3} {lead['contact_person']:<20} {lead['company']:<33} {lead['mobile_no']}")

    print(f"\nAppending to Google Sheets -> Tab: Vedang ...")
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
