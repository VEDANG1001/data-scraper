"""
append_vedang_batch28_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Alka A",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/alka-a",
        "email":          "alka.a@odgersberndtson.com",
        "website":        "https://www.odgers.com",
        "company":        "Odgers Berndtson India",
        "head_count":     "201-500",
        "mobile_no":      "+91 124 475 8300",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "K. Sudarshan",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/ksudarshan",
        "email":          "k.sudarshan@emapartners.in",
        "website":        "https://www.emapartners.in",
        "company":        "EMA Partners India",
        "head_count":     "201-500",
        "mobile_no":      "+91 22 4045 2200",
    },
    {
        "country":        "India",
        "city":           "New Delhi",
        "contact_person": "Anita Denton",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/anitadentongilberttweed",
        "email":          "anita@gilberttweed.com",
        "website":        "https://www.gilberttweed.com",
        "company":        "Gilbert Tweed Associates India",
        "head_count":     "11-50",
        "mobile_no":      "+91 11 4253 1901",
    },
    {
        "country":        "India",
        "city":           "Gurugram",
        "contact_person": "Frank S",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/franksdhr",
        "email":          "frank.s@dhrglobal.com",
        "website":        "https://www.dhrglobal.com",
        "company":        "DHR International India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 124 672 8888",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Soumitra Agarwal",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/soumitra-agarwal-ngs",
        "email":          "soumitra.agarwal@ngs-global.com",
        "website":        "https://www.ngs-global.com",
        "company":        "NGS Global India",
        "head_count":     "201-500",
        "mobile_no":      "+91 98117 01442",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Nicolas Dumoulin",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/nicolasdumoulin",
        "email":          "nicolasdumoulin@pageexecutive.com",
        "website":        "https://www.pageexecutive.com",
        "company":        "Page Executive India",
        "head_count":     "1000+",
        "mobile_no":      "+91 22 6903 6600",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Guruprasad Srinivasan",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/guruprasadsrinivasan",
        "email":          "guruprasad@quesscorp.com",
        "website":        "https://www.quesscorp.com",
        "company":        "Quess Corp",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4934 5666",
    },
    {
        "country":        "India",
        "city":           "Bengaluru",
        "contact_person": "Shyni Satyamitra",
        "designation":    "Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/shynisatyamitra",
        "email":          "shyni@hortoninternational.com",
        "website":        "https://www.hortoninternational.com",
        "company":        "Horton International India",
        "head_count":     "201-500",
        "mobile_no":      "+91 98203 31932",
    },
    {
        "country":        "India",
        "city":           "Gurgaon",
        "contact_person": "Rajeev",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/rajeevtaplow",
        "email":          "rajeev@taplowgroup.com",
        "website":        "https://www.taplowgroup.com",
        "company":        "Taplow Group India",
        "head_count":     "51-200",
        "mobile_no":      "+91 124 422 6590",
    },
    {
        "country":        "India",
        "city":           "Mumbai",
        "contact_person": "Bimal Rath",
        "designation":    "Managing Partner",
        "acc_linkedin":   "https://www.linkedin.com/in/bimalrath",
        "email":          "bimal.rath@signium.in",
        "website":        "http://signium.in",
        "company":        "Signium India",
        "head_count":     "51-200",
        "mobile_no":      "+91 22 2879 3510",
    },
]

def main():
    print("=" * 68)
    print("  WRITING BATCH 28 — 10 LEADS -> TAB: Vedang")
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
