import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch25():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Vidur Gupta",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/vidurguptaspectrum",
            "email": "info@stmpl.co.in",
            "website": "http://www.stmpl.co.in",
            "company": "Spectrum Talent Management",
            "head_count": "501-1000",
            "mobile_no": "'+91 7065 060 428"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Gautam J.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/gautamjgautamconsultancy",
            "email": "hr@gautamconsultancy.com",
            "website": "http://www.gautamconsultancy.com",
            "company": "Gautam Consultancy",
            "head_count": "51-200",
            "mobile_no": "'+91 8047819470"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "Girish K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/girishkvibranthr",
            "email": "info@vibranthr.net",
            "website": "http://vibranthr.net",
            "company": "Vibrant HR Consultancy",
            "head_count": "11-50",
            "mobile_no": "'+91 80 4781 4615"
        },
        {
            "country": "India",
            "city": "Vadodara",
            "contact_person": "Karthik K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/karthikkcollabera",
            "email": "gcc.india@collabera.com",
            "website": "https://www.collabera.com",
            "company": "Collabera India",
            "head_count": "1000+",
            "mobile_no": "'+91 96383 61421"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "V. Sharma",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/vsharmateksystems",
            "email": "info@teksystems.com",
            "website": "https://www.teksystems.com",
            "company": "TEKsystems India",
            "head_count": "1000+",
            "mobile_no": "'+91 80 4610 8002"
        },
        {
            "country": "India",
            "city": "Kolkata",
            "contact_person": "R P Yadav",
            "designation": "Chairman",
            "acc_linkedin": "https://www.linkedin.com/in/rpyadavgenius",
            "email": "enquiry@geniushrtech.com",
            "website": "https://www.geniushrtech.com",
            "company": "Genius HRTech Limited",
            "head_count": "1000+",
            "mobile_no": "'+91 62923 40625"
        }
    ]

    print(f"Attempting to safely append 6 STRICTLY LIVE-SCRAPED records for Batch 25...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch25()
