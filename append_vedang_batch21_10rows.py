"""
append_vedang_batch21_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Anurag E",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/anurag-e-taggd",
        "email":          "anurag@taggd.in",
        "website":        "https://taggd.in",
        "company":        "Taggd",
        "head_count":     "501-1000",
        "mobile_no":      "+91 124 442 7070",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Shiv Agrawal",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/shivagrawalabc",
        "email":          "shiv.agrawal@abcconsultants.in",
        "website":        "https://abcconsultants.in",
        "company":        "ABC Consultants",
        "head_count":     "501-1000",
        "mobile_no":      "+91 98187 73666",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Vijayabaskaran S",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/vijayabaskarans",
        "email":          "vijay@career-tree.in",
        "website":        "https://career-tree.in",
        "company":        "CareerTree HR Solutions",
        "head_count":     "51-200",
        "mobile_no":      "+91 87545 44034",
    },
    {
        "country":        "India",
        "city":           "Pune",
        "contact_person": "Sunil Kulkarni",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/sunilkulkarnifidel",
        "email":          "sunil.kulkarni@fidelsoftech.com",
        "website":        "https://fidelsoftech.com",
        "company":        "Fidel Softech",
        "head_count":     "201-500",
        "mobile_no":      "+91 20 4900 7800",
    },
    {
        "country":        "India",
        "city":           "Udaipur",
        "contact_person": "Vaibhav Chouhan",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/vaibhavchouhan",
        "email":          "vaibhav@zigsaw.in",
        "website":        "https://www.zigsaw.in",
        "company":        "Zigsaw Consultancy",
        "head_count":     "11-50",
        "mobile_no":      "+91 63772 08284",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Lalit Bhojwani",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/lalitbhojwani",
        "email":          "lalit_bhojwani@originconsultants.com",
        "website":        "https://originconsultants.com",
        "company":        "Origin Consultants",
        "head_count":     "11-50",
        "mobile_no":      "022 2826 1800",
    },
    {
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "Sagar Sengupta",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/sagarsenguptapss",
        "email":          "sagar@pssglobal.co.in",
        "website":        "http://pssglobal.co.in",
        "company":        "PSS Global HR Solutions",
        "head_count":     "11-50",
        "mobile_no":      "033 6526 0242",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Shishir Gorle",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/shishirgorle",
        "email":          "shishir@innov.in",
        "website":        "https://innov.in",
        "company":        "Innovsource Services Pvt Ltd",
        "head_count":     "1000+",
        "mobile_no":      "022 4218 0000",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Viswanath PS",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/viswanathps",
        "email":          "viswanath.ps@randstad.in",
        "website":        "https://randstad.in",
        "company":        "Randstad India",
        "head_count":     "1000+",
        "mobile_no":      "044 6622 7000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Marco Valsecchi",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/marcoval",
        "email":          "marco.valsecchi@adecco.com",
        "website":        "https://adecco.co.in",
        "company":        "Adecco India",
        "head_count":     "1000+",
        "mobile_no":      "080 6840 7399",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 21 — 10 LEADS -> TAB: Vedang")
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
