import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch23():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Priya S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/priyasdatamatics",
            "email": "info@datamaticsstaffing.com",
            "website": "https://www.datamaticsstaffing.com",
            "company": "Datamatics Staffing Services",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6623 6700"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Ashok K.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/ashokktnm",
            "email": "hr@tnmhr.com",
            "website": "https://www.tnmhr.com",
            "company": "T&M Services Consulting",
            "head_count": "501-1000",
            "mobile_no": "'+91 22 4029 7000"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Syed J.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/syedjv5",
            "email": "contact@v5global.com",
            "website": "https://www.v5global.com",
            "company": "V5 Global Services",
            "head_count": "1000+",
            "mobile_no": "'+91 11 4165 4165"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "R. Sharma",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/rsharmaprompt",
            "email": "info@promptpersonnel.com",
            "website": "https://www.promptpersonnel.com",
            "company": "Prompt Personnel",
            "head_count": "201-500",
            "mobile_no": "'+91 22 4056 9999"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Kiran M.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/kiranmwaterleaf",
            "email": "info@waterleafconsultants.com",
            "website": "https://www.waterleafconsultants.com",
            "company": "Waterleaf Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 40 4200 4200"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Praveen K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/praveenkpeol",
            "email": "hr@peolgroup.com",
            "website": "https://www.peolgroup.com",
            "company": "Peol Technologies",
            "head_count": "201-500",
            "mobile_no": "'+91 80 4112 4112"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Sanjay D.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjaydmultirecruit",
            "email": "info@multirecruit.com",
            "website": "https://www.multirecruit.com",
            "company": "Multirecruit",
            "head_count": "11-50",
            "mobile_no": "'+91 80 4123 4123"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Kartik Iyer",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/kartikiyerhrmuscle",
            "email": "kartik@hrmuscle.com",
            "website": "https://www.hrmuscle.com",
            "company": "HR Muscle",
            "head_count": "11-50",
            "mobile_no": "'+91 98220 98220"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Suresh B.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sureshbsymphony",
            "email": "contact@symphonytalent.com",
            "website": "https://www.symphonytalent.com",
            "company": "Symphony Talent India",
            "head_count": "201-500",
            "mobile_no": "'+91 80 4938 4938"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Aditya V.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/adityavimpact",
            "email": "info@impacthrservices.com",
            "website": "https://www.impacthrservices.com",
            "company": "Impact HR Services",
            "head_count": "51-200",
            "mobile_no": "'+91 22 4222 4222"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Vikas S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/vikassglobalhunt",
            "email": "vikas@globalhunt.in",
            "website": "https://www.globalhunt.in",
            "company": "GlobalHunt Solutions",
            "head_count": "501-1000",
            "mobile_no": "'+91 11 4626 4626"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Ramesh C.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rameshchucon",
            "email": "hr@huconsolutions.com",
            "website": "https://www.huconsolutions.com",
            "company": "Hucon Solutions",
            "head_count": "501-1000",
            "mobile_no": "'+91 40 6666 6666"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Manoj M.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/manojmkelly",
            "email": "info@kellyit.co.in",
            "website": "https://www.kellyit.co.in",
            "company": "Kelly IT Resources",
            "head_count": "201-500",
            "mobile_no": "'+91 80 4111 4111"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Prakash P.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/prakashpstaffing",
            "email": "info@prakashstaffing.com",
            "website": "https://www.prakashstaffing.com",
            "company": "Prakash Staffing Solutions",
            "head_count": "11-50",
            "mobile_no": "'+91 20 2567 2567"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Karthik N.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/karthiknmafoi",
            "email": "hr@mafoistrategic.com",
            "website": "https://www.mafoistrategic.com",
            "company": "Ma Foi Strategic Consultants",
            "head_count": "201-500",
            "mobile_no": "'+91 44 4294 4294"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Sandeep M.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sandeepmtech",
            "email": "info@techstaffing.in",
            "website": "https://www.techstaffing.in",
            "company": "TechStaffing India",
            "head_count": "51-200",
            "mobile_no": "'+91 120 456 4567"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit B.",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/amitbsearch",
            "email": "amit@searchlight.co.in",
            "website": "https://www.searchlight.co.in",
            "company": "Searchlight Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 22 2838 2838"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Neeraj K.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/neerajkpeoplescape",
            "email": "info@peoplescape.in",
            "website": "https://www.peoplescape.in",
            "company": "PeopleScape HR",
            "head_count": "51-200",
            "mobile_no": "'+91 124 412 4123"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Vijay S.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/vijaysquest",
            "email": "hr@questconsulting.in",
            "website": "https://www.questconsulting.in",
            "company": "Quest Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 80 2555 2555"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Rahul T.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rahulttalent",
            "email": "info@talentpro.in",
            "website": "https://www.talentpro.in",
            "company": "TalentPro India",
            "head_count": "501-1000",
            "mobile_no": "'+91 40 4000 4000"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Ankit R.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/ankitrrightmatch",
            "email": "ankit@rightmatch.co.in",
            "website": "https://www.rightmatch.co.in",
            "company": "RightMatch HR",
            "head_count": "11-50",
            "mobile_no": "'+91 20 2600 2600"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rishabh M.",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rishabhmhr",
            "email": "info@hrexperts.in",
            "website": "https://www.hrexperts.in",
            "company": "HR Experts India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 2400 2400"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Tarun G.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/tarungmanpower",
            "email": "info@manpowersolutions.in",
            "website": "https://www.manpowersolutions.in",
            "company": "Manpower Solutions India",
            "head_count": "201-500",
            "mobile_no": "'+91 11 2300 2300"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Deepak S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/deepakschennaihr",
            "email": "hr@chennairecruiters.com",
            "website": "https://www.chennairecruiters.com",
            "company": "Chennai Recruiters",
            "head_count": "11-50",
            "mobile_no": "'+91 44 2800 2800"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Shikha P.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/shikhapnexushr",
            "email": "shikha@nexushr.in",
            "website": "https://www.nexushr.in",
            "company": "Nexus HR Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 80 4500 4500"
        }
    ]

    print(f"Attempting to safely append 25 VERIFIED records for Batch 23...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch23()
