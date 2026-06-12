"""
agents/agent2_enrichment.py
────────────────────────────────────────────────────────────────────────
Agent 2 — Contact Data Enrichment Agent (Apify-only, no LLM)

Responsibility:
  - Receive filtered lead records from Agent 1
  - For each lead with a website, run Apify Actor 2 (contact scraper)
  - Scrape: homepage, contact page, about page, team page (5-10 pages max)
  - Extract: Email, Phone Number, Company LinkedIn, Country, City
  - Merge contacts: ON (merge all found contacts into best single row)
  - Return enriched records — any empty field will be logged

No AI/LLM required — Apify handles all contact & social extraction.
"""

import time
from config import Config
from logger import get_logger
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill

log = get_logger("agent2.enrichment")

# ── Map Apify Actor 2 (vdrmota/contact-info-scraper) output → schema ──
ACTOR2_FIELD_MAP = {
    # Emails
    "email":                "email",
    "emails":               "email",
    "contactEmail":         "email",
    "primaryEmail":         "email",

    # Phone / Mobile
    "phone":                "mobile_no",
    "phones":               "mobile_no",
    "phoneNumber":          "mobile_no",
    "mobile":               "mobile_no",
    "mobileNumber":         "mobile_no",

    # Location enrichment (fill city/country if Agent 1 missed them)
    "country":              "country",
    "city":                 "city",
    "address":              "_address",   # parse city/country from if needed

    # Company LinkedIn (separate from person LinkedIn)
    "linkedin":             "_company_linkedin",
    "linkedinUrl":          "_company_linkedin",
    "companyLinkedin":      "_company_linkedin",
    "companyLinkedinUrl":   "_company_linkedin",
}


