import sys
import time
from typing import Dict, Any, List
from config import Config
from logger import get_logger
from skills.sheets_writer import SheetsWriterSkill
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill

log = get_logger("fix_vedang")

# Map Apify Actor 2 (vdrmota/contact-info-scraper) output to phone
ACTOR2_FIELD_MAP = {
    "phone": "mobile_no",
    "phones": "mobile_no",
    "phoneNumber": "mobile_no",
    "mobile": "mobile_no",
    "mobileNumber": "mobile_no",
}

def clean_field(val: Any) -> str:
    """Normalize a single value from Actor 2 output."""
    if val is None:
        return ""
    if isinstance(val, list):
        for item in val:
            if isinstance(item, str) and item.strip():
                return item.strip()
            if isinstance(item, dict):
                for k in ("url", "href", "value", "email", "phone"):
                    if item.get(k):
                        return str(item[k]).strip()
        return ""
    if isinstance(val, dict):
        for k in ("url", "href", "value", "email", "text", "phone"):
            if val.get(k):
                return str(val[k]).strip()
        return ""
    return str(val).strip()

def build_batch_actor2_input(websites: List[str]) -> Dict:
    """Build input for vdrmota/contact-info-scraper batch crawl."""
    start_urls = [{"url": w} for w in websites]
    return {
        "startUrls": start_urls,
        "maxDepth": 2,
        "maxPagesPerUrl": 10,
        "maxPagesPerDomain": 10,
        "maxRequestsPerStartUrl": 10,
        "considerChildFrames": True,
        "mergeContacts": True,
        "pseudoUrls": [
            {"purl": "[.*]/contact[.*]"},
            {"purl": "[.*]/about[.*]"},
            {"purl": "[.*]/team[.*]"},
        ],
    }

def process_vedang():
    sw = SheetsWriterSkill()
    service = sw._get_service()
    apify = ApifySkill()
    formatter = DataFormatterSkill()
    tab_name = "Vedang"
    
    # 1. Fetch data
    result = service.spreadsheets().values().get(
        spreadsheetId=sw.sheet_id,
        range=f"{tab_name}!A:Z"
    ).execute()
    
    rows = result.get("values", [])
    if not rows:
        log.info("No data found in Vedang tab.")
        return
        
    # 2. Identify rows with incorrect numbers
    target_rows = []
    websites_to_scrape = []
    
    for i, row in enumerate(rows):
        if i == 0: continue
        
        is_wrong = False
        if len(row) > 9 and str(row[9]).strip() == "0":
            is_wrong = True
        elif len(row) > 10 and str(row[-1]).strip() == "0":
            is_wrong = True
            
        if is_wrong:
            website = row[6] if len(row) > 6 else ""
            clean_website = formatter.clean_url(website)
            
            target_rows.append({
                "row_index": i, # 0-indexed, so Google Sheets row is i + 1
                "company": row[7] if len(row) > 7 else "",
                "website": clean_website,
                "original_mobile": row[9] if len(row) > 9 else "",
                "full_row": row
            })
            
            if clean_website:
                websites_to_scrape.append(clean_website)

    if not target_rows:
        log.info("No rows with incorrect numbers found.")
        return
        
    log.info(f"Found {len(target_rows)} rows to fix. Websites to scrape: {len(websites_to_scrape)}")
    
    # Write the column header for Column L if it's the first row
    # We'll just do it as part of batch update
    
    # 3. Scrape websites
    scraped_map = {}
    if websites_to_scrape:
        actor_input = build_batch_actor2_input(websites_to_scrape)
        try:
            log.info("Running Apify contact scraper...")
            raw_results = apify.run_actor(
                actor_id=Config.ACTOR_2_ID,
                actor_input=actor_input,
                timeout_secs=900,
            )
            
            for item in raw_results:
                if not isinstance(item, dict):
                    continue
                start_url = item.get("originalStartUrl") or item.get("url")
                domain = item.get("domain")
                if start_url:
                    scraped_map[formatter.clean_url(start_url)] = item
                if domain:
                    scraped_map[domain.lower()] = item
                    
            log.info(f"Successfully scraped {len(scraped_map)} websites.")
        except Exception as e:
            log.error(f"Apify run failed: {e}")
            return
            
    # 4. Process updates and deletions
    updates = []
    rows_to_delete = [] # Store row indices (0-indexed)
    
    # Add header to Column L
    updates.append({
        "range": f"{tab_name}!L1",
        "values": [["Authenticated Mobile"]]
    })
    
    for target in target_rows:
        website = target["website"]
        matching_data = scraped_map.get(website)
        
        if not matching_data and website:
            from urllib.parse import urlparse
            parsed = urlparse(website)
            domain = parsed.netloc.lower().replace("www.", "")
            matching_data = scraped_map.get(domain)
            
        new_mobile = ""
        if matching_data:
            for raw_key, val in matching_data.items():
                if raw_key in ACTOR2_FIELD_MAP:
                    cleaned = clean_field(val)
                    if cleaned:
                        new_mobile = formatter.clean_phone(cleaned)
                        break
        
        row_num = target["row_index"] + 1 # 1-indexed
        
        if new_mobile:
            log.info(f"✅ Found mobile for {target['company']}: {new_mobile}")
            formatted_mobile = f"'{new_mobile}" if str(new_mobile).startswith("+") else new_mobile
            # Put authentic mobile in Column L
            updates.append({
                "range": f"{tab_name}!L{row_num}",
                "values": [[formatted_mobile]]
            })
        else:
            log.info(f"❌ No mobile found for {target['company']} - scheduling for deletion")
            rows_to_delete.append(target["row_index"])
            
    # Apply updates
    if updates:
        body = {
            "valueInputOption": "USER_ENTERED",
            "data": updates
        }
        service.spreadsheets().values().batchUpdate(
            spreadsheetId=sw.sheet_id, body=body
        ).execute()
        log.info(f"Applied updates to the sheet.")
        
    # Apply deletions (must be done bottom-up so indices don't shift)
    if rows_to_delete:
        # Get sheetId for the Vedang tab
        spreadsheet = service.spreadsheets().get(spreadsheetId=sw.sheet_id).execute()
        sheets = spreadsheet.get("sheets", [])
        tab_id = None
        for s in sheets:
            if s.get("properties", {}).get("title") == tab_name:
                tab_id = s.get("properties", {}).get("sheetId")
                break
                
        if tab_id is not None:
            # Sort descending
            rows_to_delete.sort(reverse=True)
            requests = []
            for r_index in rows_to_delete:
                requests.append({
                    "deleteDimension": {
                        "range": {
                            "sheetId": tab_id,
                            "dimension": "ROWS",
                            "startIndex": r_index,
                            "endIndex": r_index + 1
                        }
                    }
                })
                
            service.spreadsheets().batchUpdate(
                spreadsheetId=sw.sheet_id, 
                body={"requests": requests}
            ).execute()
            log.info(f"Deleted {len(rows_to_delete)} rows from the sheet.")
        else:
            log.error("Could not find sheetId for Vedang tab to delete rows.")
            
    log.info("Process completed.")

if __name__ == '__main__':
    process_vedang()
