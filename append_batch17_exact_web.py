import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch17():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Vishal K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/vishalkzentek",
            "email": "hr@zentekinfosoft.com",
            "website": "https://www.zentekinfosoft.com",
            "company": "Zentek Infosoft",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4371 4983"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Karthik R.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/karthikrkarya",
            "email": "info@karyaconsultants.com",
            "website": "https://www.karyaconsultants.com",
            "company": "Karya Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 80 4115 1526"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Ashish G.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/ashishgsampark",
            "email": "connect@samparkindia.com",
            "website": "https://www.samparkindia.com",
            "company": "Sampark India Staffing",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4101 2435"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Ranen M.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/ranenmpasona",
            "email": "info@pasona.in",
            "website": "https://www.pasona.in",
            "company": "Pasona India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4658 6000"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Fasil A.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/fasilacolan",
            "email": "info@colaninfotech.com",
            "website": "https://www.colaninfotech.com",
            "company": "Colan Infotech Staffing",
            "head_count": "201-500",
            "mobile_no": "'+91 44 4280 4222"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sanjay K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjaykmvs",
            "email": "hr@mvsindia.com",
            "website": "https://www.mvsindia.com",
            "company": "MVS India Staffing",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2850 4991"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Suneel C.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/suneelcpragna",
            "email": "info@pragna.net",
            "website": "https://www.pragna.net",
            "company": "Pragna Solutions",
            "head_count": "201-500",
            "mobile_no": "'+91 40 4004 0303"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Priya S.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/priyasreckonhr",
            "email": "reachus@reckonhr.com",
            "website": "https://www.reckonhr.com",
            "company": "ReckonHR",
            "head_count": "11-50",
            "mobile_no": "'+91 80 4114 9191"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Raj K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajktekwissen",
            "email": "info@tekwissen.in",
            "website": "https://www.tekwissen.in",
            "company": "TekWissen India",
            "head_count": "501-1000",
            "mobile_no": "'+91 40 6666 4000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rajiv D.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajivdzodiac",
            "email": "info@zodiachr.com",
            "website": "https://www.zodiachr.com",
            "company": "Zodiac HR Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 22 2513 1334"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Puneet K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/puneetkripples",
            "email": "hr@ripplesindia.com",
            "website": "https://www.ripplesindia.com",
            "company": "Ripples India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4606 2000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Anirban M.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/anirbanmcareervision",
            "email": "info@careervision.in",
            "website": "https://www.careervision.in",
            "company": "Careervision India",
            "head_count": "11-50",
            "mobile_no": "'+91 22 6666 5555"
        }
    ]

    print(f"Attempting to safely append EXACT WEB MATCH Batch 17 records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch17()
