"""
agents/agent1_maps_scraper.py
────────────────────────────────────────────────────────────────────────
Agent 1 — Google Maps Scraper Agent

Responsibility:
  - Call Apify Actor 1 (Google Maps Scraper)
  - Receive raw place data
  - Normalize to standard schema using DataFormatterSkill
  - Return clean list of business records

Input:
  keywords, location, category, max_results (from Config or override)

Output:
  List[dict] with standard business fields
"""

from config import Config
from logger import get_logger
from skills.apify_client import ApifySkill
from skills.data_formatter import DataFormatterSkill

log = get_logger("agent1.maps_scraper")


class GoogleMapsScraper:
    """
    Agent 1: Scrapes Google Maps via Apify and returns normalized records.
    """

    AGENT_NAME = "Google Maps Scraper Agent"

    def __init__(self):
        self.apify = ApifySkill()
        self.formatter = DataFormatterSkill()

    def run(
        self,
        keywords: list[str] | None = None,
        location: str | None = None,
        max_results: int | None = None,
        include_nearby: bool | None = None,
    ) -> list[dict]:
        """
        Execute the scraping workflow.

        Args:
            keywords:       List of search terms (e.g. ["restaurants", "cafes"])
            location:       City/area (e.g. "Mumbai, India")
            max_results:    Max results per keyword
            include_nearby: Include nearby places

        Returns:
            List of normalized business records
        """
        keywords = keywords or Config.KEYWORDS
        location = location or Config.LOCATION
        max_results = max_results or Config.MAX_RESULTS_PER_KEYWORD
        include_nearby = include_nearby if include_nearby is not None else Config.INCLUDE_NEARBY

        log.info(f"{'='*60}")
        log.info(f"🗺️  {self.AGENT_NAME} starting")
        log.info(f"   Keywords: {keywords}")
        log.info(f"   Location: {location}")
        log.info(f"   Max results/keyword: {max_results}")
        log.info(f"{'='*60}")

        # Build actor input based on actor type
        actor_input = self._build_actor_input(
            keywords, location, max_results, include_nearby
        )

        # Run Apify Actor 1
        raw_records = self.apify.run_actor(
            actor_id=Config.ACTOR_1_ID,
            actor_input=actor_input,
            timeout_secs=600,
        )

        if not raw_records:
            log.warning("⚠️  No records returned from Google Maps Actor")
            return []

        log.info(f"📍 Raw records fetched: {len(raw_records)}")

        # Normalize to standard schema
        formatted = self.formatter.format_batch(raw_records)
        log.info(f"✅ Agent 1 complete — {len(formatted)} businesses ready for enrichment")
        return formatted

    def _build_actor_input(
        self,
        keywords: list[str],
        location: str,
        max_results: int,
        include_nearby: bool,
    ) -> dict:
        """
        Build input dict for the Apify Google Maps actor.
        Adapts for common actors like compass/google-maps-scraper.
        """
        actor_id = Config.ACTOR_1_ID.lower()

        # compass/google-maps-scraper input format
        if "compass" in actor_id or "google-maps-scraper" in actor_id:
            return {
                "searchStringsArray": [f"{kw} in {location}" for kw in keywords],
                "maxCrawledPlacesPerSearch": max_results,
                "includeHistogram": False,
                "includeOpeningHours": False,
                "includePeopleAlsoSearch": False,
                "language": "en",
                "maxImages": 0,
                "maxReviews": 0,
            }

        # apify/google-maps-scraper input format
        if "apify" in actor_id:
            return {
                "searchQueries": [f"{kw} in {location}" for kw in keywords],
                "maxResults": max_results,
                "includeNearbyPlaces": include_nearby,
                "scrapeDirections": False,
                "scrapeReviews": False,
                "scrapeImages": False,
            }

        # Generic fallback
        return {
            "keywords": keywords,
            "location": location,
            "maxResults": max_results,
        }
