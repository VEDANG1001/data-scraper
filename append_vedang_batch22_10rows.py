"""
append_vedang_batch22_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Vadodara",
        "contact_person": "Mehul Shah",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/mehulshahcollabera",
        "email":          "mehul.shah@collabera.com",
        "website":        "https://www.collabera.com",
        "company":        "Collabera India",
        "head_count":     "1000+",
        "mobile_no":      "+91 63599 09366",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Ranjini Poddar",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/ranjinipoddar",
        "email":          "ranjini.poddar@artech.com",
        "website":        "https://www.artech.com",
        "company":        "Artech Infosystems",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6734 4999",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Navin Gautham P",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/navingauthamp",
        "email":          "navin.p@acarasolutions.in",
        "website":        "https://acarasolutions.in",
        "company":        "Acara Solutions India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 44 4503 8357",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Ashok Reddy",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ashokreddyteamlease",
        "email":          "ashok.reddy@teamlease.com",
        "website":        "https://www.teamlease.com",
        "company":        "TeamLease Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 6824 3000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Virendra Sanghavi",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/virendrasanghavi",
        "email":          "virendra@aarviencon.com",
        "website":        "https://www.aarviencon.com",
        "company":        "Aarvi Encon",
        "head_count":     "1000+",
        "mobile_no":      "+91 22 4049 9999",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Prateek Gattani",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/prateekgattani",
        "email":          "prateek@idctechnologies.com",
        "website":        "https://idctechnologies.com",
        "company":        "IDC Technologies India",
        "head_count":     "1000+",
        "mobile_no":      "+91 120 422 9555",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rajeev K",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rajeevkbrainhunter",
        "email":          "rajeev.k@brainhunter.in",
        "website":        "https://www.brainhunter.in",
        "company":        "Brainhunter Systems",
        "head_count":     "201-500",
        "mobile_no":      "+91 81044 33276",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Kushagr K",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kushagrknr",
        "email":          "kushagr@knrconsulting.co.in",
        "website":        "https://www.knrglobal.com",
        "company":        "KNR Management Consultants",
        "head_count":     "11-50",
        "mobile_no":      "+91 87662 89005",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Vishal Bhargava",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/vishalbhargavacrescendo",
        "email":          "vishal.bhargava@crescendogroup.in",
        "website":        "https://www.crescendo-global.com",
        "company":        "Crescendo Global",
        "head_count":     "51-200",
        "mobile_no":      "+91 83888 50000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sonal Agrawal",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/sonalagrawal",
        "email":          "sonal.agrawal@accordindia.net",
        "website":        "https://www.accordindia.net",
        "company":        "Accord India",
        "head_count":     "51-200",
        "mobile_no":      "+91 98338 76758",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 22 — 10 LEADS -> TAB: Vedang")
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
