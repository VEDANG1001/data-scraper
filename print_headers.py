import sys
from skills.sheets_writer import SheetsWriterSkill

def print_headers():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A1:Z1"
    ).execute()
    headers = result.get("values", [[]])[0]
    print(f"Vedang tab headers: {headers}")
    
    # Let's also print the last row just to see where the data went
    result2 = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range="Vedang!A99:Z99"
    ).execute()
    last_row = result2.get("values", [[]])[0]
    print(f"Row 99 data: {last_row}")

if __name__ == '__main__':
    print_headers()
