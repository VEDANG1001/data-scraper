"""
clear_sheet_formatting.py
Clears background color and bold text formatting on the target Google Sheet tab.
"""
import sys
from config import Config
from skills.sheets_writer import SheetsWriterSkill

def clear_formatting():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    sheet_id = Config.GOOGLE_SHEET_ID
    tab = Config.SHEET_TAB_NAME

    # Fetch spreadsheet to get the numeric sheetId for the tab
    spreadsheet = service.spreadsheets().get(spreadsheetId=sheet_id).execute()
    sheet_id_int = None
    for s in spreadsheet.get("sheets", []):
        if s["properties"]["title"] == tab:
            sheet_id_int = s["properties"]["sheetId"]
            break

    if sheet_id_int is None:
        print(f"Error: Tab '{tab}' not found in the spreadsheet.")
        sys.exit(1)

    print(f"Clearing formatting (background color & bold text) on tab '{tab}'...")

    # batchUpdate request to clear formatting
    requests = [
        {
            "repeatCell": {
                "range": {
                    "sheetId": sheet_id_int,
                    # We can leave out startIndex/endIndex to apply to the whole sheet
                },
                "cell": {
                    "userEnteredFormat": {
                        "backgroundColor": {
                            "red": 1.0,
                            "green": 1.0,
                            "blue": 1.0
                        },
                        "textFormat": {
                            "bold": False
                        }
                    }
                },
                "fields": "userEnteredFormat(backgroundColor,textFormat.bold)"
            }
        }
    ]

    service.spreadsheets().batchUpdate(
        spreadsheetId=sheet_id, 
        body={"requests": requests}
    ).execute()

    print("✅ Formatting cleared successfully! The sheet is now normal.")

if __name__ == "__main__":
    clear_formatting()
