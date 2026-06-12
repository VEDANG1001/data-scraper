"""
append_vedang_batch30_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Kapil Sharma",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kapilsharmasp",
        "email":          "kapil@silverpeople.in",
        "website":        "https://www.silverpeople.in",
        "company":        "SilverPeople India",
        "head_count":     "51-200",
        "mobile_no":      "+91 96204 39053",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Anil Kumar",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/anilkumar",
        "email":          "anil@thesearchhouse.com",
        "website":        "http://www.thesearchhouse.com",
        "company":        "The Search House India",
        "head_count":     "51-200",
        "mobile_no":      "+91 80476 52516",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Manish Sharma",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/manishsharmainnov",
        "email":          "manish@innov.in",
        "website":        "https://www.innov.in",
        "company":        "Global InnovSource",
        "head_count":     "1000+",
        "mobile_no":      "1800 22 4456",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "R. Suresh",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rsureshinsist",
        "email":          "r.suresh@insistconsulting.com",
        "website":        "https://www.insistconsulting.com",
        "company":        "Insist Executive Search India",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 6602 0000",
    },
    {
        "country":        "India",
        "city":           "Secunderabad",
        "contact_person": "T. Muralidharan",
        "designation":    "Chairman",
        "acc_linkedin":   "https://www.linkedin.com/in/tmuralidharan",
        "email":          "tmurali@tminetwork.com",
        "website":        "https://www.tminetwork.com",
        "company":        "TMI Network India",
        "head_count":     "201-500",
        "mobile_no":      "040 6676 5000",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Deepak Singh",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/deepaksanzy",
        "email":          "deepak@anzyglobal.com",
        "website":        "https://www.anzyglobal.com",
        "company":        "Anzy Careers",
        "head_count":     "11-50",
        "mobile_no":      "+91 80476 24189",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Santosh N",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/santoshnpipaltree",
        "email":          "santosh@pipaltreeventures.com",
        "website":        "https://www.pipaltreeventures.com",
        "company":        "Pipal Tree Ventures",
        "head_count":     "201-500",
        "mobile_no":      "+91 81085 12170",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Rajeev K",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rajeevkbrainsearch",
        "email":          "rajeev@brainsearchindia.com",
        "website":        "https://www.brainsearchindia.com",
        "company":        "Brainsearch Consulting",
        "head_count":     "11-50",
        "mobile_no":      "0120 613 8008",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Lalit Bhojwani",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/lalitbhojwani",
        "email":          "lalit@originconsultants.com",
        "website":        "http://www.originconsultants.com",
        "company":        "Origin Consultants",
        "head_count":     "11-50",
        "mobile_no":      "022 2826 1800",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Sundaram",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/sundaramclarionix",
        "email":          "info@clarionixhr.com",
        "website":        "https://www.clarionixhr.com",
        "company":        "Clarionix HR Solutions",
        "head_count":     "11-50",
        "mobile_no":      "+91 95973 51243",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 30 — 10 LEADS -> TAB: Vedang")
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
