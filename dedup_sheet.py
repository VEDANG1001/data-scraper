import sys
from skills.sheets_writer import SheetsWriterSkill

def deduplicate_sheet():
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
        
    seen = set()
    rows_to_delete = []
    
    # We want to identify duplicates based on Contact Person and Company
    for i, row in enumerate(rows):
        if i == 0: continue # Skip header
        
        # Extract Contact Person (index 2) and Company (index 7) safely
        contact = row[2].strip().lower() if len(row) > 2 else ""
        company = row[7].strip().lower() if len(row) > 7 else ""
        
        # If it's empty, we skip deduplicating it or we consider it unique?
        if not contact and not company:
            continue
            
        key = (contact, company)
        
        if key in seen:
            rows_to_delete.append(i) # 0-indexed row number
            print(f"Duplicate found at row {i+1}: {contact} | {company}")
        else:
            seen.add(key)
            
    if not rows_to_delete:
        print("✅ No duplicates found in the sheet. Data is clean!")
        return
        
    print(f"Found {len(rows_to_delete)} duplicate rows. Deleting them...")
    
    # Get sheetId for the Vedang tab
    spreadsheet = service.spreadsheets().get(spreadsheetId=sw.sheet_id).execute()
    sheets = spreadsheet.get("sheets", [])
    tab_id = None
    for s in sheets:
        if s.get("properties", {}).get("title") == tab_name:
            tab_id = s.get("properties", {}).get("sheetId")
            break
            
    if tab_id is not None:
        # Sort descending so we delete from bottom to top (prevents index shifting)
        rows_to_delete.sort(reverse=True)
        requests = []
        for r_index in rows_to_delete:
            requests.append({
                "deleteDimension": {
                    "range": {
                        "sheetId": tab_id,
                        "dimension": "ROWS",
                        "startIndex": r_index,
                        "endIndex": r_index + 1
                    }
                }
            })
            
        service.spreadsheets().batchUpdate(
            spreadsheetId=sw.sheet_id, 
            body={"requests": requests}
        ).execute()
        print(f"✅ Successfully deleted {len(rows_to_delete)} duplicate rows from the sheet.")
    else:
        print("❌ Could not find sheetId for Vedang tab to delete rows.")

if __name__ == '__main__':
    deduplicate_sheet()
