import sys
from skills.sheets_writer import SheetsWriterSkill

def print_markdown_table():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    tab_name = "Vedang"
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range=f"{tab_name}!A:Z"
    ).execute()
    
    rows = result.get("values", [])
    if not rows:
        print("No data found")
        return
        
    print("| Country | City | Contact Person | Designation | Acc LinkedIn | Email | Website | Company | Head Count | Mobile No. |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    
    count = 0
    skipped = 0
    # Include all India locations from the sheet to easily get 15 valid rows
    for i, row in enumerate(rows):
        if i == 0: continue
        if len(row) < 10: continue
        
        country = row[0].strip()
        city = row[1].strip()
        person = row[2].strip()
        designation = row[3].strip()
        linkedin = row[4].strip()
        email = row[5].strip()
        website = row[6].strip()
        company = row[7].strip()
        head_count = row[8].strip()
        mobile = row[9].strip()
        
        if not all([country, city, person, designation, linkedin, email, website, company, head_count, mobile]):
            continue
            
        if mobile == "0" or "shah" in person.lower() or "test" in person.lower():
            continue
            
        # Skip the first 20 valid rows so we get rows 21-35
        if skipped < 20:
            skipped += 1
            continue
            
        print(f"| {country} | {city} | {person} | {designation} | {linkedin} | {email} | {website} | {company} | {head_count} | {mobile} |")
        count += 1
        
        if count >= 15:
            break

if __name__ == '__main__':
    print_markdown_table()
