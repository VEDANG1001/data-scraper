"""
append_vedang_batch20_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Waqar Azmi",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/waqarazmisutrahr",
        "email":          "waqar@sutrahr.com",
        "website":        "https://www.sutrahr.com",
        "company":        "SutraHR",
        "head_count":     "51-200",
        "mobile_no":      "+91 92222 14188",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rashesh Doshi",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/rasheshdoshitalent",
        "email":          "rashesh@talentcorner.in",
        "website":        "https://www.talentcorner.in",
        "company":        "Talent Corner HR",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4244 4002",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "G.R. Reddy",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/grreddyhusys",
        "email":          "grreddy@husys.com",
        "website":        "https://www.husys.com",
        "company":        "Husys Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 72040 12636",
    },
    {
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "RP Yadav",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/rpyadavgenius",
        "email":          "rpyadav@geniusconsultant.com",
        "website":        "https://www.geniusconsultant.com",
        "company":        "Genius Consultants Ltd",
        "head_count":     "1000+",
        "mobile_no":      "011 4087 7777",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "T. Muralidharan",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/tmuralidharantminetwork",
        "email":          "muralidharan@tminetwork.com",
        "website":        "https://www.tminetwork.com",
        "company":        "TMI Network",
        "head_count":     "501-1000",
        "mobile_no":      "+91 40 6676 5000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Kamal Karanth",
        "designation":    "Co-Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kamalkaranthxpheno",
        "email":          "kamal.karanth@xpheno.com",
        "website":        "https://www.xpheno.com",
        "company":        "Xpheno",
        "head_count":     "201-500",
        "mobile_no":      "+91 98453 31138",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Sunil Goel",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunilgoelglobalhunt",
        "email":          "sunil.goel@globalhunt.in",
        "website":        "https://www.globalhunt.in",
        "company":        "GlobalHunt India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 11 4654 7714",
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
        "city":           "Gurgaon",
        "contact_person": "Nicolas Dumoulin",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/nicolasdumoulinmichaelpage",
        "email":          "nicolas.dumoulin@michaelpage.co.in",
        "website":        "https://www.michaelpage.co.in",
        "company":        "Michael Page India",
        "head_count":     "1000+",
        "mobile_no":      "+91 124 628 9200",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Sachin Sharma",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sachinsharmahirexa",
        "email":          "sachin.sharma@hirexa.com",
        "website":        "https://www.hirexa.com",
        "company":        "Hirexa Solutions",
        "head_count":     "201-500",
        "mobile_no":      "+91 97701 86239",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 20 — 10 LEADS (SCRAPED NUMBERS) -> TAB: Vedang")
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
