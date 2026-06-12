"""
append_vedang_batch24_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Ronesh Puri",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ronesh-puri-12345",
        "email":          "ronesh@executiveaccess.co.in",
        "website":        "https://www.executiveaccess.co.in",
        "company":        "Executive Access India",
        "head_count":     "51-200",
        "mobile_no":      "011 4051 1200",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Uday Chawla",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/uday-chawla",
        "email":          "uday.chawla@transearch.com",
        "website":        "https://www.transearchindia.com",
        "company":        "Transearch India",
        "head_count":     "51-200",
        "mobile_no":      "+91 11 4105 1234",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Pallavi Kathuria",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/pallavikathuria",
        "email":          "pallavi.kathuria@egonzehnder.com",
        "website":        "https://www.egonzehnder.com",
        "company":        "Egon Zehnder India",
        "head_count":     "201-500",
        "mobile_no":      "+91 124 463 8000",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Puneet Kalra",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/puneetkalra",
        "email":          "pkalra@heidrick.com",
        "website":        "https://www.heidrick.com",
        "company":        "Heidrick & Struggles India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 124 465 5300",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Aditya Narayan Mishra",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/adityanarayanmishra",
        "email":          "aditya@cielhr.com",
        "website":        "https://www.cielhr.com",
        "company":        "Ciel HR Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4910 9999",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Anshuman Das",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/anshumandas",
        "email":          "anshuman@hirepro.in",
        "website":        "https://www.hirepro.in",
        "company":        "HirePro Consulting",
        "head_count":     "501-1000",
        "mobile_no":      "+91 9016 406406",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Shilpa Sharma",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/shilpasharma1",
        "email":          "shilpa@avenueshr.com",
        "website":        "https://www.avenueshr.com",
        "company":        "Avenues Consulting",
        "head_count":     "11-50",
        "mobile_no":      "022 6554 6606",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rohit Kale",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rohitkale",
        "email":          "rkale@spencerstuart.com",
        "website":        "https://www.spencerstuart.com",
        "company":        "Spencer Stuart India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6616 1111",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Sanjay Radhakrishnan",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjayradhakrishnan",
        "email":          "sanjay.radhakrishnan@russellreynolds.com",
        "website":        "https://www.russellreynolds.com",
        "company":        "Russell Reynolds India",
        "head_count":     "201-500",
        "mobile_no":      "+91 11 4350 8888",
    },
    {
        "country":        "India",
        "city":           "Secunderabad",
        "contact_person": "Srinivas Rao",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/srinivasrao1",
        "email":          "srinivas@vantageconsulting.in",
        "website":        "https://www.vantageconsulting.in",
        "company":        "Vantage Consulting",
        "head_count":     "11-50",
        "mobile_no":      "+91 97010 01841",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 24 — 10 LEADS -> TAB: Vedang")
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
