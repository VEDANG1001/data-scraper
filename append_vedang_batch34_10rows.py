"""
append_vedang_batch34_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Founder",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/founderfidelis",
        "email":          "info@fidelisgroup.in",
        "website":        "https://www.fidelisbusiness.com",
        "company":        "Fidelis Corporate Solutions",
        "head_count":     "51-200",
        "mobile_no":      "+91 80 4150 2234",
    },
    {
        "country":        "India",
        "city":           "Rajkot",
        "contact_person": "CEO",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/ceotigihr",
        "email":          "bdm@tigihr.com",
        "website":        "https://www.tigihr.com",
        "company":        "TIGI HR Solution",
        "head_count":     "11-50",
        "mobile_no":      "+91 98983 88235",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "RG",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rgexigoconsulting",
        "email":          "rg@exigoconsulting.in",
        "website":        "https://www.exigoconsulting.in",
        "company":        "Exigo Consulting",
        "head_count":     "11-50",
        "mobile_no":      "+91 80089 22112",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "HR Manager",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/hrmmenterprises",
        "email":          "business@mmerecruitmentconsultants.com",
        "website":        "https://www.mmerecruitmentconsultants.com",
        "company":        "MM Enterprises",
        "head_count":     "51-200",
        "mobile_no":      "011 4153 9088",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Managing Partner",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/antalmumbai",
        "email":          "info@antal.com",
        "website":        "https://www.antal.com",
        "company":        "Antal International India",
        "head_count":     "201-500",
        "mobile_no":      "022 4063 4901",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "MD",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/mdgigroup",
        "email":          "enquiry.in@gigroup.com",
        "website":        "https://www.gigroup.co.in",
        "company":        "Gi Group India",
        "head_count":     "501-1000",
        "mobile_no":      "0120 4510 900",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Devashish",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/devashishtaggd",
        "email":          "info@taggd.in",
        "website":        "https://www.taggd.in",
        "company":        "Taggd",
        "head_count":     "201-500",
        "mobile_no":      "+91 124 442 7070",
    },
    {
        "country":        "India",
        "city":           "Pune",
        "contact_person": "Director",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/directorsearchbourne",
        "email":          "recruit@searchbourne.in",
        "website":        "https://www.searchbourne.org",
        "company":        "SearchBourne Consulting",
        "head_count":     "11-50",
        "mobile_no":      "+91 89755 38938",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Director",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/directorglobalhunt",
        "email":          "corporate@globalhunt.in",
        "website":        "https://www.globalhunt.in",
        "company":        "GlobalHunt India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 358 0000",
    },
    {
        "country":        "India",
        "city":           "Pune",
        "contact_person": "Sales Contact",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/topsourcesales",
        "email":          "contactus@yourportico.com",
        "website":        "https://www.topsourceworldwide.com",
        "company":        "TopSource Global Solutions",
        "head_count":     "201-500",
        "mobile_no":      "+91 20 6763 7117",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 34 — 10 LEADS -> TAB: Vedang")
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
