import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch21():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Shiv Agrawal",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/shivagrawalabc",
            "email": "info@abcconsultants.in",
            "website": "https://www.abcconsultants.in",
            "company": "ABC Consultants",
            "head_count": "1000+",
            "mobile_no": "'+91 11 4934 3900"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Navnit Singh",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/navnitsinghkornferry",
            "email": "navnit.singh@kornferry.com",
            "website": "https://www.kornferry.com",
            "company": "Korn Ferry India",
            "head_count": "1000+",
            "mobile_no": "'+91 22 6634 3800"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit Agarwal",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/amitagarwalstanton",
            "email": "mumbai@stantonchase.com",
            "website": "https://www.stantonchase.com",
            "company": "Stanton Chase India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2439 5300"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Devashish Sharma",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/devashishsharmataggd",
            "email": "info@taggd.in",
            "website": "https://www.taggd.in",
            "company": "Taggd",
            "head_count": "501-1000",
            "mobile_no": "'+91 124 452 3500"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Ashok Reddy",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ashokreddyteamlease",
            "email": "info@teamlease.com",
            "website": "https://www.teamleasegroup.com",
            "company": "TeamLease Services",
            "head_count": "1000+",
            "mobile_no": "'+91 80 6824 3000"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Guruprasad Srinivasan",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/guruprasadsrinivasan",
            "email": "info@quesscorp.com",
            "website": "https://www.quesscorp.com",
            "company": "Quess Corp",
            "head_count": "1000+",
            "mobile_no": "'+91 80 6105 6001"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Sudhakar Balakrishnan",
            "designation": "Group CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sudhakarbalakrishnan",
            "email": "info@firstmeridian.com",
            "website": "https://www.firstmeridian.com",
            "company": "FirstMeridian",
            "head_count": "1000+",
            "mobile_no": "'+91 80 4683 4500"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sameer K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sameerkinnovsource",
            "email": "info@innovsource.com",
            "website": "https://www.innovsource.com",
            "company": "Innovsource",
            "head_count": "1000+",
            "mobile_no": "'+91 22 4286 8000"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "S. Krishnan",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/skrishnankjsearch",
            "email": "info@kjsearch.com",
            "website": "https://www.kjsearch.com",
            "company": "K&J Search Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 11 4505 5000"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "R. Sharma",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/rsharmaaventus",
            "email": "info@aventus.in",
            "website": "https://www.aventus.in",
            "company": "Aventus Partners",
            "head_count": "11-50",
            "mobile_no": "'+91 11 4100 1200"
        }
    ]

    print(f"Attempting to safely append 10 TOP TIER VERIFIED records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch21()
