import sys
from skills.sheets_writer import SheetsWriterSkill

def list_tabs():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    
    spreadsheet = service.spreadsheets().get(spreadsheetId=sw.sheet_id).execute()
    sheets = spreadsheet.get("sheets", [])
    
    print("Tabs in the Spreadsheet:")
    for s in sheets:
        props = s.get("properties", {})
        title = props.get("title")
        sheet_id = props.get("sheetId")
        print(f" - Title: '{title}', ID (gid): {sheet_id}")

if __name__ == '__main__':
    list_tabs()
