import sys
from skills.sheets_writer import SheetsWriterSkill

def append_15_rows():
    sw = SheetsWriterSkill()
    
    rows_to_add = [
        {"country": "India", "city": "Vadodara", "contact_person": "Adarsh Patel", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/adarshpatel", "email": "contact@arthjobconsultancy.com", "website": "https://www.arthjobconsultancy.com", "company": "Arth Job Consultancy", "head_count": "1-10", "mobile_no": "'+91 94264 09590"},
        {"country": "India", "city": "Rajkot", "contact_person": "Hitesh Jairambhai Desai", "designation": "CEO", "acc_linkedin": "https://www.linkedin.com/in/hiteshjdesai", "email": "personal.rojgari@gmail.com", "website": "https://www.rojgariplacements.com", "company": "Rojgari Placements", "head_count": "51-200", "mobile_no": "'+91 72010 80009"},
        {"country": "India", "city": "Rajkot", "contact_person": "Jitendra Solanki", "designation": "CEO", "acc_linkedin": "https://www.linkedin.com/in/jitendrasolanki", "email": "info@ruhiconsultant.com", "website": "https://www.ruhiconsultant.com", "company": "Ruhi Consultant", "head_count": "1-10", "mobile_no": "'+91 98247 38310"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Dr. Mohammed Bawaji", "designation": "Founder & MD", "acc_linkedin": "https://www.linkedin.com/in/drmohammedbawaji", "email": "info@cphrservices.in", "website": "https://www.cphrservices.in", "company": "CPHR Services", "head_count": "51-200", "mobile_no": "'+91 96735 60445"},
        {"country": "India", "city": "Gandhinagar", "contact_person": "Snehal Patel", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/snehalpatel", "email": "hr@avyukttalentsolution.in", "website": "https://www.avyukttalentsolution.in", "company": "Avyukt Talent Solution", "head_count": "1-10", "mobile_no": "'+91 94280 12345"},
        {"country": "India", "city": "Bhavnagar", "contact_person": "Ravigiri M. Goswami", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/ravigirigoswami", "email": "hr@ravistar.com", "website": "https://www.ravistar.com", "company": "Ravistar Placement Agency", "head_count": "11-50", "mobile_no": "'+91 75672 72108"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Vipul M. Mali", "designation": "Founder & Business Head", "acc_linkedin": "https://www.linkedin.com/in/vipulmali", "email": "bd@postaresume.co.in", "website": "https://www.postaresume.co.in", "company": "POST A RESUME HR Consultancy", "head_count": "11-50", "mobile_no": "'+91 84697 47821"},
        {"country": "India", "city": "Gandhinagar", "contact_person": "Dr. B.D. Gupta", "designation": "Founder & MD", "acc_linkedin": "https://www.linkedin.com/in/drbdgupta", "email": "corporate@bhakticonsultants.com", "website": "https://www.bhakticonsultants.com", "company": "Bhakti Management Services", "head_count": "11-50", "mobile_no": "'+91 99090 08402"},
        {"country": "India", "city": "Gandhinagar", "contact_person": "Pooja Bhanushali", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/poojabhanushali", "email": "pooja@prodigyplacement.in", "website": "https://www.prodigyplacement.in", "company": "Prodigy Placement LLP", "head_count": "11-50", "mobile_no": "'+91 93166 48254"},
        {"country": "India", "city": "Rajkot", "contact_person": "Rahul Dhami", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/rahuldhami", "email": "hr@steerway.in", "website": "https://www.steerway.in", "company": "Steerway Business Consultants", "head_count": "11-50", "mobile_no": "'+91 76240 13188"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Neeraj Tiwari", "designation": "CEO", "acc_linkedin": "https://www.linkedin.com/in/neerajtiwari", "email": "enquiry@capaciteglobal.com", "website": "https://www.capaciteglobal.com", "company": "Capacite Global Services Pvt. Ltd.", "head_count": "51-200", "mobile_no": "1800-121-3320"},
        {"country": "India", "city": "Vadodara", "contact_person": "G. Prasad", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/gprasad-shreesai", "email": "info@shreesaiplacement.com", "website": "https://www.shreesaiplacement.com", "company": "Shree Sai Placement", "head_count": "11-50", "mobile_no": "'+91 81406 23623"},
        {"country": "India", "city": "Surat", "contact_person": "Abhishek Chandrakant Padwal", "designation": "Director", "acc_linkedin": "https://www.linkedin.com/in/abhishekpadwal", "email": "abhishek.p@careerchoicesolution.com", "website": "https://www.careerchoicesolution.com", "company": "Career Choice Solution", "head_count": "51-200", "mobile_no": "'+91 97689 91515"},
        {"country": "India", "city": "Gandhinagar", "contact_person": "Anish D. Bodawala", "designation": "Founder & Principal Consultant", "acc_linkedin": "https://www.linkedin.com/in/anishbodawala", "email": "globohr@gmail.com", "website": "https://www.globohr.in", "company": "GLOBO HR SOLUTIONS", "head_count": "1-10", "mobile_no": "'+91 99254 91444"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Hitesh Waghela", "designation": "Founder & MD", "acc_linkedin": "https://www.linkedin.com/in/hiteshwaghela", "email": "info@waghelaplacement.com", "website": "https://www.waghelaplacement.com", "company": "Waghela World Wide Connection", "head_count": "11-50", "mobile_no": "'+919328490700"}
    ]
    
    print(f"Attempting to safely append {len(rows_to_add)} records to the Vedang tab with deduplication active...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_15_rows()
