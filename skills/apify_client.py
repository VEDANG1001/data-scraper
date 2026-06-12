"""
skills/apify_client.py
────────────────────────────────────────────────────────────────────────
Skill: Apify Actor Runner
Wraps the official apify-client to run actors synchronously and
return structured JSON results.
"""

import time
from typing import Any
from apify_client import ApifyClient
# pyrefly: ignore [missing-import]
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from config import Config
from logger import get_logger

log = get_logger("skill.apify")


class ApifySkill:
    """Reusable skill to call any Apify Actor and retrieve results."""

    def __init__(self):
        if not Config.APIFY_API_TOKEN:
            raise EnvironmentError("APIFY_API_TOKEN is not set in .env")
        self.client = ApifyClient(Config.APIFY_API_TOKEN)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=2, min=5, max=30),
        retry=retry_if_exception_type(Exception),
        reraise=True,
    )
    def run_actor(
        self,
        actor_id: str,
        actor_input: dict[str, Any],
        timeout_secs: int = 300,
    ) -> list[dict]:
        """
        Run an Apify Actor and return all dataset items.

        Args:
            actor_id:    e.g. "compass/google-maps-scraper"
            actor_input: Dict of actor-specific input params
            timeout_secs: Max wait time

        Returns:
            List of result records (dicts)
        """
        log.info(f"🚀 Starting Apify Actor: {actor_id}")
        log.debug(f"   Input: {actor_input}")

        from datetime import timedelta
        run = self.client.actor(actor_id).call(
            run_input=actor_input,
            wait_duration=timedelta(seconds=timeout_secs) if timeout_secs else None,
        )

        if not run:
            raise RuntimeError(f"Actor {actor_id} returned no run object")

        # Support both Pydantic model (with snake_case attributes) and dict format (with camelCase keys)
        run_id = getattr(run, "id", None) or (run.get("id") if isinstance(run, dict) else None)
        status = getattr(run, "status", None) or (run.get("status") if isinstance(run, dict) else None)
        log.info(f"✅ Actor finished — Run ID: {run_id} | Status: {status}")

        if status not in ("SUCCEEDED",):
            raise RuntimeError(
                f"Actor {actor_id} did not SUCCEED. Status: {status}"
            )

        # Fetch results from default dataset
        dataset_id = getattr(run, "default_dataset_id", None) or (run.get("defaultDatasetId") if isinstance(run, dict) else None)
        items = list(
            self.client.dataset(dataset_id).iterate_items()
        )
        log.info(f"📦 Retrieved {len(items)} records from dataset")
        return items
