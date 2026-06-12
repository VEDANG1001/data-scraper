import sys
from skills.sheets_writer import SheetsWriterSkill

def check_sheet():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    tab_name = "Vedang"
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range=f"{tab_name}!A:Z"
    ).execute()
    
    rows = result.get("values", [])
    if not rows:
        print("No data found in Vedang tab.")
        return
        
    print(f"Total rows in Vedang tab (including header): {len(rows)}")
    print("-" * 50)
    
    for i, row in enumerate(rows):
        if i == 0: continue
        
        person = row[2].strip() if len(row) > 2 else "[Empty]"
        company = row[7].strip() if len(row) > 7 else "[Empty]"
        print(f"Row {i+1}: {person} | {company}")

if __name__ == '__main__':
    check_sheet()
