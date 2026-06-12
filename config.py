"""
config.py — Central configuration loader.
Reads from .env — no AI/LLM required.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")


class Config:
    # ── Apify ──────────────────────────────────────────────────────────
    APIFY_API_TOKEN: str = os.getenv("APIFY_API_TOKEN", "")
    ACTOR_1_ID: str = os.getenv("ACTOR_1_ID", "harvestapi/linkedin-profile-search")
    ACTOR_2_ID: str = os.getenv("ACTOR_2_ID", "vdrmota/contact-info-scraper")

    # ── LinkedIn Scraping — Target Job Titles ──────────────────────────
    JOB_TITLES: list[str] = [
        "Founder",
        "CEO",
        "Owner",
        "Managing Director",
        "Director",
        "Head of Recruitment",
        "Talent Acquisition Head",
        "VP Staffing",
        "Resource Manager",
        "Business Development Director",
    ]

    # ── LinkedIn Scraping — Target Company Types / Industries ──────────
    COMPANY_TYPES: list[str] = [
        "IT Staffing",
        "Staff Augmentation",
        "Recruitment Agency",
        "Contract Staffing",
        "Workforce Solutions",
        "Managed Service Provider",
        "Talent Solutions",
        "Staffing & Recruiting",
        "Manpower Outsourcing",
        "Offshore Development",
        "Dedicated Development Team",
        "IT Consulting",
    ]

    # ── LinkedIn Scraping — Locations ──────────────────────────────────
    LOCATIONS: list[str] = [
        loc.strip()
        for loc in os.getenv(
            "LOCATIONS",
            "United States,Canada,United Kingdom,Australia,Germany,Netherlands,UAE,Singapore,India",
        ).split(",")
        if loc.strip()
    ]

    # ── LinkedIn Scraping — Company Size Codes ─────────────────────────
    # S = 11-50, M = 51-200, L = 201-500 (harvestapi filter values)
    COMPANY_SIZES: list[str] = [
        s.strip()
        for s in os.getenv("COMPANY_SIZES", "S,M,L").split(",")
        if s.strip()
    ]

    # ── LinkedIn Scraping — Volume ─────────────────────────────────────
    MAX_PROFILES: int = int(os.getenv("MAX_PROFILES", "200"))

    # ── Search Queries: override or auto-generate from JOB_TITLES x COMPANY_TYPES
    _raw_queries: str = os.getenv("SEARCH_QUERIES", "")
    SEARCH_QUERIES: list[str] = (
        [q.strip() for q in _raw_queries.split(",") if q.strip()]
        if _raw_queries.strip()
        else [
            # Curated meaningful combinations (not all possible combos)
            "Founder IT Staffing",
            "CEO Staff Augmentation",
            "Owner Recruitment Agency",
            "Managing Director Contract Staffing",
            "Director Workforce Solutions",
            "Founder Managed Service Provider",
            "VP Staffing",
            "Head of Recruitment Staffing",
            "Business Development Director Recruitment",
            "CEO IT Consulting",
            "Director Talent Solutions",
            "Owner Staffing & Recruiting",
        ]
    )

    # ── Google Sheets ──────────────────────────────────────────────────
    GOOGLE_SHEET_ID: str = os.getenv("GOOGLE_SHEET_ID", "")
    SHEET_TAB_NAME: str = os.getenv("SHEET_TAB_NAME", "LinkedIn Leads")
    GOOGLE_CREDENTIALS_FILE: str = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")

    # ── Schedule ───────────────────────────────────────────────────────
    SCHEDULE_TYPE: str = os.getenv("SCHEDULE_TYPE", "daily")
    SCHEDULE_TIME: str = os.getenv("SCHEDULE_TIME", "09:00")
    SCHEDULE_DAY: str = os.getenv("SCHEDULE_DAY", "monday")

    # ── Behavior ───────────────────────────────────────────────────────
    MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", "2"))
    SKIP_EMPTY_WEBSITES: bool = os.getenv("SKIP_EMPTY_WEBSITES", "true").lower() == "true"
    REMOVE_DUPLICATES: bool = os.getenv("REMOVE_DUPLICATES", "true").lower() == "true"
    LOG_FAILED_RECORDS: bool = os.getenv("LOG_FAILED_RECORDS", "true").lower() == "true"
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/run.log")
    LIMIT: int | None = int(os.getenv("LIMIT")) if os.getenv("LIMIT") else None

    # ── Strict Validation Gate ─────────────────────────────────────────
    # When True (default), a record is written to Google Sheets ONLY if
    # ALL 10 required fields are non-empty. Set to false to allow partial rows.
    STRICT_VALIDATION: bool = os.getenv("STRICT_VALIDATION", "true").lower() == "true"

    # ── Final Output Columns (strict order) ────────────────────────────
    SHEET_HEADERS = [
        "Country",
        "City",
        "Contact Person",
        "Designation",
        "Acc LinkedIn",
        "Email",
        "Website",
        "Company",
        "Head Count",
        "Mobile No.",
    ]

    # ── Required fields for strict validation (ALL must be present) ────
    REQUIRED_FIELDS = [
        "country",
        "city",
        "contact_person",
        "designation",
        "acc_linkedin",
        "email",
        "website",
        "company",
        "head_count",
        "mobile_no",
    ]

    @classmethod
    def validate(cls):
        """Raise if critical config is missing."""
        missing = []
        if not cls.APIFY_API_TOKEN:
            missing.append("APIFY_API_TOKEN")
        if not cls.GOOGLE_SHEET_ID:
            missing.append("GOOGLE_SHEET_ID")
        if missing:
            raise EnvironmentError(
                f"Missing required environment variables: {', '.join(missing)}\n"
                "Please update your .env file."
            )
