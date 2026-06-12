"""
generate_aidata_csv.py
Creates AIDATA.csv locally with all the leads for easy copy-pasting.
"""
import csv
import glob
import ast

def get_all_leads():
    all_leads = []
    seen = set()
    
    for filepath in glob.glob("insert_*.py"):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            start_idx = content.find("leads = [")
            if start_idx == -1: continue
                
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
                            except Exception: pass
        except Exception: pass
    return all_leads

def generate_csv():
    leads = get_all_leads()
    headers = ["Country", "City", "Contact Person", "Designation", "Acc LinkedIn", "Email", "Website", "Company", "Head Count", "Mobile No."]
    
    with open("AIDATA.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        
        for record in leads:
            writer.writerow([
                record.get("country", ""),
                record.get("city", ""),
                record.get("contact_person", ""),
                record.get("designation", ""),
                record.get("acc_linkedin", ""),
                record.get("email", ""),
                record.get("website", ""),
                record.get("company", ""),
                record.get("head_count", ""),
                record.get("mobile_no", "") # Exact number string
            ])
            
    print(f"✅ Generated AIDATA.csv with {len(leads)} leads.")

if __name__ == '__main__':
    generate_csv()
