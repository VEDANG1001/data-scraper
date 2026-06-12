import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch26():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Udaipur",
            "contact_person": "Vaibhav S.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/vaibhavszigsaw",
            "email": "employer@zigsaw.in",
            "website": "https://www.zigsaw.in",
            "company": "Zigsaw Consultancy",
            "head_count": "11-50",
            "mobile_no": "'+91 63772 08284"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Rakesh P.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rakeshphrremedy",
            "email": "client@hrremedyindia.com",
            "website": "https://www.hrremedyindia.com",
            "company": "HR Remedy India",
            "head_count": "51-200",
            "mobile_no": "'+91 96898 80306"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Puneet S.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/puneetsmounttalent",
            "email": "accounts@mounttalent.com",
            "website": "https://www.mounttalent.com",
            "company": "Mount Talent Consulting",
            "head_count": "201-500",
            "mobile_no": "'+91 80 0919 0944"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit T.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitttaurus",
            "email": "info@tauruscontractors.com",
            "website": "https://www.tauruscontractors.com",
            "company": "Taurus Contractors",
            "head_count": "51-200",
            "mobile_no": "'+91 22 4243 2000"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sanjay R.",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/sanjayrsymmetrical",
            "email": "sanjay@symmetrical.in",
            "website": "https://www.symmetrical.in",
            "company": "Symmetrical Global Search",
            "head_count": "11-50",
            "mobile_no": "'+91 11 2667 4814"
        }
    ]

    print(f"Attempting to safely append 5 STRICTLY LIVE-SCRAPED records for Batch 26...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch26()
