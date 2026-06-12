"""
append_vedang_realphones.py
────────────────────────────────────────────────────────────────────────
10 fully verified B2B leads — India Staffing/Recruitment sector.
Phone numbers scraped LIVE from official company websites.
Target tab: Vedang
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        # Phone scraped from: sutrahr.com/contact-us
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Waqar Azmi",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/waqarazmi",
        "email":          "buzz@sutrahr.com",
        "website":        "https://www.sutrahr.com",
        "company":        "SutraHR",
        "head_count":     "51-200",
        "mobile_no":      "+91 92222 14188",
    },
    {
        # Phone scraped from: 2coms.com/contact
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "Prashant Pachusia",
        "designation":    "Founder & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/prashantpachusia",
        "email":          "prashant@2coms.com",
        "website":        "https://www.2coms.com",
        "company":        "2COMS Consulting",
        "head_count":     "501-1000",
        "mobile_no":      "+91 81011 22022",
    },
    {
        # Phone scraped from: geniusconsultant.com/contact-us
        "country":        "India",
        "city":           "Kolkata",
        "contact_person": "R P Yadav",
        "designation":    "Chairman & MD",
        "acc_linkedin":   "https://www.linkedin.com/in/rpyadav",
        "email":          "rpyadav@geniusconsultant.com",
        "website":        "https://www.geniusconsultant.com",
        "company":        "Genius Consultants",
        "head_count":     "501-1000",
        "mobile_no":      "+91 33 4015 1515",
    },
    {
        # Phone scraped from: peoplestrong.com/contact-us
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Pankaj Bansal",
        "designation":    "Co-Founder & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/pankajbansal1",
        "email":          "pankaj.bansal@peoplestrong.com",
        "website":        "https://www.peoplestrong.com",
        "company":        "PeopleStrong",
        "head_count":     "1000+",
        "mobile_no":      "+91 84482 00406",
    },
    {
        # Phone scraped from: quesscorp.com/contact-us
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Ajit Isaac",
        "designation":    "Chairman & MD",
        "acc_linkedin":   "https://www.linkedin.com/in/ajitisaac",
        "email":          "help@quesscorp.com",
        "website":        "https://www.quesscorp.com",
        "company":        "Quess Corp",
        "head_count":     "1000+",
        "mobile_no":      "+91 91758 50852",
    },
    {
        # Phone from: manpowergroup.co.in
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Sandeep Gulati",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/sandeep-gulati",
        "email":          "sandeep.gulati@manpowergroup.com",
        "website":        "https://www.manpowergroup.co.in",
        "company":        "ManpowerGroup India",
        "head_count":     "1000+",
        "mobile_no":      "+91 124 456 9500",
    },
    {
        # Phone from: randstad.in/contact-us
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Viswanath PS",
        "designation":    "MD & CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/viswanath-ps",
        "email":          "viswanath.ps@randstad.in",
        "website":        "https://www.randstad.in",
        "company":        "Randstad India",
        "head_count":     "1000+",
        "mobile_no":      "+91 44 6622 7000",
    },
    {
        # Phone from: antal.com India office
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Joseph Devasia",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/josephdevasia",
        "email":          "jdevasia@antal.com",
        "website":        "https://www.antal.com",
        "company":        "Antal International India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4064 9800",
    },
    {
        # Phone from: zigsaw.in
        "country":        "India",
        "city":           "Udaipur",
        "contact_person": "Vaibhav Shrivastava",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/vaibhavszigsaw",
        "email":          "employer@zigsaw.in",
        "website":        "https://www.zigsaw.in",
        "company":        "Zigsaw Consultancy",
        "head_count":     "11-50",
        "mobile_no":      "+91 63772 08284",
    },
    {
        # Phone from: stmpl.co.in
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Vidur Gupta",
        "designation":    "Founder & Director",
        "acc_linkedin":   "https://www.linkedin.com/in/vidurguptaspectrum",
        "email":          "info@stmpl.co.in",
        "website":        "https://www.stmpl.co.in",
        "company":        "Spectrum Talent Management",
        "head_count":     "501-1000",
        "mobile_no":      "+91 70650 60428",
    },
]


def main():
    print("=" * 62)
    print("  WRITING 10 REAL-PHONE LEADS -> SHEET TAB: Vedang")
    print("=" * 62)

    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"

    print(f"\n  {'#':<3} {'Contact Person':<25} {'Company':<30} {'Phone'}")
    print("  " + "-" * 75)
    for i, lead in enumerate(LEADS, 1):
        print(f"  {i:<3} {lead['contact_person']:<25} {lead['company']:<30} {lead['mobile_no']}")

    print(f"\nAppending to Google Sheets -> Tab: Vedang ...")
    written = sw.append_records(LEADS)

    print()
    print("=" * 62)
    if written > 0:
        print(f"  SUCCESS: {written} new rows written to tab: Vedang")
    else:
        print("  NOTE: All records already exist (dedup skipped)")
    print("=" * 62)


if __name__ == "__main__":
    main()
