"""
check_and_clean_sheet.py
Read the current sheet, show all rows, detect and remove duplicates.
"""
import sys
from config import Config
from skills.sheets_writer import SheetsWriterSkill

sw = SheetsWriterSkill()
service = sw._get_service()
sheet_id = Config.GOOGLE_SHEET_ID
tab = Config.SHEET_TAB_NAME

print("=" * 65)
print(f"  READING '{tab}' TAB — CURRENT DATA")
print("=" * 65)

result = (
    service.spreadsheets()
    .values()
    .get(spreadsheetId=sheet_id, range=f"{tab}!A:J")
    .execute()
)
all_rows = result.get("values", [])
print(f"  Total rows (incl. header): {len(all_rows)}")

if not all_rows:
    print("  Sheet is empty.")
    sys.exit(0)

headers = all_rows[0]
data_rows = all_rows[1:]
print(f"  Data rows: {len(data_rows)}")
print()

# Show all rows
for i, row in enumerate(data_rows, 2):  # row 2 onwards (1=header)
    # Pad row to 10 cols
    row_padded = row + [""] * (10 - len(row))
    name    = row_padded[2]   # Contact Person
    company = row_padded[7]   # Company
    email   = row_padded[5]   # Email
    print(f"  Row {i:>2}: {name:<25} | {company:<35} | {email}")

# Detect duplicates by (Contact Person + Company)
print()
print("─" * 65)
print("  DUPLICATE DETECTION (by Contact Person + Company)")
print("─" * 65)

seen = {}
duplicate_row_indices = []  # 0-indexed in data_rows

for idx, row in enumerate(data_rows):
    row_padded = row + [""] * (10 - len(row))
    key = (row_padded[2].strip().lower(), row_padded[7].strip().lower())
    if key in seen:
        print(f"  DUPLICATE found: Row {idx+2} — '{row_padded[2]}' @ '{row_padded[7]}'")
        print(f"    First seen at : Row {seen[key]+2}")
        duplicate_row_indices.append(idx)
    else:
        seen[key] = idx

if not duplicate_row_indices:
    print("  No duplicates found.")
    sys.exit(0)

print(f"\n  Found {len(duplicate_row_indices)} duplicate row(s) to remove.")

# Get sheetId integer for batchUpdate
spreadsheet = service.spreadsheets().get(spreadsheetId=sheet_id).execute()
sheet_id_int = None
for s in spreadsheet.get("sheets", []):
    if s["properties"]["title"] == tab:
        sheet_id_int = s["properties"]["sheetId"]
        break

if sheet_id_int is None:
    print("  ERROR: Could not find sheet tab ID.")
    sys.exit(1)

# Delete duplicates from bottom up (to preserve row indices)
requests = []
for idx in sorted(duplicate_row_indices, reverse=True):
    actual_row = idx + 1  # +1 for header row (0-indexed sheet rows)
    requests.append({
        "deleteDimension": {
            "range": {
                "sheetId": sheet_id_int,
                "dimension": "ROWS",
                "startIndex": actual_row,
                "endIndex": actual_row + 1,
            }
        }
    })

service.spreadsheets().batchUpdate(
    spreadsheetId=sheet_id, body={"requests": requests}
).execute()

print(f"  Removed {len(requests)} duplicate row(s). Sheet is now clean.")
print()
print("=" * 65)
print("  Done! Your sheet now has only unique leads.")
print("=" * 65)
