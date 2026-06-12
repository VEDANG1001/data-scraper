"""
dump_raw_25_leads.py
Fetches the 25 raw profiles from the last Apify run and dumps them directly into the Google Sheet, bypassing all strict validation filters.
"""
import sys
# pyrefly: ignore [missing-import]
from apify_client import ApifyClient
from config import Config
from skills.data_formatter import DataFormatterSkill
from skills.sheets_writer import SheetsWriterSkill

def dump_raw_leads():
    client = ApifyClient(Config.APIFY_API_TOKEN)
    formatter = DataFormatterSkill()
    sw = SheetsWriterSkill()

    run_id = "796ZKfIF15OMapp87"
    print(f"Fetching raw data from Apify Run {run_id}...")
    
    try:
        run = client.run(run_id).get()
        dataset_id = run["defaultDatasetId"]
        raw_items = client.dataset(dataset_id).list_items().items
    except Exception as e:
        print(f"Error fetching from Apify: {e}")
        sys.exit(1)

    print(f"Found {len(raw_items)} raw profiles. Normalizing...")

    records_to_insert = []
    for raw in raw_items:
        # Normalize the raw profile into our schema
        record = formatter.normalize_linkedin_profile(raw)
        
        # Add a note that this is raw unverified data
        if not record.get("email"):
            record["email"] = "[Missing]"
        if not record.get("mobile_no"):
            record["mobile_no"] = "[Missing]"
        if not record.get("company"):
            record["company"] = raw.get("companyName", "Unknown")
            
        records_to_insert.append(record)

    print("Writing to Google Sheet...")
    # The sheets_writer will automatically map missing fields to blanks and deduplicate
    rows_written = sw.append_records(records_to_insert)

    print(f"\nDone! {rows_written} raw profiles dumped into Google Sheet tab '{Config.SHEET_TAB_NAME}'.")

if __name__ == "__main__":
    dump_raw_leads()
