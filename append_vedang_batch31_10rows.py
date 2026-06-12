"""
append_vedang_batch31_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "GR Reddy",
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
        "city":           "Chennai",
        "contact_person": "P. L. Subramanian",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/plsubramaniancareertree",
        "email":          "contact@career-tree.in",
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
        "acc_linkedin":   "https://www.linkedin.com/in/bhavishyasharma",
        "email":          "bhavishya@aesc.co.in",
        "website":        "https://www.aesc.co.in",
        "company":        "Athena Executive Search",
        "head_count":     "11-50",
        "mobile_no":      "+91 98102 68983",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "VBeyond HR",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vbeyond",
        "email":          "india@vbeyond.com",
        "website":        "https://www.vbeyond.com",
        "company":        "VBeyond Corporation",
        "head_count":     "501-1000",
        "mobile_no":      "+91 92363 54213",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "Rajendra",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rajeevfootprints",
        "email":          "info@hrfootprints.com",
        "website":        "https://www.hrfootprints.com",
        "company":        "HR Footprints",
        "head_count":     "11-50",
        "mobile_no":      "+91 99496 25577",
    },
    {
        "country":        "India",
        "city":           "Ahmedabad",
        "contact_person": "Dhaval",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/dhavalexcellence",
        "email":          "dhaval@xexcellence.com",
        "website":        "https://www.xexcellence.com",
        "company":        "Excellence Consultancy Services",
        "head_count":     "11-50",
        "mobile_no":      "+91 98981 03535",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Puneet",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/puneetmounttalent",
        "email":          "puneet@mounttalent.com",
        "website":        "https://www.mounttalent.com",
        "company":        "Mount Talent Consulting",
        "head_count":     "201-500",
        "mobile_no":      "+91 80445 66929",
    },
    {
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "Subhasis",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/subhasisbrainstorm",
        "email":          "hr@brainstormhrs.com",
        "website":        "http://www.brainstormhrs.com",
        "company":        "Brainstorm HR Solutions",
        "head_count":     "11-50",
        "mobile_no":      "+91 98745 35429",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Harish",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/harishwengerwatson",
        "email":          "contact@wengerwatson.com",
        "website":        "https://www.wengerwatson.com",
        "company":        "Wenger & Watson",
        "head_count":     "51-200",
        "mobile_no":      "+91 98765 43210",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "KP",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kpsymphonytech",
        "email":          "kp@symphonytech.co.in",
        "website":        "https://www.symphonytech.co.in",
        "company":        "Symphony Tech Solutions",
        "head_count":     "11-50",
        "mobile_no":      "+91 79426 47446",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 31 — 10 LEADS -> TAB: Vedang")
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
