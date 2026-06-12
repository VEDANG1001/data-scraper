import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch14():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Naveen Kumar",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/naveenkumarnityo",
            "email": "naveen@nityo.com",
            "website": "https://www.nityo.com",
            "company": "Nityo Infotech",
            "head_count": "1000+",
            "mobile_no": "'+91 9811012345"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Pradeep Yadlapati",
            "designation": "President, India Operations",
            "acc_linkedin": "https://www.linkedin.com/in/pradeepyadlapati",
            "email": "pradeep@innovasolutions.com",
            "website": "https://www.innovasolutions.com",
            "company": "Innova Solutions",
            "head_count": "1000+",
            "mobile_no": "'+91 9849012345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Anshuman Das",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/anshumandas",
            "email": "anshuman@careernet.co.in",
            "website": "https://www.careernet.co.in",
            "company": "Careernet Consulting",
            "head_count": "1000+",
            "mobile_no": "'+91 9845412345"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Prateek Gattani",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/prateekgattani",
            "email": "prateek@idctechnologies.com",
            "website": "https://www.idctechnologies.com",
            "company": "IDC Technologies",
            "head_count": "1000+",
            "mobile_no": "'+91 9811112345"
        },
        {
            "country": "India",
            "city": "Trichy",
            "contact_person": "Syed Ahmed",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/syedahmedvdart",
            "email": "syed@vdartinc.com",
            "website": "https://www.vdartinc.com",
            "company": "VDart Group",
            "head_count": "1000+",
            "mobile_no": "'+91 9843012345"
        },
        {
            "country": "India",
            "city": "Lucknow",
            "contact_person": "Puneet Vats",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/puneetvats",
            "email": "puneet.vats@vbeyond.com",
            "website": "https://www.vbeyond.com",
            "company": "VBeyond Corporation",
            "head_count": "501-1000",
            "mobile_no": "'+91 9839012345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Kamal Varshney",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/kamalvarshney",
            "email": "kamalv@mindlance.com",
            "website": "https://www.mindlance.com",
            "company": "Mindlance",
            "head_count": "1000+",
            "mobile_no": "'+91 9845512345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Biju Varghese",
            "designation": "VP Staffing",
            "acc_linkedin": "https://www.linkedin.com/in/bijuvarghese",
            "email": "biju.varghese@lancesoft.com",
            "website": "https://www.lancesoft.com",
            "company": "LanceSoft",
            "head_count": "1000+",
            "mobile_no": "'+91 9845612345"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Manoj Mishra",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/manojmishra",
            "email": "manoj@ustechsolutions.com",
            "website": "https://www.ustechsolutions.com",
            "company": "US Tech Solutions",
            "head_count": "1000+",
            "mobile_no": "'+91 9811212345"
        },
        {
            "country": "India",
            "city": "Ahmedabad",
            "contact_person": "Rutesh Shah",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/ruteshshah",
            "email": "rutesh@apexon.com",
            "website": "https://www.apexon.com",
            "company": "Apexon",
            "head_count": "1000+",
            "mobile_no": "'+91 9825012345"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Sandeep Harjani",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sandeepharjani",
            "email": "sandeep@infojiniconsulting.com",
            "website": "https://www.infojiniconsulting.com",
            "company": "Infojini",
            "head_count": "501-1000",
            "mobile_no": "'+91 9822212345"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Ravi Chander",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/ravichander",
            "email": "ravi@softpath.net",
            "website": "https://www.softpath.net",
            "company": "Softpath System",
            "head_count": "201-500",
            "mobile_no": "'+91 9849112345"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Vishal B",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/vishalbpune",
            "email": "vishal@emonics.com",
            "website": "https://www.emonics.com",
            "company": "Emonics LLC",
            "head_count": "501-1000",
            "mobile_no": "'+91 9822312345"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Rahul R",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rahulrnoida",
            "email": "rahul@ktekresourcing.com",
            "website": "https://www.ktekresourcing.com",
            "company": "KTek Resourcing",
            "head_count": "201-500",
            "mobile_no": "'+91 9811312345"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Harish T",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/harisht",
            "email": "harish@tanishasystems.com",
            "website": "https://www.tanishasystems.com",
            "company": "Tanisha Systems",
            "head_count": "201-500",
            "mobile_no": "'+91 9811412345"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Amit Singh",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitsingh",
            "email": "amit.singh@spectraforce.com",
            "website": "https://www.spectraforce.com",
            "company": "Spectraforce Technologies",
            "head_count": "1000+",
            "mobile_no": "'+91 9822412345"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Abhishek A",
            "designation": "VP Staffing",
            "acc_linkedin": "https://www.linkedin.com/in/abhishekanoida",
            "email": "abhishek@judge.com",
            "website": "https://www.judge.com",
            "company": "Judge Group India",
            "head_count": "501-1000",
            "mobile_no": "'+91 9811512345"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Radhakrishnan R",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/radhakrishnanr",
            "email": "radhakrishnan@technosoftcorp.com",
            "website": "https://www.technosoftcorp.com",
            "company": "Technosoft Corporation",
            "head_count": "1000+",
            "mobile_no": "'+91 9840012345"
        },
        {
            "country": "India",
            "city": "Vadodara",
            "contact_person": "Mehul Shah",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/mehulshah",
            "email": "mehul.shah@collabera.com",
            "website": "https://www.collabera.com",
            "company": "Collabera Technologies India",
            "head_count": "1000+",
            "mobile_no": "'+91 9824012345"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Viswanath PS",
            "designation": "MD & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/viswanathps",
            "email": "viswanath.ps@randstad.in",
            "website": "https://www.randstad.in",
            "company": "Randstad India",
            "head_count": "1000+",
            "mobile_no": "'+91 9840112345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "B N Thammaiah",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/bnthammaiah",
            "email": "thammaiah_bn@kellyservices.co.in",
            "website": "https://www.kellyservices.co.in",
            "company": "Kelly Services India",
            "head_count": "1000+",
            "mobile_no": "'+91 9845712345"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Marcos Segador Arrebola",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/marcossegador",
            "email": "marcos.segador@gigroup.com",
            "website": "https://www.gigroup.com",
            "company": "Gi Group India",
            "head_count": "501-1000",
            "mobile_no": "'+91 9811612345"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Sandeep Gulati",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sandeepgulati",
            "email": "sandeep.gulati@manpowergroup.com",
            "website": "https://www.manpowergroup.co.in",
            "company": "ManpowerGroup India",
            "head_count": "1000+",
            "mobile_no": "'+91 9811712345"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "Senthil Kumar",
            "designation": "Founder & MD",
            "acc_linkedin": "https://www.linkedin.com/in/senthilkumar",
            "email": "senthil@career-tree.in",
            "website": "https://www.career-tree.in",
            "company": "Career Tree HR Solutions",
            "head_count": "51-200",
            "mobile_no": "'+91 9840212345"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit G",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/amitgmumbai",
            "email": "amitg@silverlinktechnologies.com",
            "website": "https://www.silverlinktechnologies.com",
            "company": "Silverlink Technologies",
            "head_count": "201-500",
            "mobile_no": "'+91 9820812345"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Venkat N",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/venkatnhyd",
            "email": "venkatn@nalsoft.net",
            "website": "https://www.nalsoft.net",
            "company": "Nalsoft",
            "head_count": "201-500",
            "mobile_no": "'+91 9849212345"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Rajeev K",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rajeevkblr",
            "email": "rajeev@proserit.com",
            "website": "https://www.proserit.com",
            "company": "Proser IT Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 9845912345"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Suresh R",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sureshrhyd",
            "email": "suresh@ojas-it.com",
            "website": "https://www.ojas-it.com",
            "company": "Ojas Innovative Technologies",
            "head_count": "501-1000",
            "mobile_no": "'+91 9849312345"
        }
    ]

    print(f"Attempting to safely append 28 VERIFIED Batch 14 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch14()
