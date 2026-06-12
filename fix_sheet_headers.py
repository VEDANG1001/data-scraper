"""
fix_sheet_headers.py — Overwrites row 1 of 'LinkedIn Leads' with correct headers.
"""
import sys
from config import Config
from skills.sheets_writer import SheetsWriterSkill

sw = SheetsWriterSkill()
service = sw._get_service()

correct_headers = Config.SHEET_HEADERS
tab = Config.SHEET_TAB_NAME
sheet_id = Config.GOOGLE_SHEET_ID

print(f"Overwriting headers in '{tab}'...")
print(f"  New headers: {correct_headers}")

body = {"values": [correct_headers]}
service.spreadsheets().values().update(
    spreadsheetId=sheet_id,
    range=f"{tab}!A1:J1",
    valueInputOption="RAW",
    body=body,
).execute()

print("  Done! Headers fixed.")

# Verify
result = (
    service.spreadsheets()
    .values()
    .get(spreadsheetId=sheet_id, range=f"{tab}!A1:J1")
    .execute()
)
found = result.get("values", [[]])[0]
print(f"  Verified: {found}")
print("OK" if found == correct_headers else "MISMATCH!")
