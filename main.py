"""
main.py — Master Orchestrator (Apify-only, no LLM)
────────────────────────────────────────────────────────────────────────
Full Pipeline:

  Scheduler / Manual Trigger
         ↓
  Agent 1 → harvestapi/linkedin-profile-search
         ↓
  Data Formatter → Normalize to standard schema
         ↓
  Step 4 → Profile Filtering (title + industry + website + LinkedIn)
         ↓
  Agent 2 → vdrmota/contact-info-scraper (website enrichment)
         ↓
  Step 6 → Strict Validation (ALL 10 fields must exist — no partial rows)
         ↓
  Duplicate Remover
         ↓
  Google Sheets Writer (tab: LinkedIn Leads)
         ↓
  Success Log + JSON Backup

Final Output Columns:
  Country | City | Contact Person | Designation | Acc LinkedIn |
  Email | Website | Company | Head Count | Mobile No.
"""

import sys
import json
from datetime import datetime
from pathlib import Path

from config import Config
from logger import get_logger
from agents.agent1_linkedin_scraper import LinkedInProfileScraper
from agents.agent2_enrichment import DataEnrichmentAgent
from skills.duplicate_remover import DuplicateRemoverSkill
from skills.sheets_writer import SheetsWriterSkill
from skills.data_limiter import DataLimiterSkill

log = get_logger("main")


def validate_lead(record: dict, strict: bool = True) -> bool:
    """
    STEP 6 — Strict Data Validation.

    When strict=True (default, controlled by Config.STRICT_VALIDATION or
    the --no-strict CLI flag), returns True ONLY if ALL 10 required fields
    are non-empty. Any missing field → reject the lead. No partial rows.

    When strict=False, all records are passed through regardless.
    """
    if not strict:
        return True
    for field in Config.REQUIRED_FIELDS:
        val = record.get(field, "")
        if not val or not str(val).strip():
            return False
    return True