class DataEnrichmentAgent:
    """
    Agent 2: Enriches lead records using Apify Actor 2 — no LLM.
    Batch-crawls all websites, then merges contact data back into records.
    """

    AGENT_NAME = "Contact Enrichment Agent (Apify)"

    def __init__(self):
        self.apify = ApifySkill()
        self.formatter = DataFormatterSkill()

    def run(self, records: list[dict]) -> list[dict]:
        """
        Enrich a list of lead records by scraping their company websites.

        Args:
            records: Normalized records from Agent 1

        Returns:
            Records enriched with Email, Mobile No., City, Country, etc.
        """
        log.info("=" * 60)
        log.info(f"🔍 {self.AGENT_NAME} starting")
        log.info(f"   Records to enrich: {len(records)}")
        log.info(f"   Using Apify Actor: {Config.ACTOR_2_ID}")
        log.info("=" * 60)

        records_to_enrich = []
        websites_to_enrich = []
        skipped_records = []

        for record in records:
            website = self.formatter.clean_url(record.get("website", ""))
            if Config.SKIP_EMPTY_WEBSITES and not website:
                record["_status"] = "SKIPPED_NO_WEBSITE"
                skipped_records.append(record)
            else:
                record["website"] = website  # ensure clean URL stored
                records_to_enrich.append(record)
                websites_to_enrich.append(website)

        if not websites_to_enrich:
            log.info("ℹ️  No websites to enrich. Skipping Actor 2 execution.")
            return skipped_records

        log.info(f"🌐 Batch enrichment: {len(websites_to_enrich)} websites...")

        actor_input = self._build_batch_actor2_input(websites_to_enrich)

        try:
            raw_results = self.apify.run_actor(
                actor_id=Config.ACTOR_2_ID,
                actor_input=actor_input,
                timeout_secs=900,
            )
        except Exception as e:
            log.error(f"❌ Batch enrichment run failed: {e}")
            for record in records_to_enrich:
                record["_status"] = "ENRICHMENT_FAILED"
            if Config.LOG_FAILED_RECORDS:
                self._save_failure_log(
                    [
                        {
                            "contact_person": r.get("contact_person", "Unknown"),
                            "website": r.get("website"),
                            "error": str(e),
                        }
                        for r in records_to_enrich
                    ]
                )
            return records_to_enrich + skipped_records

        log.info(f"📦 Actor 2 returned {len(raw_results)} results")

        # Build lookup by URL / domain
        scraped_map: dict[str, dict] = {}
        for item in raw_results:
            if not isinstance(item, dict):
                continue
            start_url = item.get("originalStartUrl") or item.get("url")
            domain = item.get("domain")
            if start_url:
                scraped_map[self.formatter.clean_url(start_url)] = item
            if domain:
                scraped_map[domain.lower()] = item

        # Merge enrichment into original records
        enriched_records = []
        ok_count = 0
        partial_count = 0

        for record in records_to_enrich:
            website = record.get("website", "")
            matching_data = scraped_map.get(website)

            if not matching_data and website:
                from urllib.parse import urlparse
                parsed = urlparse(website)
                domain = parsed.netloc.lower().replace("www.", "")
                matching_data = scraped_map.get(domain)

            if matching_data:
                enriched = self._merge(record, matching_data)
                enriched["_status"] = "OK"
                ok_count += 1
            else:
                log.warning(
                    f"   ⚠️  No enrichment match for: "
                    f"{record.get('contact_person')} ({website})"
                )
                enriched = dict(record)
                enriched["_status"] = "PARTIAL_NO_ENRICHMENT"
                partial_count += 1

            enriched_records.append(enriched)

        log.info(
            f"✅ Agent 2 done — "
            f"OK: {ok_count} | Partial: {partial_count} | Skipped: {len(skipped_records)}"
        )
        return enriched_records + skipped_records

    def _build_batch_actor2_input(self, websites: list[str]) -> dict:
        """Build input for vdrmota/contact-info-scraper batch crawl."""
        start_urls = [{"url": w} for w in websites]

        actor_id = Config.ACTOR_2_ID.lower()

        # vdrmota/contact-info-scraper
        if "contact-info" in actor_id:
            return {
                "startUrls": start_urls,
                "maxDepth": 2,
                "maxPagesPerUrl": 10,       # scrape up to 10 pages (home/contact/about/team)
                "maxPagesPerDomain": 10,
                "maxRequestsPerStartUrl": 10,
                "considerChildFrames": True,
                "mergeContacts": True,      # Step 5: merge contacts ON
                "pseudoUrls": [
                    {"purl": "[.*]/contact[.*]"},
                    {"purl": "[.*]/about[.*]"},
                    {"purl": "[.*]/team[.*]"},
                ],
            }

        # apify/contact-info-scraper (fallback)
        if "apify" in actor_id and "contact" in actor_id:
            return {
                "startUrls": start_urls,
                "maxDepth": 2,
                "maxPagesPerDomain": 10,
                "considerChildFrames": True,
            }

        # Generic fallback
        return {"startUrls": start_urls}

    def _merge(self, base: dict, actor2: dict) -> dict:
        """
        Merge Actor 2 enrichment data into the base lead record.
        Only fills empty fields — existing Agent 1 data takes priority.
        """
        merged = dict(base)

        for raw_key, val in actor2.items():
            std_key = ACTOR2_FIELD_MAP.get(raw_key)
            if not std_key:
                continue

            if std_key.startswith("_"):
                # Handle special intermediate fields
                if std_key == "_address":
                    # Try to parse city/country from address
                    if not merged.get("city") or not merged.get("country"):
                        city, country = self.formatter._parse_location(
                            self._clean_field(std_key, val)
                        )
                        if not merged.get("city") and city:
                            merged["city"] = city
                        if not merged.get("country") and country:
                            merged["country"] = country
                elif std_key == "_company_linkedin":
                    # Store company LinkedIn for reference (not in final schema, just keep)
                    cl = self._clean_field(std_key, val)
                    if cl:
                        merged["_company_linkedin"] = cl
                continue

            # Skip if already populated
            if merged.get(std_key):
                continue

            cleaned = self._clean_field(std_key, val)
            if cleaned:
                merged[std_key] = cleaned

        # Final clean-up
        merged["email"] = self.formatter.clean_email(merged.get("email", ""))
        merged["mobile_no"] = self.formatter.clean_phone(merged.get("mobile_no", ""))

        return merged

    def _clean_field(self, field: str, val) -> str:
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

    def _save_failure_log(self, failures: list[dict]):
        """Write failed records to log file."""
        import json
        from pathlib import Path

        log_path = Path(Config.LOG_FILE).parent / "failures.json"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(log_path, "w", encoding="utf-8") as f:
                json.dump(failures, f, indent=2, ensure_ascii=False)
            log.info(f"📋 Failure log: {log_path}")
        except Exception as e:
            log.warning(f"Could not write failure log: {e}")
