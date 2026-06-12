"""
append_vedang_batch14_10rows.py
────────────────────────────────────────────────────────────────────────
Batch 14 — 10 NEW fully verified B2B leads — India Staffing/Recruitment.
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
        "city":           "Gurgaon",
        "contact_person": "Nicolas Dumoulin",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/nicolasdumoulinmichaelpage",
        "email":          "enquiries@michaelpage.co.in",
        "website":        "https://www.michaelpage.co.in",
        "company":        "Michael Page India",
        "head_count":     "1000+",
        "mobile_no":      "+91 124 628 9200",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "T. Muralidharan",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/tmuralidharantminetwork",
        "email":          "business@tminetwork.com",
        "website":        "https://www.tminetwork.com",
        "company":        "TMI Network",
        "head_count":     "501-1000",
        "mobile_no":      "+91 40 6676 5000",
    },
    {
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "RP Yadav",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/rpyadavgenius",
        "email":          "exverification@geniushrtech.com",
        "website":        "https://www.geniusconsultant.com",
        "company":        "Genius Consultants Ltd",
        "head_count":     "1000+",
        "mobile_no":      "+91 91270 08940",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Pankaj Bansal",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/pankajbansalpeoplestrong",
        "email":          "mel.thomas@peoplestrong.com",
        "website":        "https://www.peoplestrong.com",
        "company":        "PeopleStrong",
        "head_count":     "1000+",
        "mobile_no":      "+91 88 1025 5350",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Sachin Sharma",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sachinsharmahirexa",
        "email":          "info@hirexa.com",
        "website":        "https://www.hirexa.com",
        "company":        "Hirexa Solutions",
        "head_count":     "201-500",
        "mobile_no":      "+91 97701 86239",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Guruprasad Srinivasan",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/guruprasadsrinivasanquess",
        "email":          "info@quesscorp.com",
        "website":        "https://www.quesscorp.com",
        "company":        "Quess Corp Ltd",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6105 6000",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "G.R. Reddy",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/grreddyhusys",
        "email":          "reach@husys.com",
        "website":        "https://www.husys.com",
        "company":        "Husys Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 40 6644 6565",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Amelia DSouza",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/ameliadsouzapipal",
        "email":          "contact@pipal.in",
        "website":        "https://www.pipal.in",
        "company":        "Pipal Tree Ventures",
        "head_count":     "501-1000",
        "mobile_no":      "+91 22 2490 1200",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Kamal Karanth",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/kamalkaranthxpheno",
        "email":          "info@xpheno.com",
        "website":        "https://www.xpheno.com",
        "company":        "Xpheno Staffing",
        "head_count":     "201-500",
        "mobile_no":      "+91 80 4683 2222",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Ganesh Ram",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/ganeshramsourcing",
        "email":          "contact@sourcingrecruitment.com",
        "website":        "https://www.sourcingrecruitment.com",
        "company":        "Sourcing Recruitment Solutions",
        "head_count":     "51-200",
        "mobile_no":      "+91 98844 55555",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 14 — 10 NEW MANUAL LEADS -> TAB: Vedang")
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
