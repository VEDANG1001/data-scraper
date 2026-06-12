import sys
from skills.sheets_writer import SheetsWriterSkill

def fix_numbers():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    # Fetch rows to see what they look like
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A:Z",
        valueRenderOption="FORMATTED_VALUE"
    ).execute()
    
    rows = result.get("values", [])
    print(f"Total rows: {len(rows)}")
    
    for i, row in enumerate(rows[-10:]):
        mob = row[9] if len(row) > 9 else "[EMPTY]"
        print(f"Row {len(rows) - 10 + i + 1} Mobile: {mob}")

if __name__ == '__main__':
    fix_numbers()
