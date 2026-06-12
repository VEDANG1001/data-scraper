import sys
from datetime import datetime
from logger import get_logger
from config import Config
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill
from agents.agent2_enrichment import DataEnrichmentAgent
from skills.duplicate_remover import DuplicateRemoverSkill
from skills.sheets_writer import SheetsWriterSkill
from main import validate_lead

log = get_logger("custom_multi_scraper")

def run_custom_scraper():
    log.info("Starting custom multi-query scraper to bypass limit...")
    apify = ApifySkill()
    formatter = DataFormatterSkill()
    
    # We will use distinct Free Text search queries to get different batches of 25 profiles each
    queries = [
        "Founder IT Staffing Gujarat",
        "CEO Recruitment Agency Gujarat",
        "Managing Director Staffing Gujarat",
        "Owner Workforce Solutions Gujarat",
        "Director HR Outsourcing Gujarat"
    ]
    
    all_raw_profiles = []
    
    for query in queries:
        log.info(f"Running Apify LinkedIn scraper for query: {query}")
        actor_input = {
            "searchQuery": query,
            "locations": ["Gujarat"],
            "maxItems": 25,
            "proxyConfiguration": {"useApifyProxy": True},
        }
        
        raw_records = apify.run_actor(
            actor_id="harvestapi/linkedin-profile-search",
            actor_input=actor_input,
            timeout_secs=900,
        )
        
        if raw_records:
            log.info(f"  Got {len(raw_records)} profiles for {query}")
            all_raw_profiles.extend(raw_records)
        else:
            log.warning(f"  Got 0 profiles for {query}")
            
    log.info(f"Total raw profiles harvested across all queries: {len(all_raw_profiles)}")
    
    if not all_raw_profiles:
        log.error("Failed to gather any profiles.")
        return
        
    # Format and Filter
    normalized = formatter.format_batch(all_raw_profiles)
    
    # We will loosely filter them here: must have a designation and a website
    filtered = []
    for record in normalized:
        designation = record.get("designation", "").lower()
        company = record.get("company", "").lower()
        website = record.get("website", "")
        
        # Check if title matches
        title_match = False
        for title in Config.JOB_TITLES:
            if title.lower() in designation:
                title_match = True
                break
                
        if not title_match: continue
        
        # We enforce a website because we need to scrape contact info
        if not website: continue
        
        filtered.append(record)
        
    log.info(f"After title and website filter: {len(filtered)} profiles remaining")
    
    if not filtered:
        log.error("No profiles passed the local title/website filter.")
        return
        
    # Deduplicate before enrichment
    dedup = DuplicateRemoverSkill()
    unique_records = dedup.deduplicate(filtered)
    log.info(f"After deduplication: {len(unique_records)} unique profiles")
    
    # Enrichment
    log.info("Running Data Enrichment (Actor 2) to find Contact Info...")
    agent2 = DataEnrichmentAgent()
    enriched_records = agent2.run(unique_records)
    
    # Strict validation to find 10 perfect rows
    valid_rows = []
    for record in enriched_records:
        if validate_lead(record, strict=True):
            valid_rows.append(record)
            if len(valid_rows) >= 10:
                break
                
    log.info(f"Found {len(valid_rows)} perfectly validated rows!")
    
    for row in valid_rows:
        log.info(f"  [VALID] {row['contact_person']} | {row['company']} | {row['mobile_no']} | {row['email']}")
        
    if valid_rows:
        sheets = SheetsWriterSkill()
        sheets.append_records(valid_rows)
        log.info(f"✅ Successfully wrote {len(valid_rows)} rows to Google Sheets!")
    else:
        log.warning("❌ No rows passed strict validation.")

if __name__ == "__main__":
    run_custom_scraper()
