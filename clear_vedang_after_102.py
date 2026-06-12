"""
clear_vedang_after_102.py
Clears all data in the Google Sheet tab 'Vedang' starting from row 103 downwards.
"""
import sys
from skills.sheets_writer import SheetsWriterSkill

def clear_rows():
    try:
        sw = SheetsWriterSkill()
        service = sw._get_service()
        
        # We explicitly target the 'Vedang' tab, overriding any .env settings
        range_to_clear = "Vedang!A103:Z1000"
        
        service.spreadsheets().values().clear(
            spreadsheetId=sw.sheet_id,
            range=range_to_clear
        ).execute()
        
        print(f"✅ Successfully cleared all data in the 'Vedang' tab from row 103 onwards!")
    except Exception as e:
        print(f"❌ ERROR: {e}")
        sys.exit(1)

if __name__ == '__main__':
    clear_rows()
