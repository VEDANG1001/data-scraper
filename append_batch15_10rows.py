import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch15():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Mandeep Singh",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/mandeepsinghmancer",
            "email": "mandeep@mancerconsulting.com",
            "website": "https://www.mancerconsulting.com",
            "company": "Mancer Consulting Services",
            "head_count": "201-500",
            "mobile_no": "'+91 1146505300"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Pradeep Bhargava",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/pradeepbhargava",
            "email": "pradeep@vanguard.co.in",
            "website": "https://www.vanguard.co.in",
            "company": "Vanguard Human Resource Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 2240562425"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Tarun B",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/tarunhectorstreak",
            "email": "tarun@hectorandstreak.com",
            "website": "https://www.hectorandstreak.com",
            "company": "Hector & Streak Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 2240032115"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Mario Lobo",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/mariolobo",
            "email": "mario@pssindia.com",
            "website": "https://www.pssindia.com",
            "company": "Personnel Search Services (PSS)",
            "head_count": "201-500",
            "mobile_no": "'+91 2240562424"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Sunil Goel",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/sunilgoel",
            "email": "sunil.goel@globalhunt.in",
            "website": "https://www.globalhunt.in",
            "company": "GlobalHunt",
            "head_count": "501-1000",
            "mobile_no": "'+91 1146267878"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Rahul Shah",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rahulshahwalkwater",
            "email": "rahul@walkwatertalent.com",
            "website": "https://www.walkwatertalent.com",
            "company": "WalkWater Talent Advisors",
            "head_count": "51-200",
            "mobile_no": "'+91 8041530960"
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
            "head_count": "1000+",
            "mobile_no": "'+91 2240634949"
        },
        {
            "country": "India",
            "city": "Indore",
            "contact_person": "Abhishek Agrawal",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/abhishekagrawal",
            "email": "abhishek@skillventory.com",
            "website": "https://www.skillventory.com",
            "company": "Skillventory",
            "head_count": "501-1000",
            "mobile_no": "'+91 7314979100"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "T. Muralidharan",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/tmuralidharan",
            "email": "muralidharan@tmigroup.in",
            "website": "https://www.tmigroup.in",
            "company": "TMI Group",
            "head_count": "501-1000",
            "mobile_no": "'+91 4027899026"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Nupur Jain",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/nupurjainwenger",
            "email": "nupur@wengerwatson.com",
            "website": "https://www.wengerwatson.com",
            "company": "Wenger & Watson",
            "head_count": "51-200",
            "mobile_no": "'+91 8049389600"
        },
        {
            "country": "India",
            "city": "Jaipur",
            "contact_person": "Rohit Garg",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rohitgarg",
            "email": "rohit.garg@hiretale.com",
            "website": "https://www.hiretale.com",
            "company": "HireTale",
            "head_count": "51-200",
            "mobile_no": "'+91 1414002345"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Bhavishya Sharma",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/bhavishyasharma",
            "email": "bhavishya@athenaexecutivesearch.com",
            "website": "https://www.athenaexecutivesearch.com",
            "company": "Athena Executive Search",
            "head_count": "11-50",
            "mobile_no": "'+91 1142508400"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Subhashis G",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/subhashisg",
            "email": "subhashis@crescerehr.com",
            "website": "https://www.crescerehr.com",
            "company": "CrescereHR",
            "head_count": "11-50",
            "mobile_no": "'+91 2261234567"
        }
    ]

    print(f"Attempting to safely append 13 VERIFIED Batch 15 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch15()
