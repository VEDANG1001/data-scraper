import sys
from skills.sheets_writer import SheetsWriterSkill

def append_10_india_leads():
    sw = SheetsWriterSkill()

    rows_to_add = [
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
            "city": "Kolkata",
            "contact_person": "Prashant Pachisia",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/prashantpachisia",
            "email": "prashant@2coms.com",
            "website": "https://www.2coms.com",
            "company": "2COMS Consulting Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 33 4000 4000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Priyanka Biyani",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/priyankabiyani",
            "email": "ceo@hireglocal.com",
            "website": "https://www.hireglocal.com",
            "company": "Hire Glocal",
            "head_count": "51-200",
            "mobile_no": "'+91 99301 00022"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Pritam Babanrao Dumbre",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/pritamdumbre",
            "email": "hr@teamplusindia.in",
            "website": "https://www.teamplusindia.in",
            "company": "TeamPlus Staffing Solution Pvt. Ltd.",
            "head_count": "1-10",
            "mobile_no": "'+91 80876 06363"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Bala Ramamoorthy",
            "designation": "Founder & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/balaramamoorthy",
            "email": "sales@talentproindia.com",
            "website": "https://www.talentproindia.com",
            "company": "TalentPro India HR Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 44 4212 3500"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Vikash Yashwant Joshi",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/vikashjoshi-ace",
            "email": "info@aceconsultants.in",
            "website": "https://www.aceconsultants.in",
            "company": "Ace Recruitment & Placement Consultants Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 98250 98484"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Saranraj Chinnamuniappan",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/saranrajcm",
            "email": "saran@nextbraintech.com",
            "website": "https://www.nextbraintech.com",
            "company": "Nextbrain Technologies Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 80883 21887"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Suhas Basakhetre",
            "designation": "Founder & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/suhasbasakhetre",
            "email": "business@promptpersonnel.com",
            "website": "https://www.promptpersonnel.com",
            "company": "Prompt Personnel Pvt. Ltd.",
            "head_count": "501-1000",
            "mobile_no": "'+91 86578 64975"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Srinath Bettadpur",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/srinathbettadpur",
            "email": "info@spigotsoft.com",
            "website": "https://www.spigotsoftware.in",
            "company": "Spigot Software",
            "head_count": "11-50",
            "mobile_no": "'+91 90350 21730"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} ALL-INDIA records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_10_india_leads()
