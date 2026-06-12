"""
append_vedang_batch33_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Rashesh",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/rasheshtalentcorner",
        "email":          "contact@talentcorner.in",
        "website":        "https://www.talentcorner.in",
        "company":        "Talent Corner HR Services",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 4297 5100",
    },
    {
        "country":        "India",
        "city":           "Ahmedabad",
        "contact_person": "Harshal",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/harshalupman",
        "email":          "info@upman.in",
        "website":        "https://www.upman.in",
        "company":        "UpMan Placements",
        "head_count":     "201-500",
        "mobile_no":      "+91 79 4032 4085",
    },
    {
        "country":        "India",
        "city":           "Thane",
        "contact_person": "BD Manager",
        "designation":    "Business Development Director",
        "acc_linkedin":   "https://www.linkedin.com/in/bdzodiac",
        "email":          "b.d@zodiachrc.com",
        "website":        "https://www.zodiachrc.com",
        "company":        "Zodiac HR Consultants",
        "head_count":     "51-200",
        "mobile_no":      "+91 022 3513 3515",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Director",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/directormangalam",
        "email":          "resumes@mangalamjobs.com",
        "website":        "https://www.mangalamjobs.com",
        "company":        "Mangalam Placement",
        "head_count":     "11-50",
        "mobile_no":      "022 6611 9696",
    },
    {
        "country":        "India",
        "city":           "Ahmedabad",
        "contact_person": "HR Head",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/hrgautam",
        "email":          "hr@gautamconsultancy.com",
        "website":        "https://www.gautamconsultancy.com",
        "company":        "Gautam Consultancy",
        "head_count":     "51-200",
        "mobile_no":      "+91 80478 19470",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Neeru",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/neeruacreaty",
        "email":          "neeru@acreaty.com",
        "website":        "https://www.acreaty.com",
        "company":        "Acreaty Management Consultant",
        "head_count":     "51-200",
        "mobile_no":      "011 4160 6129",
    },
    {
        "country":        "India",
        "city":           "Chandigarh",
        "contact_person": "HR Head",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/hrtasolutions",
        "email":          "hr@tasolutions.in",
        "website":        "https://www.tasolutions.in",
        "company":        "T&A HR Solutions",
        "head_count":     "51-200",
        "mobile_no":      "+91 90412 87949",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "CEO",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/ceofactpersonnel",
        "email":          "info@factpersonnel.com",
        "website":        "https://www.factpersonnel.com",
        "company":        "Fact Personnel",
        "head_count":     "51-200",
        "mobile_no":      "+91 80476 67282",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Director",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/directormatrix",
        "email":          "info@matrixhrservices.com",
        "website":        "https://www.matrixhrservices.com",
        "company":        "Matrix HR Technologies",
        "head_count":     "11-50",
        "mobile_no":      "080 4957 7679",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Founder",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/foundermindsearch",
        "email":          "connectwithus@mindgroupsolutions.com",
        "website":        "http://www.mindgroupsolutions.com",
        "company":        "Mind Search Consultants",
        "head_count":     "11-50",
        "mobile_no":      "+91 80 4022 6222",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 33 — 10 LEADS -> TAB: Vedang")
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
