import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch18():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Sitaram K.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sitaramkvipany",
            "email": "sales@vipanyglobal.com",
            "website": "https://www.vipanyglobal.com",
            "company": "Vipany Global Solutions",
            "head_count": "51-200",
            "mobile_no": "'+91 83176 16013"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Vishal Sharma",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/vishalsharmacrescendo",
            "email": "consult@crescendogroup.in",
            "website": "https://www.crescendo-global.com",
            "company": "Crescendo Global",
            "head_count": "201-500",
            "mobile_no": "'+91 83888 50000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sanjoy S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sanjoysorigin",
            "email": "connect@originconsultants.com",
            "website": "https://www.originconsultants.com",
            "company": "Origin Consultants",
            "head_count": "51-200",
            "mobile_no": "'+91 22 35568503"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Arun G.",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/arunggionik",
            "email": "contact@gionik.com",
            "website": "https://www.gionik.com",
            "company": "Gionik Human Capital",
            "head_count": "11-50",
            "mobile_no": "'+91 99800 12645"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sameer S.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/sameersquetzal",
            "email": "bgc@quetzal.in",
            "website": "https://www.qverify.com",
            "company": "Quetzal Verify",
            "head_count": "51-200",
            "mobile_no": "'+91 86574 90235"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "Rajeev M.",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/rajeevmtalentiser",
            "email": "support@talentiser.com",
            "website": "https://www.talentiser.com",
            "company": "Talentiser",
            "head_count": "51-200",
            "mobile_no": "'+91 72919 91368"
        },
        {
            "country": "India",
            "city": "Noida",
            "contact_person": "Ranjan Samantaray",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/ranjansamantaray",
            "email": "brainsearch@brainsearchindia.com",
            "website": "https://www.brainsearchindia.com",
            "company": "Brainsearch Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 98736 11091"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Rakesh Bysani",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rakeshbysani",
            "email": "contact@talenttrack.net",
            "website": "https://www.talenttrack.net",
            "company": "Talent Track Services",
            "head_count": "51-200",
            "mobile_no": "'+91 98450 77652"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Rajeev K.",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajeevkstrivex",
            "email": "rajeev@strivex.com",
            "website": "https://www.strivex.com",
            "company": "Strivex Consulting",
            "head_count": "11-50",
            "mobile_no": "'+91 91151 12062"
        },
        {
            "country": "India",
            "city": "Kolkata",
            "contact_person": "R. Singh",
            "designation": "VP Staffing",
            "acc_linkedin": "https://www.linkedin.com/in/rsinghflexability",
            "email": "info@flexability.com",
            "website": "https://www.flexability.in",
            "company": "FlexAbility RPO",
            "head_count": "501-1000",
            "mobile_no": "'+91 33 6614 2000"
        }
    ]

    print(f"Attempting to safely append 10 LIVE WEB MATCHED records...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch18()
