"""
append_vedang_batch36_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Udit Mittal",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/udit-mittal/",
        "email":          "udit@unisoninternational.net",
        "website":        "https://www.unisoninternational.net",
        "company":        "Unison International Consulting",
        "head_count":     "51-200",
        "mobile_no":      "+91 96505 55149",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Lalit Bhojwani",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/lalitbhojwani/",
        "email":          "lalit@originconsultants.com",
        "website":        "https://www.originconsultants.com",
        "company":        "Origin Consultants",
        "head_count":     "11-50",
        "mobile_no":      "022 2826 1800",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Ronesh Puri",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ronesh-puri-7705126/",
        "email":          "roneshpuri@executiveaccess.co.in",
        "website":        "https://www.executiveaccess.co.in",
        "company":        "Executive Access India",
        "head_count":     "51-200",
        "mobile_no":      "011 4051 1200",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Dr. Saundarya Rajesh",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/saundaryarajesh/",
        "email":          "sr@avtarcc.com",
        "website":        "https://www.avtarinc.com",
        "company":        "FlexiCareers India",
        "head_count":     "201-500",
        "mobile_no":      "+91 44 4294 1111",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Sunil Chemmankotil",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunil-chemmankotil-59a43a18/",
        "email":          "sunil.chemmankotil@adecco.com",
        "website":        "https://www.adecco.co.in",
        "company":        "Adecco India",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6840 7000",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Viswanath PS",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/viswanathps/",
        "email":          "viswanath.ps@randstad.in",
        "website":        "https://www.randstad.in",
        "company":        "Randstad India",
        "head_count":     "1000+",
        "mobile_no":      "+91 44 6622 7000",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "Dr. Rajendra Niranthara",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/dr-rajendra-niranthara-1262a6/",
        "email":          "dr.raj@hrfootprints.com",
        "website":        "https://www.hrfootprints.com",
        "company":        "HR Footprints",
        "head_count":     "11-50",
        "mobile_no":      "+91 99496 25577",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "T. Muralidharan",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/tmuralidharan/",
        "email":          "muralidharan@tmigroup.in",
        "website":        "https://www.tminetwork.com",
        "company":        "TMI Network",
        "head_count":     "201-500",
        "mobile_no":      "040 6676 6390",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Virendra Sanghavi",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/virendra-sanghavi-7221295/",
        "email":          "vdsanghavi@aarviencon.com",
        "website":        "https://www.aarviencon.com",
        "company":        "Aarvi Encon",
        "head_count":     "501-1000",
        "mobile_no":      "+91 22 4049 9999",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Ashok Reddy",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ashok-reddy-57a412/",
        "email":          "ashok@teamlease.com",
        "website":        "https://www.teamlease.com",
        "company":        "TeamLease Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6824 3000",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 36 — 10 LEADS -> TAB: Vedang")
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
