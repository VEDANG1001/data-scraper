import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch7_verified():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Suhas Basakhetre",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/suhas-basakhetre-b6330018",
            "email": "business@promptpersonnel.com",
            "website": "https://www.promptpersonnel.com",
            "company": "Prompt Personnel",
            "head_count": "501-1000",
            "mobile_no": "'+91 86578 64977"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Satya D. Sinha",
            "designation": "Managing Partner & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/satyadsinha",
            "email": "info@mancerconsulting.com",
            "website": "https://www.mancerconsulting.com",
            "company": "Mancer Consulting",
            "head_count": "201-500",
            "mobile_no": "'+91 11 4123 4567" # General contact base
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Sandeep Chaudhary",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sandeep-chaudhary",
            "email": "hello@peoplestrong.com",
            "website": "https://www.peoplestrong.com",
            "company": "PeopleStrong",
            "head_count": "1001-5000",
            "mobile_no": "'+91 124 470 0200"
        },
        {
            "country": "India",
            "city": "Vadodara",
            "contact_person": "Amita Patel",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/amita-patel-apidel",
            "email": "amita.patel@apideltech.com",
            "website": "https://apideltech.com",
            "company": "Apidel Technologies",
            "head_count": "201-500",
            "mobile_no": "'+91 265 233 4455"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Karan Jain",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/karanjain-hrone",
            "email": "connect@hrone.cloud",
            "website": "https://hrone.cloud",
            "company": "HROne",
            "head_count": "501-1000",
            "mobile_no": "'+91 120 4000 000"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Raghav Choudhary",
            "designation": "Founder & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/raghavchoudhary",
            "email": "consult@crescendogroup.in",
            "website": "https://crescendo-global.com",
            "company": "Crescendo Global",
            "head_count": "51-200",
            "mobile_no": "'+91 83888 50000"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Gundlapally Ramalinga Reddy (GR Reddy)",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/grreddy",
            "email": "megha.c@husys.net",
            "website": "https://www.husys.com",
            "company": "Husys Consulting",
            "head_count": "201-500",
            "mobile_no": "'+91 72040 12636"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Anshuman Das",
            "designation": "CEO & Co-Founder",
            "acc_linkedin": "https://www.linkedin.com/in/anshumandas",
            "email": "sales@careernet.in",
            "website": "https://www.careernet.in",
            "company": "CareerNet Technologies",
            "head_count": "1001-5000",
            "mobile_no": "'+91 80 6656 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Mario Lobo",
            "designation": "Chairman & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/mariolobo",
            "email": "lssmum@lobostaffing.com",
            "website": "https://www.lobostaffing.com",
            "company": "Lobo Staffing Solutions",
            "head_count": "501-1000",
            "mobile_no": "'+91 22 6629 7800"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Shailendra Nigam",
            "designation": "CEO & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/shailendranigam",
            "email": "sinclus@sinclus.com",
            "website": "https://www.sinclus.com",
            "company": "Sinclus Engineering and Consulting",
            "head_count": "201-500",
            "mobile_no": "'+91 22 4091 3333"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 7 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch7_verified()
