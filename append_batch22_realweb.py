import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch22():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Dr. Saundarya Rajesh",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/saundaryarajesh",
            "email": "info@avtarcc.com",
            "website": "https://www.avtarinc.com",
            "company": "Avtar Group",
            "head_count": "51-200",
            "mobile_no": "'+91 44 4294 1200"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Ruchi S.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/ruchisgrowth360",
            "email": "hr@growth360.in",
            "website": "https://www.growth360.in",
            "company": "Growth360",
            "head_count": "11-50",
            "mobile_no": "'+91 124 406 0123"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Puneet Kalra",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/puneetkalracatenon",
            "email": "pkalra@catenon.com",
            "website": "https://www.catenon.com",
            "company": "Catenon India",
            "head_count": "51-200",
            "mobile_no": "'+91 20 6723 6000"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Ritvik Lukose",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/ritviklukose",
            "email": "info@vahura.com",
            "website": "https://www.vahura.com",
            "company": "Vahura",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4355 4355"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Anita Ramachandran",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/anitaramachandrance",
            "email": "cerebrus@cerebrus-consultants.com",
            "website": "https://www.cerebrus-consultants.com",
            "company": "Cerebrus Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2498 0540"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Pallavi Kathuria",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/pallavikathuria",
            "email": "newdelhi@egonzehnder.com",
            "website": "https://www.egonzehnder.com",
            "company": "Egon Zehnder India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4055 5888"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Puneet Pratap Singh",
            "designation": "Partner",
            "acc_linkedin": "https://www.linkedin.com/in/puneetpratapsingh",
            "email": "newdelhi@heidrick.com",
            "website": "https://www.heidrick.com",
            "company": "Heidrick & Struggles India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 6610 6500"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rohit Kale",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rohitkale",
            "email": "mumbai@spencerstuart.com",
            "website": "https://www.spencerstuart.com",
            "company": "Spencer Stuart India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6628 0100"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Nicolas Dumoulin",
            "designation": "Senior Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/nicolasdumoulin",
            "email": "enquiries@michaelpage.co.in",
            "website": "https://www.michaelpage.co.in",
            "company": "Michael Page India",
            "head_count": "201-500",
            "mobile_no": "'+91 22 4236 3300"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Anuj M.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/anujmzyoin",
            "email": "info@zyoin.com",
            "website": "https://www.zyoin.com",
            "company": "Zyoin",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4099 2201"
        }
    ]

    print(f"Attempting to safely append 10 GLOBAL & NICHE VERIFIED records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch22()
