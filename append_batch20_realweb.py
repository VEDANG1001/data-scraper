import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch20():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sonal Agrawal",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/sonal-agrawal-accord",
            "email": "client@accordindia.net",
            "website": "https://www.accordindia.net",
            "company": "Accord India",
            "head_count": "51-200",
            "mobile_no": "'+91 98338 76758"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Tarun Bali",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/tarunbalipositivemoves",
            "email": "contact@positivemoves.com",
            "website": "https://www.positivemoves.com",
            "company": "Positive Moves Consulting",
            "head_count": "201-500",
            "mobile_no": "'+91 124 466 2200"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Kamal Karanth",
            "designation": "Co-Founder",
            "acc_linkedin": "https://www.linkedin.com/in/kamalkaranth",
            "email": "engage@xpheno.com",
            "website": "https://www.xpheno.com",
            "company": "Xpheno",
            "head_count": "201-500",
            "mobile_no": "'+91 98453 31138"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "Aditya Narayan Mishra",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/adityanarayanmishra",
            "email": "info@cielhr.com",
            "website": "https://www.cielhr.com",
            "company": "CIEL HR",
            "head_count": "1000+",
            "mobile_no": "'+91 80 4910 9999"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Kapil Sharma",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/kapilsharmasilverpeople",
            "email": "enquiry@silverpeople.in",
            "website": "https://www.silverpeople.in",
            "company": "SilverPeople",
            "head_count": "51-200",
            "mobile_no": "'+91 96204 39053"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Rajesh K.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajeshkomam",
            "email": "corporate@omamconsultants.com",
            "website": "https://www.omamconsultants.com",
            "company": "Omam Consultants",
            "head_count": "201-500",
            "mobile_no": "'+91 96531 97105"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Vijay K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/vijaykcornerstone",
            "email": "vijay@cornerstone.co.in",
            "website": "https://www.cornerstone.co.in",
            "company": "CornerStone International Group",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2831 6614"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "K. Sudarshan",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ksudarshanema",
            "email": "k.sudarshan@ema-partners.com",
            "website": "https://www.ema-partners.com",
            "company": "EMA Partners India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 4004 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Dinesh Mirchandani",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/dineshmirchandani",
            "email": "dinesh.mirchandani@boyden.com",
            "website": "https://www.boyden.com",
            "company": "Boyden India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6124 3500"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Preety Kumar",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/preetykumaramrop",
            "email": "preety.kumar@amrop.in",
            "website": "https://www.amrop.in",
            "company": "Amrop India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4165 4165"
        }
    ]

    print(f"Attempting to safely append 10 PREMIUM EXACT MATCH records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch20()
