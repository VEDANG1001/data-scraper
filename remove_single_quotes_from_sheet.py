"""
remove_single_quotes_from_sheet.py
Removes the leading single quote from mobile numbers in the Google Sheet 
so they match the Python files perfectly.
"""
import sys
from skills.sheets_writer import SheetsWriterSkill

def fix_sheet_quotes():
    try:
        sw = SheetsWriterSkill()
        service = sw._get_service()
        
        result = service.spreadsheets().values().get(
            spreadsheetId=sw.sheet_id,
            range=f"{sw.tab_name}!A:J"
        ).execute()
        rows = result.get("values", [])
        
        updates = []
        for i, row in enumerate(rows):
            if i == 0: continue # Skip header
            
            current_mobile = row[9] if len(row) > 9 else ""
            
            # If the mobile number in the sheet starts with a single quote, remove it
            if current_mobile.startswith("'"):
                fixed_mobile = current_mobile[1:] # Remove the leading quote
                
                updates.append({
                    "range": f"{sw.tab_name}!J{i+1}",
                    "values": [[fixed_mobile]]
                })
                
        if updates:
            body = {
                "valueInputOption": "USER_ENTERED",
                "data": updates
            }
            service.spreadsheets().values().batchUpdate(
                spreadsheetId=sw.sheet_id, body=body
            ).execute()
            print(f"✅ Successfully removed single quotes from {len(updates)} rows in Google Sheet!")
        else:
            print("✅ All numbers are already perfectly synced without single quotes.")
    except Exception as e:
        print(f"❌ ERROR: {e}")
        sys.exit(1)

if __name__ == '__main__':
    fix_sheet_quotes()
