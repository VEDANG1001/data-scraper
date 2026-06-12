"""
append_vedang_batch26_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Amit Agarwal",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/amitag",
        "email":          "a.agarwal@stantonchase.com",
        "website":        "https://www.stantonchase.com",
        "company":        "Stanton Chase India",
        "head_count":     "201-500",
        "mobile_no":      "+91 80 4632 5000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Preety Kumar",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/preetykumar",
        "email":          "preety.kumar@amrop.in",
        "website":        "https://www.amrop.com",
        "company":        "Amrop India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6642 4600",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Rahul Shah",
        "designation":    "Co-Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/rahulshahww",
        "email":          "rahul.shah@walkwatertalent.com",
        "website":        "https://www.walkwatertalent.com",
        "company":        "WalkWater Talent Advisors",
        "head_count":     "51-200",
        "mobile_no":      "+91 99720 94034",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Waseem",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/waseemnative",
        "email":          "waseem@nativeworld.com",
        "website":        "https://nativeworld.com",
        "company":        "Native",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6862 2727",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Sandeep Murthy",
        "designation":    "Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/sandeepmurthylonghouse",
        "email":          "sandeep@longhouse.in",
        "website":        "https://www.longhouse.in",
        "company":        "Longhouse Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 98807 31941",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Navnit Singh",
        "designation":    "Chairman",
        "acc_linkedin":   "https://www.linkedin.com/in/navnitsinghkornferry",
        "email":          "navnit.singh@kornferry.com",
        "website":        "https://www.kornferry.com",
        "company":        "Korn Ferry India",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4019 8282",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Sonal Arun",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sonalarun",
        "email":          "sonal.arun@grafton.com",
        "website":        "https://www.grafton.com",
        "company":        "Grafton Recruitment India",
        "head_count":     "1000+",
        "mobile_no":      "+91 120 451 0900",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Rajeev",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/rajeevstrivex",
        "email":          "rajeev@strivex.com",
        "website":        "https://www.strivex.com",
        "company":        "Strivex Consulting",
        "head_count":     "11-50",
        "mobile_no":      "+91 80478 27071",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Dinesh Mirchandani",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/dineshmirchandani",
        "email":          "dinesh.mirchandani@boyden.com",
        "website":        "https://www.boyden.in",
        "company":        "Boyden India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4345 7724",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Anil Gaba",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/anilgaba",
        "email":          "agaba@optionsgroup.com",
        "website":        "https://www.optionsgroup.com",
        "company":        "Options Group India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6129 3200",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 26 — 10 LEADS -> TAB: Vedang")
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
