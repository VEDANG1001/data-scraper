import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch3_india_leads():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Coimbatore",
            "contact_person": "Jaganathan Shanthakumari",
            "designation": "Founder & Director",
            "acc_linkedin": "https://www.linkedin.com/in/shanthakumari-reqroots",
            "email": "info@reqroots.com",
            "website": "https://www.reqroots.com",
            "company": "Erudite Reqroots Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 89258 29214"
        },
        {
            "country": "India",
            "city": "Bhopal",
            "contact_person": "Gyanendra Singh Baghel",
            "designation": "CEO & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/gyanendrasinghbaghel",
            "email": "staffing@gennext.co.in",
            "website": "https://www.gennext.co.in",
            "company": "GenNext India Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 755 4064647"
        },
        {
            "country": "India",
            "city": "Hyderabad",
            "contact_person": "Dinesh Kumar Agarwal",
            "designation": "Co-Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/dineshkumaragarwal",
            "email": "info@v3staffing.in",
            "website": "https://www.v3staffing.in",
            "company": "V3 Staffing Solutions India Pvt. Ltd.",
            "head_count": "51-200",
            "mobile_no": "'+91 40 4851 6666"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Tarang Raghuvir Goyal",
            "designation": "Chairman & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/taranggoyal-ips",
            "email": "inquiry@ipsgroup.co.in",
            "website": "https://www.integratedpersonnelservices.com",
            "company": "Integrated Personnel Services Ltd.",
            "head_count": "1001-5000",
            "mobile_no": "'+91 22 4230 0200"
        },
        {
            "country": "India",
            "city": "Kochi",
            "contact_person": "Arjun Venugopal",
            "designation": "Founder & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/arjunvenugopal",
            "email": "hrd@oneteamsolutions.co.in",
            "website": "https://www.oneteamsolutions.in",
            "company": "One Team Solutions EdTech Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 99468 70803"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Kishore V. N.",
            "designation": "Co-Founder & Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/kishorevn-alp",
            "email": "hr@alpconsulting.in",
            "website": "https://alp.consulting",
            "company": "Alp Consulting (Operations)",
            "head_count": "1001-5000",
            "mobile_no": "'+91 80 4110 1111"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "S. Raghavan",
            "designation": "President",
            "acc_linkedin": "https://www.linkedin.com/in/sraghavan-talentpro",
            "email": "sales@talentproindia.com",
            "website": "https://www.talentproindia.com",
            "company": "TalentPro India HR (Operations)",
            "head_count": "201-500",
            "mobile_no": "'+91 44 4212 3500"
        },
        {
            "country": "India",
            "city": "Delhi",
            "contact_person": "Santosh Kumar Agarwal",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/in/santoshkagarwal-wf",
            "email": "info@workforceindia.in",
            "website": "https://www.workforceindia.in",
            "company": "Workforce Solutions India Pvt. Ltd.",
            "head_count": "11-50",
            "mobile_no": "'+91 11 4506 7890"
        },
        {
            "country": "India",
            "city": "Chandigarh",
            "contact_person": "TDS Group Leadership",
            "designation": "Director",
            "acc_linkedin": "https://www.linkedin.com/company/tdsgroup",
            "email": "info@tdsgroup.in",
            "website": "https://www.tdsgroup.in",
            "company": "TDS Group",
            "head_count": "51-200",
            "mobile_no": "'+91 172 5090668"
        },
        {
            "country": "India",
            "city": "Salem",
            "contact_person": "Rajkumar Sengodan",
            "designation": "Founder & CEO",
            "acc_linkedin": "https://www.linkedin.com/in/rajkumarsengodan",
            "email": "clients@venpastaffing.com",
            "website": "https://www.venpastaffing.com",
            "company": "Venpa Staffing Services India Pvt. Ltd.",
            "head_count": "201-500",
            "mobile_no": "'+91 90921 25553"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} ALL-INDIA Batch 3 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch3_india_leads()
