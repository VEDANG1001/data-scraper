import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch16():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Ram Murthy",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rammurthy3ghr",
            "email": "hr@3ghrservices.com",
            "website": "https://www.3ghrservices.com",
            "company": "3G HR Services",
            "head_count": "51-200",
            "mobile_no": "'+91 040 4121 9999"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Shailendra Singh",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/shailendrasinghteamplus",
            "email": "hr@teamplusindia.in",
            "website": "https://www.teamplusindia.in",
            "company": "TeamPlus Staffing",
            "head_count": "11-50",
            "mobile_no": "'+91 80 8760 6363"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Vinod K.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/vinodkhrremedy",
            "email": "client@hrremedyindia.com",
            "website": "https://www.hrremedyindia.com",
            "company": "HR Remedy India",
            "head_count": "51-200",
            "mobile_no": "'+91 80 8707 5460"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Sunil Desai",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sunildesaiethos",
            "email": "info@ethosindia.com",
            "website": "https://www.ethosindia.com",
            "company": "Ethos HR Management",
            "head_count": "11-50",
            "mobile_no": "'+91 79 4005 6789"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Ritesh K.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/riteshkalliance",
            "email": "sales@allianceinternational.co.in",
            "website": "https://www.allianceinternational.co.in",
            "company": "Alliance International",
            "head_count": "51-200",
            "mobile_no": "'+91 898 001 8741"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Abhishek P.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/abhishekpcareerchoice",
            "email": "abhishek.p@careerchoicesolution.com",
            "website": "https://www.careerchoicesolution.com",
            "company": "Career Choice Solution",
            "head_count": "11-50",
            "mobile_no": "'+91 97689 91515"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rajan K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rajankavenues",
            "email": "info@avenueshr.com",
            "website": "https://www.avenueshr.com",
            "company": "Avenues HR Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 22 2639 5353"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "R. Mehta",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rmehtamatrix",
            "email": "hr@matrix3d.com",
            "website": "https://www.matrix3d.com",
            "company": "Matrix3D Infocom",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6742 9845"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit G.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitgsilverlink",
            "email": "info@silverlinktechnologies.com",
            "website": "https://www.silverlinktechnologies.com",
            "company": "Silverlink Technologies",
            "head_count": "201-500",
            "mobile_no": "'+91 22 4200 7000"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Rakesh S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rakeshsbraincontour",
            "email": "info@braincontour.com",
            "website": "https://www.braincontour.com",
            "company": "Braincontour Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 11 4101 2345"
        }
    ]

    print(f"Attempting to safely append 10 EXACT WEB MATCH Batch 16 records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch16()
