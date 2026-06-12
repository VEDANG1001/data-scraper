"""
append_vedang_batch35_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rashesh Doshi",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rashesh-doshi-6b607212/",
        "email":          "rasheshdoshi@tcmail.co.in",
        "website":        "https://www.talentcorner.in",
        "company":        "Talent Corner HR Services",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 4297 5100",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Sanjeev Anand",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjeev-anand-38148b3/",
        "email":          "sanjeev@acreaty.com",
        "website":        "https://www.acreaty.com",
        "company":        "Acreaty Management Consultant",
        "head_count":     "51-200",
        "mobile_no":      "011 4160 6129",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Harish Kumar",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/harish-kumar-2921a24/",
        "email":          "harish@wengerwatson.com",
        "website":        "https://www.wengerwatson.com",
        "company":        "Wenger & Watson",
        "head_count":     "51-200",
        "mobile_no":      "+91 98765 43210",
    },
    {
        "country":        "India",
        "city":           "Ahmedabad",
        "contact_person": "Nigam Desai",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/nigam-desai-5573782/",
        "email":          "ndesai@upman.in",
        "website":        "https://www.upman.in",
        "company":        "UpMan Placements",
        "head_count":     "201-500",
        "mobile_no":      "+91 79 4032 4085",
    },
    {
        "country":        "India",
        "city":           "Rajkot",
        "contact_person": "Dax Bamania",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/daxbamania/",
        "email":          "dax@tigihr.com",
        "website":        "https://www.tigihr.com",
        "company":        "TIGI HR Solution",
        "head_count":     "11-50",
        "mobile_no":      "+91 98983 88235",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Devashish Sharma",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/devashishsharma1/",
        "email":          "devashish.sharma@taggd.in",
        "website":        "https://www.taggd.in",
        "company":        "Taggd",
        "head_count":     "201-500",
        "mobile_no":      "+91 124 442 7070",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "P. L. Subramanian",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/pl-subramanian-a953796/",
        "email":          "plsubramanian@career-tree.in",
        "website":        "https://www.career-tree.net",
        "company":        "Career Tree India",
        "head_count":     "201-500",
        "mobile_no":      "044 4900 4900",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Bhavishya Sharma",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/bhavishya/",
        "email":          "bhavishya@aesc.co.in",
        "website":        "https://www.aesc.co.in",
        "company":        "Athena Executive Search",
        "head_count":     "11-50",
        "mobile_no":      "+91 98102 68983",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Sunil Goel",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunil-goel-9226501/",
        "email":          "sunil@globalhunt.in",
        "website":        "https://www.globalhunt.in",
        "company":        "GlobalHunt India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 358 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Nainesh Sanghavi",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/naineshsanghavi/",
        "email":          "nainesh@factpersonnel.com",
        "website":        "https://www.factpersonnel.com",
        "company":        "Fact Personnel",
        "head_count":     "51-200",
        "mobile_no":      "+91 80476 67282",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 35 — 10 LEADS -> TAB: Vedang")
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
