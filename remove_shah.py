import sys
from skills.sheets_writer import SheetsWriterSkill

def remove_specific_names():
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
        
    names_to_remove = ["leena shah", "vishal shah"]
    rows_to_delete = []
    
    for i, row in enumerate(rows):
        if i == 0: continue
        
        contact = row[2].strip().lower() if len(row) > 2 else ""
        if contact in names_to_remove:
            rows_to_delete.append(i) # 0-indexed row number
            print(f"Found target to remove at row {i+1}: {row[2]} from {row[7] if len(row) > 7 else 'Unknown'}")
            
    if not rows_to_delete:
        print("✅ Could not find Leena Shah or Vishal Shah in the sheet.")
        return
        
    print(f"Deleting {len(rows_to_delete)} rows...")
    
    # Get sheetId
    spreadsheet = service.spreadsheets().get(spreadsheetId=sw.sheet_id).execute()
    sheets = spreadsheet.get("sheets", [])
    tab_id = None
    for s in sheets:
        if s.get("properties", {}).get("title") == tab_name:
            tab_id = s.get("properties", {}).get("sheetId")
            break
            
    if tab_id is not None:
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
        print(f"✅ Successfully deleted {len(rows_to_delete)} target rows from the sheet.")
    else:
        print("❌ Could not find sheetId for Vedang tab.")

if __name__ == '__main__':
    remove_specific_names()
