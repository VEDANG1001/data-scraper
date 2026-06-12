"""
preview_sync_changes.py
Previews the changes that will be made to the Google Sheet.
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
        except Exception:
            pass
    return all_leads

def preview_changes():
    try:
        all_leads = load_leads_from_files()
        sw = SheetsWriterSkill()
        service = sw._get_service()
        
        result = service.spreadsheets().values().get(
            spreadsheetId=sw.sheet_id,
            range=f"{sw.tab_name}!A:J"
        ).execute()
        rows = result.get("values", [])
        
        print("\n--- PREVIEW OF SHEET CHANGES ---\n")
        changes_found = 0
        for i, row in enumerate(rows):
            if i == 0: continue
            
            contact_raw = row[2] if len(row) > 2 else ""
            company_raw = row[7] if len(row) > 7 else ""
            current_mobile = row[9] if len(row) > 9 else ""
            
            contact = contact_raw.strip().lower()
            company = company_raw.strip().lower()
            
            key = (contact, company)
            if key in all_leads:
                expected_mobile = all_leads[key]
                # Format exactly how SheetsWriter handles it for display
                formatted_expected = f"'{expected_mobile}" if expected_mobile.startswith("+") else expected_mobile
                
                if current_mobile != formatted_expected:
                    print(f"Row {i+1}: {contact_raw} ({company_raw})")
                    print(f"  Current Sheet: {current_mobile}")
                    print(f"  Will Change To: {formatted_expected}\n")
                    changes_found += 1
                    
        print(f"Total rows to be updated: {changes_found}")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == '__main__':
    preview_changes()
