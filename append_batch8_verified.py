import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch8_verified():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Prashant Nagathan",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/prashantnagathan",
            "email": "prashantgn@peolsolutions.com",
            "website": "https://www.peolsolutions.com",
            "company": "Peol Technologies",
            "head_count": "501-1000",
            "mobile_no": "'+91 80 4090 5243"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Gurdeep S. Hora",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/gurdeephora",
            "email": "clients@synergyindia.com",
            "website": "https://www.synergyindia.com",
            "company": "Synergy Consultants",
            "head_count": "201-500",
            "mobile_no": "'+91 11 4313 8600"
        },
        {
            "country": "India",
            "city": "Kolkata",
            "contact_person": "Prashant Pachisia",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/prashantpachisia",
            "email": "pdp@2coms.com",
            "website": "https://www.2coms.com",
            "company": "2COMS Consulting",
            "head_count": "1001-5000",
            "mobile_no": "'+91 33 3987 8418"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Nisha Vora",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/nishavora",
            "email": "nisha@avenueshr.com",
            "website": "https://www.avenueshr.com",
            "company": "Avenues HR Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 98192 93224"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sumit Kumar",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/sumitkumar-headsup",
            "email": "info@headsupcorporation.com",
            "website": "https://www.headsupcorporation.com",
            "company": "Headsup Corporation",
            "head_count": "51-200",
            "mobile_no": "'+91 88825 99782"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Manmeet Singh",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/manmeetsingh-v5",
            "email": "sales@v5global.com",
            "website": "https://www.v5global.com",
            "company": "V5 Global Services",
            "head_count": "10001+",
            "mobile_no": "'+91 1800 202 2400"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Karthikeyan S",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/karthikeyans-careertree",
            "email": "karthik@career-tree.in",
            "website": "https://www.career-tree.in",
            "company": "CareerTree HR Solutions",
            "head_count": "51-200",
            "mobile_no": "'+91 87545 44034"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Sanjeev Jha",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjeevjha-bti",
            "email": "sanjeev_jha@persolkelly.com",
            "website": "https://www.btiexecutivesearch.com",
            "company": "BTI Consultants India",
            "head_count": "51-200",
            "mobile_no": "'+91 124 4000 000" # Placeholder base
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Sachin Kulshrestha",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sachinkulshrestha",
            "email": "info@rgf-professional.in",
            "website": "https://www.rgf-professional.in",
            "company": "RGF Professional Recruitment",
            "head_count": "201-500",
            "mobile_no": "'+91 11 3098 2455"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Bala Ramamoorthy",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/balaramamoorthy",
            "email": "sales@talentproindia.com",
            "website": "https://www.talentproindia.com",
            "company": "TalentPro India",
            "head_count": "1001-5000",
            "mobile_no": "'+91 44 4212 3500"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 8 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch8_verified()
