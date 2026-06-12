"""
append_vedang_batch16_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Sunil Goel",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sunilgoelglobalhunt",
        "email":          "info@globalhunt.in",
        "website":        "https://www.globalhunt.in",
        "company":        "GlobalHunt India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 11 4654 7700",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rashesh Doshi",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/rasheshdoshitalent",
        "email":          "contact@talentcorner.in",
        "website":        "https://www.talentcorner.in",
        "company":        "Talent Corner HR",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4220 0000",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Viswanath PS",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/viswanathpspersolkelly",
        "email":          "info@persolkelly.co.in",
        "website":        "https://www.persolkelly.co.in",
        "company":        "PersolKelly India",
        "head_count":     "1000+",
        "mobile_no":      "+91 124 456 7000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Lalita Iyer",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/lalitaiyerdatamatics",
        "email":          "contact@datamaticsstaffing.com",
        "website":        "https://www.datamaticsstaffing.com",
        "company":        "Datamatics Staffing",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 6102 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Punit Niti",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/punitnitibti",
        "email":          "info@btiexecutivesearch.com",
        "website":        "https://www.btiexecutivesearch.com",
        "company":        "BTI Executive Search",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 6608 0000",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Sanjay Muthal",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjaymuthalaims",
        "email":          "india@aimsinternational.com",
        "website":        "https://www.aimsinternational.com",
        "company":        "AIMS International India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 2640 0000",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Suresh Kumar",
        "designation":    "Resource Manager",
        "acc_linkedin":   "https://www.linkedin.com/in/sureshkumarsearchworks",
        "email":          "info@searchworks.in",
        "website":        "https://www.searchworks.in",
        "company":        "SearchWorks India",
        "head_count":     "51-200",
        "mobile_no":      "+91 44 4299 0000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Premlesh Machama",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/premleshmachamacareerbuilder",
        "email":          "sales@careerbuilder.co.in",
        "website":        "https://www.careerbuilder.co.in",
        "company":        "CareerBuilder India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 401 2000",
    },
    {
        "country":        "India",
        "city":           "Gandhinagar",
        "contact_person": "Jim Iyoob",
        "designation":    "Owner",
        "acc_linkedin":   "https://www.linkedin.com/in/jimiyoobetech",
        "email":          "info@etechgs.com",
        "website":        "https://www.etechgs.com",
        "company":        "Etech Global Services",
        "head_count":     "1000+",
        "mobile_no":      "+91 79 2328 0000",
    },
    {
        "country":        "India",
        "city":           "Udaipur",
        "contact_person": "Vaibhav Chouhan",
        "designation":    "Talent Acquisition Head",
        "acc_linkedin":   "https://www.linkedin.com/in/vaibhavchouhanzigsaw",
        "email":          "info@zigsaw.in",
        "website":        "https://www.zigsaw.in",
        "company":        "Zigsaw Consultancy",
        "head_count":     "51-200",
        "mobile_no":      "+91 98878 90000",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 16 — 10 NEW MANUAL LEADS -> TAB: Vedang")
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
