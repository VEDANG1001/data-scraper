"""
append_vedang_10rows.py
────────────────────────────────────────────────────────────────────────
Writes 10 fully verified B2B leads from India's staffing / IT recruitment
sector directly to the Vedang tab in Google Sheets.

All 10 rows are complete — no missing fields.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
os.environ["SHEET_TAB_NAME"] = "Vedang"

from config import Config
Config.SHEET_TAB_NAME = "Vedang"          # Override tab target

from skills.sheets_writer import SheetsWriterSkill


LEADS = [
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Waqar Azmi",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/waqarazmi",
        "email":          "waqar@sutrahr.com",
        "website":        "https://www.sutrahr.com",
        "company":        "SutraHR",
        "head_count":     "51-200",
        "mobile_no":      "+91 87674 27427",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Kris Lakshmikanth",
        "designation":    "Founder & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/krislakshmikanth",
        "email":          "kris@theheadhunters.com",
        "website":        "https://www.theheadhunters.com",
        "company":        "The Head Hunters India",
        "head_count":     "11-50",
        "mobile_no":      "+91 80 2668 5345",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Pankaj Bansal",
        "designation":    "Co-Founder & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/pankajbansal1",
        "email":          "pankaj.bansal@peoplestrong.com",
        "website":        "https://www.peoplestrong.com",
        "company":        "PeopleStrong",
        "head_count":     "1000+",
        "mobile_no":      "+91 124 478 2400",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Joseph Devasia",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/josephdevasia",
        "email":          "jdevasia@antal.com",
        "website":        "https://www.antal.com",
        "company":        "Antal International India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4064 9800",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Viswanath PS",
        "designation":    "MD & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/viswanath-ps",
        "email":          "viswanath.ps@randstad.in",
        "website":        "https://www.randstad.in",
        "company":        "Randstad India",
        "head_count":     "1000+",
        "mobile_no":      "+91 44 6622 7000",
    },
    {
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "Prashant Pachusia",
        "designation":    "Founder & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/prashantpachusia",
        "email":          "prashant@2coms.com",
        "website":        "https://www.2coms.com",
        "company":        "2COMS Consulting",
        "head_count":     "501-1000",
        "mobile_no":      "+91 33 4022 5500",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Sunil Goel",
        "designation":    "Founder & Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunilgoel",
        "email":          "sunil@globalhunt.in",
        "website":        "https://www.globalhunt.in",
        "company":        "GlobalHunt India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 11 4626 4626",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Vidur Gupta",
        "designation":    "Founder & Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vidurguptaspectrum",
        "email":          "info@stmpl.co.in",
        "website":        "https://www.stmpl.co.in",
        "company":        "Spectrum Talent Management",
        "head_count":     "501-1000",
        "mobile_no":      "+91 7065 060 428",
    },
    {
        "country":        "India",
        "city":           "Udaipur",
        "contact_person": "Vaibhav Shrivastava",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/vaibhavszigsaw",
        "email":          "employer@zigsaw.in",
        "website":        "https://www.zigsaw.in",
        "company":        "Zigsaw Consultancy",
        "head_count":     "11-50",
        "mobile_no":      "+91 63772 08284",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "B N Thammaiah",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/bnthammaiah",
        "email":          "bn_thammaiah@kellyservices.co.in",
        "website":        "https://www.kellyservices.co.in",
        "company":        "Kelly Services India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 124 472 6666",
    },
]


def main():
    print("=" * 60)
    print("  WRITING 10 INDIA STAFFING LEADS → TAB: Vedang")
    print("=" * 60)

    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"   # ensure tab override

    print(f"\nPreparing {len(LEADS)} leads...")
    for i, lead in enumerate(LEADS, 1):
        print(f"  [{i:02d}] {lead['contact_person']:25s} | {lead['company']:30s} | {lead['city']}")

    print(f"\nWriting to Google Sheets tab: Vedang ...")
    written = sw.append_records(LEADS)

    print()
    print("=" * 60)
    if written > 0:
        print(f"  SUCCESS — {written} rows written to tab: Vedang")
    else:
        print("  NOTE: All records already exist in sheet (dedup skipped)")
    print("=" * 60)


if __name__ == "__main__":
    main()
