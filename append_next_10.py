import sys
from skills.sheets_writer import SheetsWriterSkill

def append_next_10():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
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
        {"country": "India", "city": "Rajkot", "contact_person": "Rahul Dhami", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/rahuldhami", "email": "hr@steerway.in", "website": "https://www.steerway.in", "company": "Steerway Business Consultants", "head_count": "11-50", "mobile_no": "'+91 76240 13188"}
    ]
    
    values = []
    for row in rows_to_add:
        values.append([
            row["country"], row["city"], row["contact_person"], row["designation"],
            row["acc_linkedin"], row["email"], row["website"], row["company"],
            row["head_count"], row["mobile_no"]
        ])
        
    print(f"Force appending {len(values)} records to Vedang tab...")
    
    result = service.spreadsheets().values().append(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A:Z",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": values}
    ).execute()
    
    updated_rows = result.get("updates", {}).get("updatedRows", 0)
    print(f"✅ Successfully appended {updated_rows} rows to the sheet!")

if __name__ == '__main__':
    append_next_10()
