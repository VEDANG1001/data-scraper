"""
safe_preview_sync.py
Safely reads insert_*.py files to find mismatched numbers.
"""
import glob
import ast

def preview_changes():
    all_leads = {}
    for filepath in glob.glob("insert_*.py"):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Find the 'leads = [' part and parse it safely
            start_idx = content.find("leads = [")
            if start_idx == -1:
                continue
                
            # Extract the list string - this is a bit hacky but works for our standard files
            # Find the next ']' that closes the list. 
            # Better: use ast.parse
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name) and target.id == 'leads':
                            try:
                                leads_list = ast.literal_eval(node.value)
                                for rec in leads_list:
                                    contact = rec.get("contact_person", "").strip().lower()
                                    company = rec.get("company", "").strip().lower()
                                    mobile = rec.get("mobile_no", "")
                                    all_leads[(contact, company)] = mobile
                            except Exception:
                                pass
        except Exception as e:
            pass
            
    from skills.sheets_writer import SheetsWriterSkill
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range=f"{sw.tab_name}!A:J"
    ).execute()
    rows = result.get("values", [])
    
    print("\n--- EXACT CHANGES THAT WILL BE MADE ---\n")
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
            formatted_expected = f"'{expected_mobile}" if expected_mobile.startswith("+") else expected_mobile
            
            if current_mobile != formatted_expected:
                print(f"Row {i+1}: {contact_raw} ({company_raw})")
                print(f"  Current Sheet : {current_mobile}")
                print(f"  Will Change To: {formatted_expected}\n")
                changes_found += 1
                
    print(f"Total rows to be updated: {changes_found}")

if __name__ == '__main__':
    preview_changes()
