"""
append_vedang_batch18_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Navin Gautham",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/navingauthampacara",
        "email":          "gauthamp@acarasolutions.in",
        "website":        "https://www.acarasolutions.in",
        "company":        "Acara Solutions India",
        "head_count":     "201-500",
        "mobile_no":      "+91 80 4642 1000",
    },
    {
        "country":        "India",
        "city":           "Hyderabad",
        "contact_person": "Prashant Pandey",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/prashantpandeymagna",
        "email":          "prashant.pandey@magna.in",
        "website":        "https://www.magna.in",
        "company":        "Magna Infotech",
        "head_count":     "1000+",
        "mobile_no":      "+91 40 3987 4000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Namita Gupta",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/namitaguptapyramid",
        "email":          "namita.gupta@pyramidci.com",
        "website":        "https://www.pyramidci.com",
        "company":        "Pyramid IT Consulting",
        "head_count":     "1000+",
        "mobile_no":      "+91 120 439 1000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Upinder Zutshi",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/upinderzutshiinfinite",
        "email":          "upinder.zutshi@infinite.com",
        "website":        "https://www.infinite.com",
        "company":        "Infinite Computer Solutions",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4193 0000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Prateek Garg",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/prateekgargidc",
        "email":          "prateek.garg@idctechnologies.com",
        "website":        "https://www.idctechnologies.com",
        "company":        "IDC Technologies India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 436 1000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Rakesh Shah",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/rakeshshahcompunnel",
        "email":          "rshah@compunnel.com",
        "website":        "https://www.compunnel.com",
        "company":        "Compunnel India",
        "head_count":     "1000+",
        "mobile_no":      "+91 120 436 4000",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "Radhakrishnan Gurusamy",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/radhakrishnangurusamytechno",
        "email":          "rgurusamy@technosoftcorp.com",
        "website":        "https://www.technosoftcorp.com",
        "company":        "Technosoft Corporation",
        "head_count":     "1000+",
        "mobile_no":      "+91 44 4290 5000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Ajay Mittal",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ajaymittalagreeya",
        "email":          "ajay.mittal@agreeya.com",
        "website":        "https://www.agreeya.com",
        "company":        "AgreeYa Solutions",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 404 0000",
    },
    {
        "country":        "India",
        "city":           "Vadodara",
        "contact_person": "Vishal Shah",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/vishalshahvtech",
        "email":          "vishal.shah@vtechsolution.com",
        "website":        "https://www.vtechsolution.com",
        "company":        "VTech Solution",
        "head_count":     "501-1000",
        "mobile_no":      "+91 265 671 2000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Ramya Krishnan",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ramyakrishnanramy",
        "email":          "ramya@ramyinfotech.com",
        "website":        "https://www.ramyinfotech.com",
        "company":        "Ramy Infotech",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 411 0000",
    },
]

def main():
    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"
    sw.append_records(LEADS)

if __name__ == "__main__":
    main()
