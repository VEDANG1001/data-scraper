import sys
from logger import get_logger
from config import Config
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill
from agents.agent2_enrichment import DataEnrichmentAgent
from main import validate_lead

log = get_logger("custom_multi_scraper_debug")

def run():
    apify = ApifySkill()
    formatter = DataFormatterSkill()
    
    actor_input = {
        "searchQuery": "Founder IT Staffing Gujarat",
        "locations": ["Gujarat"],
        "maxItems": 25,
        "proxyConfiguration": {"useApifyProxy": True},
    }
    
    log.info("Running scraper...")
    raw_records = apify.run_actor(
        actor_id="harvestapi/linkedin-profile-search",
        actor_input=actor_input,
        timeout_secs=300,
    )
    
    normalized = formatter.format_batch(raw_records)
    log.info(f"Normalized {len(normalized)} records")
    
    for r in normalized:
        designation = r.get("designation", "").lower()
        company = r.get("company", "").lower()
        website = r.get("website", "")
        
        title_match = any(t.lower() in designation for t in Config.JOB_TITLES)
        
        log.info(f"Person: {r.get('contact_person')} | Title: {designation} (Match: {title_match}) | Company: {company} | Website: {website}")

if __name__ == "__main__":
    run()
