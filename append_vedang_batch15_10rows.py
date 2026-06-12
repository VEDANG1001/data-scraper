"""
append_vedang_batch15_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Anshuman Das",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/anshumandascareernet",
        "email":          "sales@careernet.in",
        "website":        "https://www.careernet.in",
        "company":        "CareerNet Consulting",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6656 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Joseph Devasia",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/josephdevasiaantal",
        "email":          "info@antal.com",
        "website":        "https://www.antal.com",
        "company":        "Antal International India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4063 4949",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Udit Mittal",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/uditmittalunison",
        "email":          "udit@unisoninternational.net",
        "website":        "https://www.unisoninternational.net",
        "company":        "Unison International",
        "head_count":     "201-500",
        "mobile_no":      "+91 11 4235 6000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Vijay Gogoi",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vijaygogoicornerstone",
        "email":          "vijay@cornerstone.co.in",
        "website":        "https://www.cornerstone.co.in",
        "company":        "Cornerstone India",
        "head_count":     "51-200",
        "mobile_no":      "+91 98201 38189",
    },
    {
        "country":        "India",
        "city":           "Trichy",
        "contact_person": "Syed Ahmed",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/syedahmedvdart",
        "email":          "info@vdart.com",
        "website":        "https://www.vdart.com",
        "company":        "VDart Staffing India",
        "head_count":     "1000+",
        "mobile_no":      "+91 431 276 5651",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Kartik Varma",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/kartikvarmaelixir",
        "email":          "info@elixir-consulting.com",
        "website":        "https://www.elixir-consulting.com",
        "company":        "Elixir Consulting",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6608 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sanjeev Dixit",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjeevdixithrmantra",
        "email":          "sales@hrmantra.com",
        "website":        "https://www.hrmantra.com",
        "company":        "HR Mantra Solutions",
        "head_count":     "51-200",
        "mobile_no":      "+91 91673 66344",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Saraswathi KP",
        "designation":    "Resource Manager",
        "acc_linkedin":   "https://www.linkedin.com/in/saraswathikpheadhunters",
        "email":          "info@headhuntersindia.com",
        "website":        "https://www.headhuntersindia.com",
        "company":        "Headhunters India",
        "head_count":     "51-200",
        "mobile_no":      "+91 80 4112 0000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Aditya Narayan",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/adityanarayanciel",
        "email":          "info@cielhr.com",
        "website":        "https://www.cielhr.com",
        "company":        "CIEL HR Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 78160 00000",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Mukesh Kumar",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/mukeshkumarsymmetrical",
        "email":          "info@symmetrical.in",
        "website":        "https://www.symmetrical.in",
        "company":        "Symmetrical Global Search",
        "head_count":     "201-500",
        "mobile_no":      "+91 11 4980 0000",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 15 — 10 NEW MANUAL LEADS -> TAB: Vedang")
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
