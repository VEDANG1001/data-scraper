"""
append_vedang_batch17_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sudhir Agarwal",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sudhiragarwalsinclus",
        "email":          "info@sinclus.com",
        "website":        "https://www.sinclus.com",
        "company":        "Sinclus Engineering & Consulting",
        "head_count":     "501-1000",
        "mobile_no":      "+91 22 4091 3333",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Amit Sharma",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/amitsharmadss",
        "email":          "info@dss-hr.com",
        "website":        "https://www.dss-hr.com",
        "company":        "Dynamic Staffing Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 11 4041 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sanjay Varghese",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjayvarghesejvi",
        "email":          "info@jvi-global.com",
        "website":        "https://www.jvi-global.com",
        "company":        "Jerry Varghese International",
        "head_count":     "1000+",
        "mobile_no":      "+91 22 6722 2222",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Kamal Aggarwal",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kamalaggarwalmindlance",
        "email":          "info@mindlance.com",
        "website":        "https://www.mindlance.com",
        "company":        "Mindlance India",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4614 1000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Pravin Kutty",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/pravinkuttyallegis",
        "email":          "info@allegisgroup.com",
        "website":        "https://www.allegisgroup.com",
        "company":        "Allegis Group India",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 3070 6000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Sidharth Agarwal",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sidharthagarwalspectrum",
        "email":          "info@sthr.co",
        "website":        "https://www.spectrumtalent.co.in",
        "company":        "Spectrum Talent Management",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 425 8857",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Ritu Mehta",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/ritumehtaisearch",
        "email":          "info@isearchworldwide.co.in",
        "website":        "https://www.isearchworldwide.co.in",
        "company":        "Isearch Worldwide India",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 2490 0000",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Prashant Sharma",
        "designation":    "Resource Manager",
        "acc_linkedin":   "https://www.linkedin.com/in/prashantsharmapms",
        "email":          "info@pmsindya.com",
        "website":        "https://www.pmsindya.com",
        "company":        "PMS Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 11 2613 2222",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Arindam Chaudhuri",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/arindamchaudhuriplanman",
        "email":          "query@planmanconsulting.com",
        "website":        "https://www.planmanconsulting.com",
        "company":        "Planman Consulting",
        "head_count":     "1000+",
        "mobile_no":      "+91 11 4179 9000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sunit Mehra",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunitmehrahuntpartners",
        "email":          "info@huntpartners.com",
        "website":        "https://www.huntpartners.com",
        "company":        "Hunt Partners",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 6622 4000",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 17 — 10 NEW MANUAL LEADS -> TAB: Vedang")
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
