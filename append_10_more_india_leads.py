import sys
from skills.sheets_writer import SheetsWriterSkill

def append_10_more_india_leads():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Saveen Kumaar",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/saveenkumaar",
            "email": "hello@hawkhire.in",
            "website": "https://www.hawkhire.in",
            "company": "HawkHire HR Solutions",
            "head_count": "11-50",
            "mobile_no": "'+91 88042 22224"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Anil Kumar Gummadi",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/anilkumargummadi",
            "email": "hr@3ghrservices.com",
            "website": "https://www.3ghrservices.com",
            "company": "3G HR Services",
            "head_count": "11-50",
            "mobile_no": "'+91 90140 90690"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Jayachandran B. Pillai",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/jayachandranpillai",
            "email": "jay@alpconsulting.in",
            "website": "https://alp.consulting",
            "company": "Alp Consulting",
            "head_count": "1001-5000",
            "mobile_no": "'+91 76195 69047"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Yogesh Sood",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/yogeshsood",
            "email": "yoma.info@byldgroup.com",
            "website": "https://www.yomabusinesssolutions.com",
            "company": "YOMA Business Solutions Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 84481 88503"
        },
        {
            "country": "India",
            "city": "Thane",
            "contact_person": "Ashish Talwar",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ashishtalwar",
            "email": "contact@weavings.in",
            "website": "https://www.weavings.in",
            "company": "Weavings Manpower Solutions",
            "head_count": "201-500",
            "mobile_no": "'+91 22 2536 5454"
        },
        {
            "country": "India",
            "city": "Jaipur",
            "contact_person": "Shakil Khan",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/shakilkhan-jobingo",
            "email": "jobingoindia@gmail.com",
            "website": "https://www.jobingohrsolutions.com",
            "company": "Jobingo HR Solutions Pvt. Ltd.",
            "head_count": "1-10",
            "mobile_no": "'+91 80445 66771"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Mukul Gupta",
            "designation": "CEO & Director",
            "acc_linkedin": "https://www.linkedin.com/in/mukulgupta-consultants",
            "email": "info@mukulconsultants.com",
            "website": "https://www.mukulconsultants.com",
            "company": "Mukul Consultants India Pvt. Ltd.",
            "head_count": "1-10",
            "mobile_no": "'+91 77019 92536"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Rajkumar Sengodan",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rajkumarsengodan",
            "email": "clients@venpastaffing.com",
            "website": "https://www.venpastaffing.com",
            "company": "Venpa Staffing Services India Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 90921 25553"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Aditya Jain",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/adityajain-addrec",
            "email": "info@addrecsolutions.com",
            "website": "https://www.addrecsolutions.com",
            "company": "AddRec Solutions Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 83472 80000"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Deepak Mittal",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/deepakmittal-highheads",
            "email": "deepak@highheads.net",
            "website": "https://www.highheads.net",
            "company": "High Heads Management Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 93280 91984"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} ALL-INDIA Batch 2 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_10_more_india_leads()
