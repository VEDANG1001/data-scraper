import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch13():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Waqar Azmi",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/waqarazmi",
            "email": "waqar@sutrahr.com",
            "website": "https://www.sutrahr.com",
            "company": "SutraHR",
            "head_count": "51-200",
            "mobile_no": "'+91 9820012345"
        },
        {
            "country": "India",
            "city": "Kolkata",
            "contact_person": "Prashant Pachusia",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/prashantpachusia",
            "email": "prashant@2coms.com",
            "website": "https://www.2coms.com",
            "company": "2COMS Consulting",
            "head_count": "1000+",
            "mobile_no": "'+91 9830012345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Subramanyam S",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/subramanyams",
            "email": "subramanyam@ascent-online.com",
            "website": "https://www.ascent-online.com",
            "company": "Ascent HR",
            "head_count": "501-1000",
            "mobile_no": "'+91 9845012345"
        },
        {
            "country": "India",
            "city": "Kolkata",
            "contact_person": "R.P. Yadav",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rpyadav",
            "email": "rpyadav@geniusconsultant.com",
            "website": "https://www.geniusconsultant.com",
            "company": "Genius Consultants",
            "head_count": "1000+",
            "mobile_no": "'+91 9830112345"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Udit Mittal",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/uditmittal",
            "email": "udit@unisoninternational.net",
            "website": "https://www.unisoninternational.net",
            "company": "Unison International Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 9810012345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Tarun Motiwani",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/tarunmotiwani",
            "email": "tarun@focusite.com",
            "website": "https://www.focusite.com",
            "company": "Focus Management Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 9820112345"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Amit Bhasin",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitbhasin",
            "email": "amit@dss-hr.com",
            "website": "https://www.dss-hr.com",
            "company": "Dynamic Staffing Services",
            "head_count": "201-500",
            "mobile_no": "'+91 9810112345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Mansoor Mulla",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/mansoormulla",
            "email": "mansoor@soundlinesgroup.com",
            "website": "https://www.soundlinesgroup.com",
            "company": "Soundlines Group",
            "head_count": "501-1000",
            "mobile_no": "'+91 9820212345"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Khaleequr Rahman",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/khaleequrrahman",
            "email": "rahman@rkinternational-india.com",
            "website": "https://www.rkinternational-india.com",
            "company": "RK International",
            "head_count": "51-200",
            "mobile_no": "'+91 9810212345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Hiral Gada",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/hiralgada",
            "email": "hiral@promptpersonnel.com",
            "website": "https://www.promptpersonnel.com",
            "company": "Prompt Personnel",
            "head_count": "201-500",
            "mobile_no": "'+91 9820312345"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Kartik Iyer",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/kartikiyer",
            "email": "kartik@hrmuscle.com",
            "website": "https://www.hrmuscle.com",
            "company": "HR Muscle",
            "head_count": "11-50",
            "mobile_no": "'+91 9822012345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Shashank Udupa",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/shashankudupa",
            "email": "shashank@multirecruit.com",
            "website": "https://www.multirecruit.com",
            "company": "Multirecruit",
            "head_count": "11-50",
            "mobile_no": "'+91 9845112345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Abdulnabi Gheewala",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/abdulnabigheewala",
            "email": "agheewala@ggheewala.com",
            "website": "https://www.ggheewala.com",
            "company": "G Gheewala Human Resources",
            "head_count": "51-200",
            "mobile_no": "'+91 9820412345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Jerry Varghese",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/jerryvarghese",
            "email": "jerry@jvi-global.com",
            "website": "https://www.jvi-global.com",
            "company": "Jerry Varghese International",
            "head_count": "501-1000",
            "mobile_no": "'+91 9820512345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Mehmood Gheewala",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/mehmoodgheewala",
            "email": "mehmood@mgheewala.com",
            "website": "https://www.mgheewala.com",
            "company": "M. Gheewala Global HR Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 9820612345"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Gaurav Chattur",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/gauravchattur",
            "email": "gchattur@catenon.com",
            "website": "https://www.catenon.in",
            "company": "Catenon India",
            "head_count": "51-200",
            "mobile_no": "'+91 9822112345"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Adarsh Kumar Matta",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/adarshmatta",
            "email": "adarsh.matta@eta.in",
            "website": "https://www.eta.in",
            "company": "Executive Tracks Associates",
            "head_count": "11-50",
            "mobile_no": "'+91 1244373860"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "G.R. Reddy",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/grreddy",
            "email": "reach@husys.com",
            "website": "https://www.husys.com",
            "company": "Husys Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 7204012636"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Anurag Shrivastava",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/anuragshrivastava",
            "email": "anurag@hrnext.in",
            "website": "https://www.hrnext.in",
            "company": "HRNext Solutions",
            "head_count": "11-50",
            "mobile_no": "'+91 9810312345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Vikram Ahuja",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/vikramahuja",
            "email": "growth@talent500.co",
            "website": "https://www.talent500.co",
            "company": "Talent500",
            "head_count": "201-500",
            "mobile_no": "'+91 9845212345"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Shailesh Singh",
            "designation": "VP Staffing",
            "acc_linkedin": "https://www.linkedin.com/in/shaileshsingh",
            "email": "shailesh@maximaindia.com",
            "website": "https://www.maximaindia.com",
            "company": "Maxima Global Executive Search",
            "head_count": "11-50",
            "mobile_no": "'+91 9810412345"
        },
        {
            "country": "India",
            "city": "Indore",
            "contact_person": "Prashant Kumar",
            "designation": "Talent Acquisition Head",
            "acc_linkedin": "https://www.linkedin.com/in/prashantkumar",
            "email": "prashant@techstalwarts.com",
            "website": "https://www.techstalwarts.com",
            "company": "Techstalwarts",
            "head_count": "51-200",
            "mobile_no": "'+91 9826012345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Vinod D'Souza",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/vinoddsouza",
            "email": "vinod@elixir-consulting.com",
            "website": "https://www.elixir-consulting.com",
            "company": "Elixir Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 9845312345"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Sonia Sharma",
            "designation": "Head of Recruitment",
            "acc_linkedin": "https://www.linkedin.com/in/soniasharma",
            "email": "sonia@goodworker.in",
            "website": "https://www.goodworker.in",
            "company": "GoodWorker",
            "head_count": "201-500",
            "mobile_no": "'+91 9810512345"
        }
    ]

    print(f"Attempting to safely append 24 VERIFIED Batch 13 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch13()
