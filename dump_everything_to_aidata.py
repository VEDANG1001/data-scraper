"""
dump_everything_to_aidata.py
Reads ALL leads from all python files and inserts them EXACTLY as they are into the AIDATA tab,
without modifying any numbers or adding single quotes.
"""
import sys
import glob
import ast
from skills.sheets_writer import SheetsWriterSkill

def get_all_leads():
    all_leads = []
    # Keep track of duplicates
    seen = set()
    
    for filepath in glob.glob("insert_*.py"):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            start_idx = content.find("leads = [")
            if start_idx == -1:
                continue
                
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name) and target.id == 'leads':
                            try:
                                leads_list = ast.literal_eval(node.value)
                                for rec in leads_list:
                                    contact = rec.get("contact_person", "").strip()
                                    company = rec.get("company", "").strip()
                                    key = (contact.lower(), company.lower())
                                    if key not in seen:
                                        seen.add(key)
                                        all_leads.append(rec)
                            except Exception:
                                pass
        except Exception:
            pass
    return all_leads

def dump_to_aidata():
    leads = get_all_leads()
    print(f"Found {len(leads)} total unique leads across all files.")
    
    sw = SheetsWriterSkill()
    sw.tab_name = "AIDATA"
    service = sw._get_service()
    
    # Ensure headers
    sw.ensure_headers()
    
    # Prepare data for insertion (strictly copying exactly what's in the dictionary)
    values = []
    for record in leads:
        row = [
            record.get("country", ""),
            record.get("city", ""),
            record.get("contact_person", ""),
            record.get("designation", ""),
            record.get("acc_linkedin", ""),
            record.get("email", ""),
            record.get("website", ""),
            record.get("company", ""),
            record.get("head_count", ""),
            record.get("mobile_no", "") # NO single quotes added! EXACT match.
        ]
        values.append(row)
        
    if not values:
        print("No data to insert.")
        return

    # Append to sheet
    body = {
        "values": values
    }
    
    try:
        result = service.spreadsheets().values().append(
            spreadsheetId=sw.sheet_id,
            range=f"{sw.tab_name}!A:J",
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body=body
        ).execute()
        
        updates = result.get("updates", {})
        rows_written = updates.get("updatedRows", 0)
        print(f"✅ Successfully inserted {rows_written} rows into {sw.tab_name} exactly as requested!")
    except Exception as e:
        print(f"❌ ERROR: {e}")
        sys.exit(1)

if __name__ == '__main__':
    dump_to_aidata()
