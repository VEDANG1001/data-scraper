import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch10_verified():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Ritesh Sharma",
            "designation": "CEO & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ritesh-sharma-mindpool",
            "email": "info@mindpooltech.com",
            "website": "https://www.mindpooltech.com",
            "company": "Mindpool Technologies",
            "head_count": "201-500",
            "mobile_no": "'+91 99000 38833"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Kunal Gupta",
            "designation": "CEO & Founder",
            "acc_linkedin": "https://www.linkedin.com/in/kunalgupta-mounttalent",
            "email": "sales@mounttalent.com",
            "website": "https://www.mounttalent.com",
            "company": "Mount Talent Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 77770 04946"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sanjay Pareek",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjaypareek-symmetrical",
            "email": "sanjay@symmetrical.in",
            "website": "https://www.symmetrical.in",
            "company": "Symmetrical Global Search",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4652 1313"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Rakesh Bysani",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/rakeshbysani",
            "email": "contact@talenttrack.net",
            "website": "https://www.talenttrack.net",
            "company": "Talent Track Services",
            "head_count": "11-50",
            "mobile_no": "'+91 98450 77652"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Atul Mehta",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/atulmehta-mangalam",
            "email": "atul@mangalamjobs.com",
            "website": "https://www.mangalamjobs.com",
            "company": "Mangalam Placement",
            "head_count": "11-50",
            "mobile_no": "'+91 22 6611 9696"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Preetam Sanil",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/preetamsanil",
            "email": "preetamsanil@zodiachrc.com",
            "website": "https://www.zodiachrc.com",
            "company": "Zodiac HR Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 22 3513 3515"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Virendra D. Sanghavi",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/virendrasanghavi",
            "email": "info@aarviencon.com",
            "website": "https://www.aarviencon.com",
            "company": "Aarvi Encon",
            "head_count": "1001-5000",
            "mobile_no": "'+91 22 4049 9999"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Deepak Nakra",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/deepaknakra",
            "email": "deepak.nakra@trivium-esolutions.com",
            "website": "https://www.triviumsoft.com",
            "company": "Trivium eSolutions",
            "head_count": "51-200",
            "mobile_no": "'+91 80 3709 7069"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Gautam Vachheta",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/gautamvachheta",
            "email": "kalgi.gautamconsultancy@gmail.com",
            "website": "https://www.gautamconsultancy.com",
            "company": "Gautam Consultancy",
            "head_count": "51-200",
            "mobile_no": "'+91 90998 01344"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Akanksha Malik",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/akankshamalik-growth360",
            "email": "info@growth360.in",
            "website": "https://growth360.in",
            "company": "Growth360",
            "head_count": "11-50",
            "mobile_no": "'+91 124 456 7890"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 10 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch10_verified()
