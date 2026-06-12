"""
agents/agent1_linkedin_scraper.py
────────────────────────────────────────────────────────────────────────
Agent 1 — LinkedIn Profile Search Scraper

Responsibility:
  - Build search queries from JOB_TITLES × COMPANY_TYPES
  - Call Apify Actor 1 (harvestapi/linkedin-profile-search)
  - Normalize raw LinkedIn profile data to standard schema
  - Apply STEP 4 Profile Filtering:
      Keep ONLY IF:
        1. Title matches target job title list
        2. Company type matches staffing/resource industry
        3. Company website exists
        4. LinkedIn profile URL exists
  - Return filtered, clean list of lead records

Output schema fields:
  country, city, contact_person, designation, acc_linkedin,
  email, website, company, head_count, mobile_no
"""

from config import Config
from logger import get_logger
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill

log = get_logger("agent1.linkedin_scraper")


class LinkedInProfileScraper:
    """
    Agent 1: Scrapes LinkedIn profiles via Apify and returns
    filtered, normalized lead records.
    """

    AGENT_NAME = "LinkedIn Profile Scraper Agent"

    def __init__(self):
        self.apify = ApifySkill()
        self.formatter = DataFormatterSkill()

    def run(
        self,
        search_queries: list[str] | None = None,
        locations: list[str] | None = None,
        max_profiles: int | None = None,
    ) -> list[dict]:
        """
        Execute the LinkedIn scraping + filtering workflow.

        Args:
            search_queries: List of search strings, e.g. ["Founder IT Staffing"]
            locations:      Target countries/cities
            max_profiles:   Max profiles to retrieve per run

        Returns:
            List of filtered and normalized lead records
        """
        search_queries = search_queries or Config.SEARCH_QUERIES
        locations = locations or Config.LOCATIONS
        max_profiles = max_profiles or Config.MAX_PROFILES

        log.info("=" * 60)
        log.info(f"🔵 {self.AGENT_NAME} starting")
        log.info(f"   Queries  : {len(search_queries)} search queries")
        log.info(f"   Locations: {locations}")
        log.info(f"   Max profiles: {max_profiles}")
        log.info("=" * 60)

        actor_input = self._build_actor_input(search_queries, locations, max_profiles)

        raw_records = self.apify.run_actor(
            actor_id=Config.ACTOR_1_ID,
            actor_input=actor_input,
            timeout_secs=900,
        )

        if not raw_records:
            log.warning("⚠️  No records returned from LinkedIn Actor")
            return []

        log.info(f"📋 Raw profiles fetched: {len(raw_records)}")

        # ── Normalize to standard schema ───────────────────────────────
        normalized = self.formatter.format_batch(raw_records)
        log.info(f"   Normalized: {len(normalized)} profiles")

        # ── STEP 4: Profile Filtering ──────────────────────────────────
        filtered = self._filter_profiles(normalized, raw_records)
        log.info(
            f"✅ Agent 1 complete — {len(filtered)} leads passed filters "
            f"(rejected {len(normalized) - len(filtered)})"
        )
        return filtered

    def _build_actor_input(
        self,
        search_queries: list[str],
        locations: list[str],
        max_profiles: int,
    ) -> dict:
        """
        Build input payload for harvestapi/linkedin-profile-search.

        The actor uses structured filter fields (NOT a free-text "queries" key):
          - currentJobTitles: list of job title strings
          - locations:        list of location strings (city, state, or country)
          - industryIds:      list of LinkedIn industry numeric IDs
          - searchQuery:      optional free-text keyword (used as a broader keyword search)
          - companySize:      list of size codes (B=1-10, S=11-50, M=51-200, L=201-500)
          - maxResults:       maximum number of profiles to return

        LinkedIn Industry IDs for staffing/IT sector:
          96  = Staffing & Recruiting
          84  = IT Services & IT Consulting
          4   = Information Technology & Services
          137 = Business Consulting & Services
          131 = Outsourcing & Offshoring / Consulting
          108 = Human Resources Services
        """
        return {
            "currentJobTitles": Config.JOB_TITLES,   # Target designations
            "locations": locations,                   # e.g. ["Gujarat"]
            "industryIds": [96, 84, 4, 137, 131, 108],  # Staffing/IT/HR industries
            "companySize": Config.COMPANY_SIZES,      # ["S", "M", "L"]
            "maxItems": max_profiles,                 # Correct param name (not maxResults)
            "proxyConfiguration": {"useApifyProxy": True},
        }

    def _filter_profiles(
        self,
        normalized: list[dict],
        raw_records: list[dict],
    ) -> list[dict]:
        """
        STEP 4 — Filter profiles. Keep ONLY if ALL four conditions met:
          1. Title matches one of the target job titles
          2. Company is in staffing/resource management industry
          3. Company website exists
          4. LinkedIn profile URL exists
        """
        kept = []
        rejected_title = 0
        rejected_industry = 0
        rejected_website = 0
        rejected_linkedin = 0

        # Build a lookup to get raw record by contact_person or linkedin URL
        raw_map: dict[str, dict] = {}
        for raw in raw_records:
            key = (
                raw.get("profileUrl")
                or raw.get("linkedinUrl")
                or raw.get("url")
                or ""
            ).lower()
            if key:
                raw_map[key] = raw

        for record in normalized:
            # ── Condition 1: Title match ─────────────────────────────
            designation = (record.get("designation") or "").strip()
            if not self._matches_title(designation):
                rejected_title += 1
                continue

            # ── Condition 2: Staffing industry check ──────────────────
            company = record.get("company", "")
            linkedin_url = (record.get("acc_linkedin") or "").lower()
            raw_rec = raw_map.get(linkedin_url, {})
            industry = raw_rec.get("companyIndustry", "") or raw_rec.get("industry", "")
            description = raw_rec.get("companyDescription", "") or raw_rec.get("summary", "")

            if not self.formatter.is_staffing_company(company, industry, description):
                rejected_industry += 1
                continue

            # ── Condition 3: Website must exist ───────────────────────
            if not record.get("website"):
                rejected_website += 1
                continue

            # ── Condition 4: LinkedIn profile must exist ───────────────
            if not record.get("acc_linkedin"):
                rejected_linkedin += 1
                continue

            kept.append(record)

        log.info(
            f"   Filter results → Kept: {len(kept)} | "
            f"Rejected (title): {rejected_title} | "
            f"Rejected (industry): {rejected_industry} | "
            f"Rejected (no website): {rejected_website} | "
            f"Rejected (no LinkedIn): {rejected_linkedin}"
        )
        return kept

    def _matches_title(self, designation: str) -> bool:
        """Return True if designation contains any of the target job title keywords."""
        designation_lower = designation.lower()
        for title in Config.JOB_TITLES:
            if title.lower() in designation_lower:
                return True
        return False
