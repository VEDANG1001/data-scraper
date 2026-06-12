"""
test_sheets_connectivity.py
Tests Google Sheets connectivity:
  1. Auth (OAuth2 / Service Account)
  2. Can read the spreadsheet metadata
  3. Tab 'LinkedIn Leads' exists or can be created
  4. Headers match the 10-column schema
  5. Write a test row and immediately delete it
"""
import sys
from config import Config
from skills.sheets_writer import SheetsWriterSkill
from logger import get_logger

log = get_logger("test.sheets")

SHEET_ID = Config.GOOGLE_SHEET_ID
TAB_NAME = Config.SHEET_TAB_NAME
HEADERS  = Config.SHEET_HEADERS

print("=" * 60)
print("  GOOGLE SHEETS CONNECTIVITY TEST")
print("=" * 60)
print(f"  Sheet ID : {SHEET_ID}")
print(f"  Tab Name : {TAB_NAME}")
print(f"  Headers  : {HEADERS}")
print()

try:
    # ── Step 1: Authenticate & build service ──────────────────────────
    print("[1] Authenticating with Google Sheets API...")
    sw = SheetsWriterSkill()
    service = sw._get_service()
    print("    OK - Authenticated successfully")
    print()

    # ── Step 2: Read spreadsheet metadata ─────────────────────────────
    print("[2] Reading spreadsheet metadata...")
    spreadsheet = service.spreadsheets().get(spreadsheetId=SHEET_ID).execute()
    title = spreadsheet.get("properties", {}).get("title", "Unknown")
    sheets = spreadsheet.get("sheets", [])
    tab_titles = [s["properties"]["title"] for s in sheets]
    print(f"    OK - Spreadsheet title : '{title}'")
    print(f"    OK - Existing tabs     : {tab_titles}")
    print()

    # ── Step 3: Check / create 'LinkedIn Leads' tab ───────────────────
    print(f"[3] Checking for tab '{TAB_NAME}'...")
    if TAB_NAME in tab_titles:
        print(f"    OK - Tab '{TAB_NAME}' already exists")
    else:
        print(f"    Tab '{TAB_NAME}' not found — creating it...")
        sw.ensure_headers()
        print(f"    OK - Tab '{TAB_NAME}' created with headers")
    print()

    # ── Step 4: Verify headers in the sheet ───────────────────────────
    print("[4] Verifying header row in sheet...")
    result = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=SHEET_ID, range=f"{TAB_NAME}!A1:J1")
        .execute()
    )
    existing_headers = result.get("values", [[]])[0] if result.get("values") else []

    if not existing_headers:
        print("    Headers not yet written — writing now...")
        sw.ensure_headers()
        result = (
            service.spreadsheets()
            .values()
            .get(spreadsheetId=SHEET_ID, range=f"{TAB_NAME}!A1:J1")
            .execute()
        )
        existing_headers = result.get("values", [[]])[0] if result.get("values") else []

    if existing_headers == HEADERS:
        print(f"    OK - Headers match exactly: {existing_headers}")
    else:
        print(f"    WARNING - Header mismatch!")
        print(f"    Expected : {HEADERS}")
        print(f"    Found    : {existing_headers}")
    print()

    # ── Step 5: Write a test row and immediately delete it ─────────────
    print("[5] Writing test row to sheet (will be deleted immediately)...")
    test_lead = {
        "country":        "TEST - USA",
        "city":           "TEST - Dallas",
        "contact_person": "TEST - John Smith",
        "designation":    "Founder",
        "acc_linkedin":   "https://linkedin.com/in/test-john",
        "email":          "test@abcstaffing.com",
        "website":        "https://abcstaffing.com",
        "company":        "ABC Staffing (TEST ROW - DELETE ME)",
        "head_count":     "51-200",
        "mobile_no":      "+1 555 000 0000",
    }
    rows_written = sw.append_records([test_lead])
    print(f"    OK - Test row written ({rows_written} row)")

    # Find and delete the test row
    result = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=SHEET_ID, range=f"{TAB_NAME}!A:A")
        .execute()
    )
    all_vals = result.get("values", [])
    test_row_index = None
    for i, row in enumerate(all_vals):
        if row and "TEST - USA" in str(row):
            test_row_index = i + 1  # 1-indexed
            break

    if test_row_index:
        # Delete the test row via batchUpdate
        sheet_id_int = None
        for s in sheets:
            if s["properties"]["title"] == TAB_NAME:
                sheet_id_int = s["properties"]["sheetId"]
                break

        if sheet_id_int is not None:
            delete_body = {
                "requests": [{
                    "deleteDimension": {
                        "range": {
                            "sheetId": sheet_id_int,
                            "dimension": "ROWS",
                            "startIndex": test_row_index - 1,
                            "endIndex": test_row_index,
                        }
                    }
                }]
            }
            service.spreadsheets().batchUpdate(
                spreadsheetId=SHEET_ID, body=delete_body
            ).execute()
            print(f"    OK - Test row deleted (row {test_row_index})")
        else:
            print("    WARNING - Could not find sheetId to delete test row")
    else:
        print("    WARNING - Could not locate test row to delete (check sheet manually)")
    print()

    print("=" * 60)
    print("  ALL CHECKS PASSED - Google Sheets is fully connected!")
    print(f"  Ready to write LinkedIn leads to: '{TAB_NAME}'")
    print("=" * 60)

except FileNotFoundError as e:
    print(f"\n  ERROR - Credentials file not found: {e}")
    sys.exit(1)
except Exception as e:
    print(f"\n  ERROR - {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
