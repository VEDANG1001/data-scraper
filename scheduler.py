"""
scheduler.py — Automated Schedule Runner
────────────────────────────────────────────────────────────────────────
Runs the lead generation pipeline on a schedule using the `schedule` library.

Usage:
  python scheduler.py              # uses config from .env
  python scheduler.py --now        # run once immediately, then schedule
  python scheduler.py --test       # dry run (no API calls)
"""

import time
import argparse
from datetime import datetime

# pyrefly: ignore [missing-import]
import schedule

from config import Config
from logger import get_logger
from main import run_pipeline

log = get_logger("scheduler")


def job():
    """The scheduled job — runs the full pipeline."""
    log.info(f"⏰ Scheduled job triggered at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    result = run_pipeline()
    if result["status"] == "SUCCESS":
        log.info(f"🎉 Job completed successfully — {result['rows_written']} rows added")
    else:
        log.error(f"💥 Job failed — Status: {result['status']} | Errors: {result['errors']}")


def setup_schedule():
    """Configure schedule based on .env settings."""
    stype = Config.SCHEDULE_TYPE.lower()
    stime = Config.SCHEDULE_TIME
    sday = Config.SCHEDULE_DAY.lower()

    if stype == "daily":
        schedule.every().day.at(stime).do(job)
        log.info(f"📅 Schedule set: DAILY at {stime}")

    elif stype == "weekly":
        day_map = {
            "monday":    schedule.every().monday,
            "tuesday":   schedule.every().tuesday,
            "wednesday": schedule.every().wednesday,
            "thursday":  schedule.every().thursday,
            "friday":    schedule.every().friday,
            "saturday":  schedule.every().saturday,
            "sunday":    schedule.every().sunday,
        }
        if sday not in day_map:
            raise ValueError(f"Invalid SCHEDULE_DAY: {sday}. Must be a weekday name.")
        day_map[sday].at(stime).do(job)
        log.info(f"📅 Schedule set: WEEKLY on {sday.capitalize()} at {stime}")

    elif stype == "manual":
        log.info("ℹ️  SCHEDULE_TYPE=manual — run 'python main.py' to trigger manually")
        return False

    else:
        raise ValueError(f"Invalid SCHEDULE_TYPE: {stype}. Use: daily, weekly, manual")

    return True


def run_scheduler(run_now: bool = False):
    """Start the scheduler loop."""
    log.info("=" * 60)
    log.info("🕐 Lead Generation Scheduler Starting")
    log.info(f"   Config: {Config.SCHEDULE_TYPE} @ {Config.SCHEDULE_TIME}")
    log.info("=" * 60)

    active = setup_schedule()

    if run_now:
        log.info("▶️  Running pipeline immediately (--now flag)...")
        job()

    if not active:
        return

    log.info("⏳ Scheduler running. Press Ctrl+C to stop.")
    while True:
        schedule.run_pending()
        next_run = schedule.next_run()
        if next_run:
            remaining = (next_run - datetime.now()).seconds // 60
            log.debug(f"Next run in {remaining} minutes")
        time.sleep(30)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lead Generation Scheduler")
    parser.add_argument("--now", action="store_true", help="Run once immediately before scheduling")
    parser.add_argument("--test", action="store_true", help="Test schedule config only, no run")
    args = parser.parse_args()

    if args.test:
        log.info("🧪 Test mode — checking schedule config only")
        setup_schedule()
        log.info("✅ Schedule config OK")
    else:
        run_scheduler(run_now=args.now)