def run_pipeline(
    search_queries: list[str] | None = None,
    locations: list[str] | None = None,
    max_profiles: int | None = None,
    limit: int | None = None,
    strict_validation: bool | None = None,
) -> dict:
    """
    Execute the full LinkedIn lead generation pipeline end-to-end.

    Args:
        search_queries:    Override search queries from config
        locations:         Override target locations from config
        max_profiles:      Override max profiles from config
        limit:             Limit final records written to sheet
        strict_validation: If True, only write leads with ALL 10 fields.
                           Defaults to Config.STRICT_VALIDATION (.env: STRICT_VALIDATION=true)

    Returns:
        Summary dict with counts and final status
    """
    start_time = datetime.now()
    limit = limit if limit is not None else Config.LIMIT
    strict = strict_validation if strict_validation is not None else Config.STRICT_VALIDATION

    log.info("=" * 65)
    log.info("  LINKEDIN LEAD GENERATION PIPELINE STARTING")
    log.info(f"    Time      : {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    log.info(f"    Actor 1   : {Config.ACTOR_1_ID}")
    log.info(f"    Actor 2   : {Config.ACTOR_2_ID}")
    log.info(f"    Locations : {Config.LOCATIONS}")
    log.info(f"    Queries   : {len(Config.SEARCH_QUERIES)} search queries")
    log.info(f"    Max Profiles: {Config.MAX_PROFILES}")
    log.info(f"    Sheet Tab : {Config.SHEET_TAB_NAME}")
    log.info(f"    Strict Val: {strict} (all 10 fields required = {strict})")
    if limit:
        log.info(f"    Limit     : {limit} records")
    log.info("=" * 65)

    summary = {
        "start_time": start_time.isoformat(),
        "status": "RUNNING",
        "agent1_records": 0,
        "agent1_filtered": 0,
        "agent2_enriched": 0,
        "duplicates_removed": 0,
        "validation_passed": 0,
        "validation_rejected": 0,
        "rows_written": 0,
        "errors": [],
    }

    try:
        # ── STEP 1: Validate config ────────────────────────────────────
        log.info("\n📋 STEP 1: Validating configuration...")
        Config.validate()
        log.info("   ✅ Config OK — all required keys present")

        # ── STEP 2 + 3 + 4: Agent 1 — LinkedIn Scraping + Filtering ───
        log.info(f"\n🔵 STEP 2-4: Running Agent 1 — LinkedIn Profile Scraper")
        agent1 = LinkedInProfileScraper()
        filtered_records = agent1.run(
            search_queries=search_queries,
            locations=locations,
            max_profiles=max_profiles,
        )
        summary["agent1_records"] = len(filtered_records)
        summary["agent1_filtered"] = len(filtered_records)

        if not filtered_records:
            log.warning("⚠️  Agent 1 returned no qualified profiles. Stopping.")
            summary["status"] = "NO_DATA"
            return summary

        # ── STEP 3: Deduplicate before enrichment ─────────────────────
        log.info(f"\n🔁 STEP 3: Removing duplicates...")
        unique_records = filtered_records
        if Config.REMOVE_DUPLICATES:
            dedup = DuplicateRemoverSkill()
            before = len(filtered_records)
            unique_records = dedup.deduplicate(filtered_records)
            summary["duplicates_removed"] = before - len(unique_records)
            log.info(f"   Removed {summary['duplicates_removed']} duplicates")
        else:
            log.info("   ⚠️ Duplicate removal disabled by config")

        # Apply optional limit
        limited_records = DataLimiterSkill.limit_records(unique_records, limit)

        # ── STEP 5: Agent 2 — Contact Enrichment ──────────────────────
        log.info(f"\n🔍 STEP 5: Running Agent 2 — Contact Enrichment")
        log.info(f"   Enriching {len(limited_records)} leads via Apify Actor 2...")
        agent2 = DataEnrichmentAgent()
        enriched_records = agent2.run(limited_records)
        summary["agent2_enriched"] = len(enriched_records)

        # ── STEP 6: Strict Data Validation ───────────────────────────────
        if strict:
            log.info(f"\nSTEP 6: Strict Validation ON — ALL 10 fields required")
            log.info(f"   Required: {Config.REQUIRED_FIELDS}")
        else:
            log.info(f"\nSTEP 6: Strict Validation OFF — partial rows allowed")

        valid_records = []
        rejected_records = []

        for record in enriched_records:
            if validate_lead(record, strict=strict):
                valid_records.append(record)
            else:
                rejected_records.append(record)
                missing = [
                    f for f in Config.REQUIRED_FIELDS
                    if not record.get(f) or not str(record.get(f)).strip()
                ]
                log.debug(
                    f"   Rejected: {record.get('contact_person', 'Unknown')} "
                    f"| Missing: {missing}"
                )

        summary["validation_passed"] = len(valid_records)
        summary["validation_rejected"] = len(rejected_records)

        log.info(
            f"   ✅ Passed: {len(valid_records)} leads | "
            f"❌ Rejected: {len(rejected_records)} (missing fields)"
        )

        if Config.LOG_FAILED_RECORDS and rejected_records:
            _save_rejected_log(rejected_records)

        if not valid_records:
            log.warning("⚠️  No leads passed strict validation. Nothing to write.")
            summary["status"] = "NO_VALID_DATA"
            _save_backup(enriched_records, label="all_enriched")
            return summary

        # ── STEP 7: Write to Google Sheets ────────────────────────────
        log.info(f"\n📊 STEP 7: Writing {len(valid_records)} rows to Google Sheets...")
        sheets = SheetsWriterSkill()
        rows_written = sheets.append_records(valid_records)
        summary["rows_written"] = rows_written

        # ── STEP 8: Save JSON backup ───────────────────────────────────
        _save_backup(valid_records, label="final_leads")

        # ── Done ───────────────────────────────────────────────────────
        end_time = datetime.now()
        duration = round((end_time - start_time).total_seconds())
        summary["status"] = "SUCCESS"
        summary["end_time"] = end_time.isoformat()
        summary["duration_seconds"] = duration

        log.info("\n" + "=" * 65)
        log.info("✅  PIPELINE COMPLETE!")
        log.info(f"    Scraped & Filtered : {summary['agent1_filtered']} profiles (Agent 1)")
        log.info(f"    Enriched           : {summary['agent2_enriched']} leads (Agent 2)")
        log.info(f"    Deduped            : {summary['duplicates_removed']} removed")
        log.info(f"    Validation Passed  : {summary['validation_passed']} leads")
        log.info(f"    Validation Rejected: {summary['validation_rejected']} leads")
        log.info(f"    Written to Sheets  : {summary['rows_written']} rows")
        log.info(f"    Duration           : {duration}s")
        log.info("=" * 65)

    except EnvironmentError as e:
        log.error(f"\n❌ CONFIG ERROR: {e}")
        summary["status"] = "CONFIG_ERROR"
        summary["errors"].append(str(e))

    except Exception as e:
        log.exception(f"\n❌ PIPELINE FAILED: {e}")
        summary["status"] = "FAILED"
        summary["errors"].append(str(e))

    return summary


def _save_backup(records: list[dict], label: str = "run") -> None:
    """Save a local JSON backup of the run."""
    backup_dir = Path("logs/backups")
    backup_dir.mkdir(parents=True, exist_ok=True)
    filename = backup_dir / f"{label}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    log.info(f"   💾 Backup: {filename}")


def _save_rejected_log(records: list[dict]) -> None:
    """Save rejected records to a separate log for debugging."""
    backup_dir = Path("logs/backups")
    backup_dir.mkdir(parents=True, exist_ok=True)
    filename = backup_dir / f"rejected_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    log.info(f"   🗑️  Rejected log: {filename}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="LinkedIn Lead Generation Pipeline — Staffing/Resource Companies",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py --max 100 --limit 50
  python main.py --queries "Founder IT Staffing,CEO Staff Augmentation"
        """,
    )
    parser.add_argument(
        "--queries",
        type=str,
        help="Comma-separated LinkedIn search queries (overrides config)",
    )
    parser.add_argument(
        "--locations",
        type=str,
        help="Comma-separated locations to target (overrides config)",
    )
    parser.add_argument(
        "--max",
        type=int,
        dest="max_profiles",
        help="Max profiles to pull from Actor 1",
    )
    parser.add_argument(
        "--no-strict",
        action="store_true",
        dest="no_strict",
        help="Disable strict validation: allow partial rows to be written to sheets",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit final number of records written to sheet",
    )
    args = parser.parse_args()

    queries = (
        [q.strip() for q in args.queries.split(",") if q.strip()]
        if args.queries
        else None
    )
    locs = (
        [l.strip() for l in args.locations.split(",") if l.strip()]
        if args.locations
        else None
    )

    result = run_pipeline(
        search_queries=queries,
        locations=locs,
        max_profiles=args.max_profiles,
        limit=args.limit,
        strict_validation=not args.no_strict,
    )

    print(f"\n{'='*50}")
    print(f"Status              : {result['status']}")
    print(f"Profiles Scraped    : {result.get('agent1_filtered', 0)}")
    print(f"Enriched            : {result.get('agent2_enriched', 0)}")
    print(f"Validation Passed   : {result.get('validation_passed', 0)}")
    print(f"Validation Rejected : {result.get('validation_rejected', 0)}")
    print(f"Rows Written        : {result.get('rows_written', 0)}")
    if result["errors"]:
        print(f"Errors: {result['errors']}")
    print(f"{'='*50}")

    sys.exit(0 if result["status"] in ("SUCCESS", "NO_VALID_DATA") else 1)
