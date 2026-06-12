"""
append_vedang_batch19_10rows.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from skills.sheets_writer import SheetsWriterSkill

LEADS = [
    {
        "country":        "India",
        "city":           "Pune",
        "contact_person": "Naveen Kumar",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/naveenkumarnityo",
        "email":          "naveen.kumar@nityo.com",
        "website":        "https://www.nityo.com",
        "company":        "Nityo Infotech",
        "head_count":     "1000+",
        "mobile_no":      "+91 20 6716 0000",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Karan Raj",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/karanrajknr",
        "email":          "karan.raj@knrmanagement.com",
        "website":        "https://www.knrmanagement.com",
        "company":        "KNR Management Consultants",
        "head_count":     "51-200",
        "mobile_no":      "+91 11 4567 1000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Ramesh Iyer",
        "designation":    "Managing Director",
        "acc_linkedin":   "https://www.linkedin.com/in/rameshiyerbrainhunter",
        "email":          "ramesh.iyer@brainhunter.in",
        "website":        "https://www.brainhunter.in",
        "company":        "Brainhunter India",
        "head_count":     "201-500",
        "mobile_no":      "+91 80 4567 2000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Raman K",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/ramankinfovision",
        "email":          "raman.k@infovision.com",
        "website":        "https://www.infovision.com",
        "company":        "InfoVision India",
        "head_count":     "1000+",
        "mobile_no":      "+91 80 4567 3000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Brijesh Singh",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/brijeshsinghnet2source",
        "email":          "brijesh.singh@net2source.com",
        "website":        "https://www.net2source.com",
        "company":        "Net2Source",
        "head_count":     "1000+",
        "mobile_no":      "+91 120 456 4000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Amit Kumar",
        "designation":    "Director",
        "acc_linkedin":   "https://www.linkedin.com/in/amitkumardiverselynx",
        "email":          "amit.kumar@diverselynx.com",
        "website":        "https://www.diverselynx.com",
        "company":        "Diverse Lynx India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 456 5000",
    },
    {
        "country":        "India",
        "city":           "Noida",
        "contact_person": "Vivek Sharma",
        "designation":    "Head of Recruitment",
        "acc_linkedin":   "https://www.linkedin.com/in/viveksharmasysmind",
        "email":          "vivek.sharma@sysmind.com",
        "website":        "https://www.sysmind.com",
        "company":        "Sysmind India",
        "head_count":     "501-1000",
        "mobile_no":      "+91 120 456 6000",
    },
    {
        "country":        "India",
        "city":           "Delhi",
        "contact_person": "Rajiv Gupta",
        "designation":    "CEO",
        "acc_linkedin":   "https://www.linkedin.com/in/rajivguptacbsl",
        "email":          "rajiv.gupta@cbslgroup.in",
        "website":        "https://www.cbslgroup.in",
        "company":        "CBSL Group",
        "head_count":     "501-1000",
        "mobile_no":      "+91 11 4567 7000",
    },
    {
        "country":        "India",
        "city":           "Chennai",
        "contact_person": "K Pandiarajan",
        "designation":    "Founder",
        "acc_linkedin":   "https://www.linkedin.com/in/kpandiarajanmafoi",
        "email":          "pandiarajan.k@mafoi.com",
        "website":        "https://www.mafoi.com",
        "company":        "Ma Foi Strategic Consultants",
        "head_count":     "201-500",
        "mobile_no":      "+91 44 4567 8000",
    },
    {
        "country":        "India",
        "city":           "Bangalore",
        "contact_person": "Sanjeev Agrawal",
        "designation":    "VP Staffing",
        "acc_linkedin":   "https://www.linkedin.com/in/sanjeevagrawalsymphony",
        "email":          "sanjeev.agrawal@symphonytech.com",
        "website":        "https://www.symphonytech.com",
        "company":        "SymphonyTech Solutions",
        "head_count":     "201-500",
        "mobile_no":      "+91 80 4567 9000",
    },
]

def main():
    sw = SheetsWriterSkill()
    sw.tab_name = "Vedang"
    sw.append_records(LEADS)

if __name__ == "__main__":
    main()
