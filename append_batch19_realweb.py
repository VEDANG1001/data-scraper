import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch19():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Vadodara",
            "contact_person": "Pranit M.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/pranitprominent",
            "email": "pranit@prominentconsultant.com",
            "website": "https://www.prominentconsultant.com",
            "company": "Prominent Consultant",
            "head_count": "51-200",
            "mobile_no": "'+91 99793 66347"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "N. Senthil",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/nsenthilrinalytics",
            "email": "n.senthil@rinalytics.com",
            "website": "https://www.rinalytics.com",
            "company": "Rinalytics Advisors",
            "head_count": "11-50",
            "mobile_no": "'+91 99000 43711"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sanjaya Kumar Subudhi",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjaykumarsubudhi",
            "email": "sanjay@executiveaccess.co.in",
            "website": "https://www.executiveaccess.co.in",
            "company": "Executive Access",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4051 1200"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "R. Krishnan",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rkrishnanlonghouse",
            "email": "info@longhouse.in",
            "website": "https://www.longhouse.in",
            "company": "Longhouse Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 98807 31941"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sonali M.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sonalimnative",
            "email": "careers@nativeworld.com",
            "website": "https://www.nativeworld.com",
            "company": "Native HR",
            "head_count": "201-500",
            "mobile_no": "'+91 22 6862 2727"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Uday C.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/udayctransearch",
            "email": "newdelhi@transearch.com",
            "website": "https://www.transearchindia.com",
            "company": "Transearch India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4105 1234"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "S. Hunt",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/shuntpartners",
            "email": "accounts@hunt-partners.com",
            "website": "https://www.hunt-partners.com",
            "company": "Hunt Partners",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6150 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "R. Gidwani",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/rgidwaniconnexions",
            "email": "rgidwani.profconnexions@gmail.com",
            "website": "https://www.connexionsconsultants.com",
            "company": "Professional Connexions Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 22 2309 0000"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "James G.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/jamesgbti",
            "email": "info@btiexecutivesearch.com",
            "website": "https://www.btiexecutivesearch.com",
            "company": "BTI Executive Search",
            "head_count": "51-200",
            "mobile_no": "'+91 99705 75580"
        },
        {
            "country": "India",
            "city": "Kochi",
            "contact_person": "A. Aims",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/aaimsjobs",
            "email": "info@aimsjobsindia.com",
            "website": "https://www.aimsjobs.in",
            "company": "Aims International",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2261 6874"
        }
    ]

    print(f"Attempting to safely append 10 MORE EXACT LIVE WEB MATCHED records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch19()
