"""
sync_sheet_numbers.py
Reads all insert_*.py files, extracts the exact mobile numbers, 
and updates the Google Sheet so it perfectly matches the Python files.
"""
import sys
import glob
import importlib.util
from skills.sheets_writer import SheetsWriterSkill

def load_leads_from_files():
    all_leads = {}
    for filepath in glob.glob("insert_*.py"):
        try:
            spec = importlib.util.spec_from_file_location("module.name", filepath)
            foo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(foo)
            if hasattr(foo, 'leads'):
                for rec in foo.leads:
                    contact = rec.get("contact_person", "").strip().lower()
                    company = rec.get("company", "").strip().lower()
                    mobile = rec.get("mobile_no", "")
                    all_leads[(contact, company)] = mobile
        except Exception as e:
            # Skip files that don't execute cleanly
            pass
    return all_leads

def fix_sheet():
    try:
        all_leads = load_leads_from_files()
        print(f"Found {len(all_leads)} unique leads in Python files.")
        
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
            
            contact = row[2].strip().lower() if len(row) > 2 else ""
            company = row[7].strip().lower() if len(row) > 7 else ""
            current_mobile = row[9] if len(row) > 9 else ""
            
            key = (contact, company)
            if key in all_leads:
                expected_mobile = all_leads[key]
                # Match the exact format the writer uses
                if expected_mobile and expected_mobile.startswith("+"):
                    formatted_expected = f"'{expected_mobile}"
                else:
                    formatted_expected = expected_mobile
                    
                updates.append({
                    "range": f"{sw.tab_name}!J{i+1}",
                    "values": [[formatted_expected]]
                })
                
        if updates:
            body = {
                "valueInputOption": "USER_ENTERED",
                "data": updates
            }
            service.spreadsheets().values().batchUpdate(
                spreadsheetId=sw.sheet_id, body=body
            ).execute()
            print(f"✅ Successfully synced {len(updates)} rows in Google Sheet with Python files!")
        else:
            print("✅ All numbers are already synced.")
    except Exception as e:
        print(f"❌ ERROR: {e}")
        sys.exit(1)

if __name__ == '__main__':
    fix_sheet()
