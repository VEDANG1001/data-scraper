import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch5_verified():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sandeep Gulati",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sandeep-gulati",
            "email": "enquiry@manpowergroup.com",
            "website": "https://www.manpowergroup.co.in",
            "company": "ManpowerGroup India",
            "head_count": "1001-5000",
            "mobile_no": "'+91 1800 120 120 000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rahul Kanodia",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rahulkanodia-datamatics",
            "email": "investors@datamatics.com",
            "website": "https://www.datamatics.com",
            "company": "Datamatics Staffing Services",
            "head_count": "5001-10000",
            "mobile_no": "'+91 22 6102 0000"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "B. Ravi Ramakrishnan",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/braviramakrishnan",
            "email": "business@tminetwork.com",
            "website": "https://www.tminetwork.com",
            "company": "TMI Group",
            "head_count": "1001-5000",
            "mobile_no": "'+91 40 6676 5000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Joseph Devasia",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/josephdevasia",
            "email": "jdevasia@antal.com",
            "website": "https://www.antal.com",
            "company": "Antal International India",
            "head_count": "1001-5000",
            "mobile_no": "'+91 22 4063 4908"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Dhar Patadia",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/dharpatadia",
            "email": "info@collabera.com",
            "website": "https://www.collabera.com",
            "company": "Collabera India",
            "head_count": "10001+",
            "mobile_no": "'+91 265 230 2618"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Ashok Reddy",
            "designation": "Co-Founder & Executive Vice Chairman",
            "acc_linkedin": "https://www.linkedin.com/in/ashokreddy",
            "email": "corporateaffairs@teamlease.com",
            "website": "https://group.teamlease.com",
            "company": "TeamLease Services",
            "head_count": "10001+",
            "mobile_no": "'+91 80 6824 3333"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Vinod Subramanian",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/vinodsubramanian",
            "email": "hello@weareams.com",
            "website": "https://www.weareams.com",
            "company": "FlexAbility by AMS",
            "head_count": "1001-5000",
            "mobile_no": "'+91 11 4050 2000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Waqar Azmi",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/waqarazmi",
            "email": "careers@sutrahr.com",
            "website": "https://www.sutrahr.com",
            "company": "SutraHR",
            "head_count": "51-200",
            "mobile_no": "'+91 92222 14188"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rashesh Doshi",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rasheshdoshi",
            "email": "rasheshdoshi@tcmail.co.in",
            "website": "https://www.talentcorner.in",
            "company": "Talent Corner HR Services",
            "head_count": "201-500",
            "mobile_no": "'+91 22 4297 5100"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sunil Goel",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sunilgoel-globalhunt",
            "email": "corporate@globalhunt.in",
            "website": "https://www.globalhunt.in",
            "company": "GlobalHunt India",
            "head_count": "501-1000",
            "mobile_no": "'+91 120 358 0000"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 5 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch5_verified()
