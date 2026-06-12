import sys
import time
from urllib.parse import urlparse
from logger import get_logger
from config import Config
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill
from agents.agent2_enrichment import DataEnrichmentAgent
from skills.duplicate_remover import DuplicateRemoverSkill
from skills.sheets_writer import SheetsWriterSkill
from main import validate_lead

try:
    # pyrefly: ignore [missing-import]
    from googlesearch import search
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "googlesearch-python"])
    # pyrefly: ignore [missing-import]
    from googlesearch import search

log = get_logger("add_new_leads")

def find_website(company_name):
    if not company_name:
        return ""
    try:
        query = f"{company_name} Gujarat website"
        for url in search(query, num_results=3):
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            if "linkedin" not in domain and "justdial" not in domain and "glassdoor" not in domain and "ambitionbox" not in domain:
                return url
    except Exception as e:
        log.warning(f"Google search failed for {company_name}: {e}")
    return ""

def run_custom_scraper():
    log.info("Starting super-scraper to find 10 BRAND NEW leads...")
    apify = ApifySkill()
    formatter = DataFormatterSkill()
    sheets = SheetsWriterSkill()
    
    # Get existing contact persons to avoid adding them again
    existing_contacts = []
    try:
        service = sheets._get_service()
        result = service.spreadsheets().values().get(spreadsheetId=sheets.sheet_id, range="Vedang!A:Z").execute()
        rows = result.get("values", [])
        for i, row in enumerate(rows):
            if i > 0 and len(row) > 2:
                existing_contacts.append(row[2].strip().lower())
    except Exception as e:
        log.warning(f"Could not fetch existing sheets data: {e}")
    
    queries = [
        "Founder IT Staffing Ahmedabad",
        "CEO Recruitment Agency Surat",
        "Managing Director Staffing Vadodara",
        "Owner Workforce Solutions Rajkot",
        "Director HR Outsourcing Gandhinagar",
        "Founder IT Staffing Surat",
        "Talent Acquisition Head Ahmedabad"
    ]
    
    all_raw_profiles = []
    
    for query in queries:
        log.info(f"Scraping LinkedIn for query: {query}")
        actor_input = {
            "searchQuery": query,
            "locations": ["Gujarat"],
            "maxItems": 30,
            "proxyConfiguration": {"useApifyProxy": True},
        }
        
        raw_records = apify.run_actor(
            actor_id="harvestapi/linkedin-profile-search",
            actor_input=actor_input,
            timeout_secs=300,
        )
        
        if raw_records:
            log.info(f"  Got {len(raw_records)} profiles")
            all_raw_profiles.extend(raw_records)
            
    if not all_raw_profiles:
        log.error("Failed to gather any profiles.")
        return
        
    normalized = formatter.format_batch(all_raw_profiles)
    
    filtered = []
    for record in normalized:
        designation = record.get("designation", "").lower()
        company = record.get("company", "")
        person = record.get("contact_person", "").lower()
        
        if person in existing_contacts:
            continue
            
        title_match = False
        for title in Config.JOB_TITLES:
            if title.lower() in designation:
                title_match = True
                break
                
        if not title_match: continue
        
        # If no website, try to find it
        if not record.get("website"):
            found_web = find_website(company)
            if found_web:
                record["website"] = found_web
                log.info(f"Found website for {company}: {found_web}")
            else:
                continue # Skip if we absolutely can't find a website
                
        filtered.append(record)
        
    log.info(f"Profiles passing filter & website check: {len(filtered)}")
    
    dedup = DuplicateRemoverSkill()
    unique_records = dedup.deduplicate(filtered)
    log.info(f"After deduplication: {len(unique_records)} unique profiles")
    
    # Process in small batches to not timeout
    batch_size = 15
    valid_rows = []
    
    agent2 = DataEnrichmentAgent()
    
    for i in range(0, len(unique_records), batch_size):
        batch = unique_records[i:i+batch_size]
        log.info(f"Enriching batch of {len(batch)} profiles...")
        enriched = agent2.run(batch)
        
        for record in enriched:
            # Clean up mobile number (remove brackets, spaces)
            mob = record.get("mobile_no", "")
            if mob and isinstance(mob, str):
                mob = mob.replace("(", "").replace(")", "").replace(" ", "").replace("-", "")
                if len(mob) > 5 and mob != "0":
                    record["mobile_no"] = f"'{mob}" if mob.startswith("+") else mob
            
            if validate_lead(record, strict=True):
                # Ensure they aren't already in the valid_rows
                if record["contact_person"].lower() not in [v["contact_person"].lower() for v in valid_rows]:
                    valid_rows.append(record)
                    log.info(f"  [VALID] {record['contact_person']} | {record['company']}")
                
        if len(valid_rows) >= 10:
            break
            
    # Take exactly 10
    final_rows = valid_rows[:10]
    
    if final_rows:
        sheets.append_records(final_rows)
        log.info(f"✅ Successfully appended {len(final_rows)} BRAND NEW rows to Vedang tab!")
    else:
        log.warning("❌ Could not find 10 brand new rows that passed strict validation.")

if __name__ == "__main__":
    run_custom_scraper()
