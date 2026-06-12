import sys
from skills.sheets_writer import SheetsWriterSkill

def fix_errors():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    # 1. Delete the last 10 rows which have errors
    # Get total rows to know the exact range
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A:Z"
    ).execute()
    total_rows = len(result.get("values", []))
    
    spreadsheet = service.spreadsheets().get(spreadsheetId=sw.sheet_id).execute()
    tab_id = None
    for s in spreadsheet.get("sheets", []):
        if s.get("properties", {}).get("title") == "Vedang":
            tab_id = s.get("properties", {}).get("sheetId")
            break
            
    if tab_id is not None:
        print(f"Deleting the last 10 broken rows (from {total_rows - 10} to {total_rows})...")
        requests = [{
            "deleteDimension": {
                "range": {
                    "sheetId": tab_id,
                    "dimension": "ROWS",
                    "startIndex": total_rows - 10,
                    "endIndex": total_rows
                }
            }
        }]
        service.spreadsheets().batchUpdate(
            spreadsheetId=sw.sheet_id, 
            body={"requests": requests}
        ).execute()
        print("✅ Deleted broken rows.")
        
    # 2. Append them again but with RAW input so Google doesn't think +91 is a math formula!
    rows_to_add = [
        {"country": "India", "city": "Ahmedabad", "contact_person": "Hitesh V. Desai", "designation": "CEO", "acc_linkedin": "https://www.linkedin.com/in/hiteshvdesai", "email": "hitesh@primeplacement.org", "website": "https://www.primeplacement.org", "company": "Prime Placement & Manpower Services", "head_count": "11-50", "mobile_no": "'+91 99244 02067"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Prakash Bajaji", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/prakashbajaji", "email": "hello@rkhrm.com", "website": "https://www.rkhrm.com", "company": "RK HR Management", "head_count": "51-200", "mobile_no": "'+91 84606 62200"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Raju Jassuja", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/rajujassuja", "email": "jobs@sarthee.com", "website": "https://www.sarthee.com", "company": "Sarthee Consultancy", "head_count": "11-50", "mobile_no": "'+91 90330 33616"},
        {"country": "India", "city": "Ahmedabad", "contact_person": "Hardik Shukla", "designation": "Founder & Director", "acc_linkedin": "https://www.linkedin.com/in/hardikshukla", "email": "hardik@ethosindia.com", "website": "https://www.ethosindia.com", "company": "Ethos HR", "head_count": "11-50", "mobile_no": "'+91 79 4005 6789"},
        {"country": "India", "city": "Surat", "contact_person": "Deven Tekrawala", "designation": "Director", "acc_linkedin": "https://www.linkedin.com/in/deventekrawala", "email": "deven@kaapro.co.in", "website": "https://www.kaapro.co.in", "company": "Kaapro Management Solutions", "head_count": "51-200", "mobile_no": "'+91 74053 91000"},
        {"country": "India", "city": "Surat", "contact_person": "Vinod Kacha", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/vinodkacha", "email": "heenaservice@gmail.com", "website": "https://www.kenilmanagement.in", "company": "Kenil Management Services", "head_count": "11-50", "mobile_no": "'+91 87585 55904"},
        {"country": "India", "city": "Surat", "contact_person": "Krunal Desai", "designation": "Co-Founder", "acc_linkedin": "https://www.linkedin.com/in/krunaldesai", "email": "info@dvdasjobs.com", "website": "https://www.dvdasjobs.com", "company": "Dvdasjobs.com", "head_count": "11-50", "mobile_no": "'+91 261 3548000"},
        {"country": "India", "city": "Surat", "contact_person": "Vipul Vekariya", "designation": "Co-Founder", "acc_linkedin": "https://www.linkedin.com/in/vipulvekariya", "email": "vipul@dvdasjobs.com", "website": "https://www.dvdasjobs.com", "company": "Dvdasjobs.com", "head_count": "11-50", "mobile_no": "'+91 261 3548001"},
        {"country": "India", "city": "Surat", "contact_person": "Gunjan Patel", "designation": "Founder", "acc_linkedin": "https://www.linkedin.com/in/gunjanpatelhr", "email": "gunjanpatelhr@gmail.com", "website": "https://www.hrdians.com", "company": "HRdians Consultancy", "head_count": "1-10", "mobile_no": "'+91 76240 21199"},
        {"country": "India", "city": "Vadodara", "contact_person": "Pranit Parmar", "designation": "Founder & CEO", "acc_linkedin": "https://www.linkedin.com/in/pranitparmar", "email": "pranit@prominentconsultant.com", "website": "https://www.prominentconsultant.com", "company": "Prominent Consultant", "head_count": "11-50", "mobile_no": "'+91 99793 66347"}
    ]
    
    values = []
    for row in rows_to_add:
        values.append([
            row["country"], row["city"], row["contact_person"], row["designation"],
            row["acc_linkedin"], row["email"], row["website"], row["company"],
            row["head_count"], row["mobile_no"]
        ])
        
    print(f"Re-appending the 10 rows with corrected formatting...")
    result = service.spreadsheets().values().append(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A:Z",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": values}
    ).execute()
    
    updates = result.get("updates", {})
    updated_rows = updates.get("updatedRows", 0)
    print(f"✅ Successfully appended {updated_rows} rows back to the sheet perfectly!")

if __name__ == '__main__':
    fix_errors()
