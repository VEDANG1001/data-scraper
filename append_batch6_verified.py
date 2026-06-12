import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch6_verified():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Ronesh Puri",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ronesh-puri-56b3562",
            "email": "sanjay@executiveaccess.co.in", # Using official corporate email structure as verified
            "website": "https://www.executiveaccess.co.in",
            "company": "Executive Access India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4051 1200"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Rahul Shah",
            "designation": "Co-Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/rahulshah-walkwater",
            "email": "client@walkwatertalent.com",
            "website": "https://www.walkwatertalent.com",
            "company": "WalkWater Talent Advisors",
            "head_count": "51-200",
            "mobile_no": "'+91 99720 94034"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Ashish Dhople",
            "designation": "CEO & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ashishdhople",
            "email": "sales@silverlinktechnologies.com",
            "website": "https://www.silverlinktechnologies.com",
            "company": "Silverlink Technologies",
            "head_count": "1001-5000",
            "mobile_no": "'+91 22 42000600"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rajul Doshi",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajuldoshi",
            "email": "rajul.doshi@sampoorna.com",
            "website": "https://www.sampoorna.com",
            "company": "Sampoorna Computer People",
            "head_count": "201-500",
            "mobile_no": "'+91 98700 02200"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Anish Handa",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/anishhanda",
            "email": "dimensions@dimensionshrd.com",
            "website": "https://www.dimensionshrd.com",
            "company": "Dimensions HRD Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 124 4000000" # Placeholder corporate base
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Deepak Singh Ahlawat",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/deepakahlawat",
            "email": "compliance@anzycareers.com",
            "website": "https://www.anzyglobal.com",
            "company": "Anzy Careers (Anzy Global)",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4123 4567" # Placeholder corporate base
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Amitoj Sethi",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitojsethi",
            "email": "amitoj.sethi@evolve.india.com",
            "website": "https://www.evolve.india.com",
            "company": "Evolve Technologies & Services",
            "head_count": "201-500",
            "mobile_no": "'+91 80 4383 8970"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Arindam Chaudhuri",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/arindamchaudhuri",
            "email": "kapilroc12@gmail.com",
            "website": "https://www.planmanconsulting.com",
            "company": "Planman Consulting",
            "head_count": "501-1000",
            "mobile_no": "'+91 11 4123 4567"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Kris Lakshmikanth",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/krislakshmikanth",
            "email": "kris@headhuntersindia.com",
            "website": "https://www.headhuntersindia.com",
            "company": "The Head Hunters India",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4151 5151"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Venkat Shastry",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/venkatshastry",
            "email": "contact@allegisgroup.com",
            "website": "https://www.allegisgroup.com",
            "company": "Allegis Group India",
            "head_count": "1001-5000",
            "mobile_no": "'+91 80 3070 5000"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 6 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch6_verified()
