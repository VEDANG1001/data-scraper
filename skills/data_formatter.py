"""
skills/data_formatter.py
────────────────────────────────────────────────────────────────────────
Skill: Data Formatter
Normalizes raw Apify Actor 1 (LinkedIn Profile Search) output into the
standard schema used by Agent 2 and the Google Sheets writer.

Final schema fields:
  country, city, contact_person, designation, acc_linkedin,
  email, website, company, head_count, mobile_no
"""

import re
from typing import Any
from logger import get_logger

log = get_logger("skill.formatter")


# ── Standard internal schema fields ───────────────────────────────────
STANDARD_FIELDS = [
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

# ── LinkedIn Actor field name → our standard schema ───────────────────
# harvestapi/linkedin-profile-search commonly returns these keys:
FIELD_MAP = {
    # Full name / person
    "fullName":             "contact_person",
    "full_name":            "contact_person",
    "name":                 "contact_person",
    "firstName":            "_first_name",   # will be merged
    "lastName":             "_last_name",    # will be merged
    "first_name":           "_first_name",
    "last_name":            "_last_name",

    # Job title / designation
    "headline":             "designation",
    "title":                "designation",
    "jobTitle":             "designation",
    "job_title":            "designation",
    "position":             "designation",
    "currentTitle":         "designation",

    # LinkedIn profile URL
    "profileUrl":           "acc_linkedin",
    "profile_url":          "acc_linkedin",
    "linkedinUrl":          "acc_linkedin",
    "linkedin_url":         "acc_linkedin",
    "url":                  "acc_linkedin",
    "publicUrl":            "acc_linkedin",

    # Location
    "location":             "_location",     # will be parsed into city + country
    "locationName":         "_location",
    "country":              "country",
    "city":                 "city",
    "geo":                  "_location",
    "countryCode":          "_country_code", # fallback

    # Company
    "companyName":          "company",
    "company_name":         "company",
    "company":              "company",
    "currentCompanyName":   "company",
    "currentCompany":       "company",
    "employer":             "company",
    "organizationName":     "company",

    # Company website
    "companyWebsite":       "website",
    "company_website":      "website",
    "website":              "website",
    "companyUrl":           "website",
    "websiteUrl":           "website",
    "companyDomain":        "website",

    # Company head count / size
    "companySize":          "head_count",
    "company_size":         "head_count",
    "employeeCount":        "head_count",
    "numberOfEmployees":    "head_count",
    "headCount":            "head_count",
    "staffCount":           "head_count",
    "companySizeRange":     "head_count",

    # Contact
    "email":                "email",
    "emailAddress":         "email",
    "phone":                "mobile_no",
    "phoneNumber":          "mobile_no",
    "mobile":               "mobile_no",
    "mobileNumber":         "mobile_no",
}

# ── Staffing / Resource Management industry keywords (for filtering) ───
STAFFING_KEYWORDS = [
    "staffing", "staff augmentation", "recruitment", "recruiting",
    "talent", "workforce", "manpower", "outsourcing", "msp",
    "managed service", "it consulting", "offshore development",
    "dedicated development", "contract staffing", "resource management",
]


class DataFormatterSkill:
    """Normalize raw LinkedIn profile actor records to standard schema."""

    def format_batch(self, raw_records: list[dict]) -> list[dict]:
        """Format a list of raw records. Skips invalid ones."""
        formatted = []
        skipped = 0
        for record in raw_records:
            result = self._format_record(record)
            if result:
                formatted.append(result)
            else:
                skipped += 1
        log.info(f"✅ Formatted {len(formatted)} records | Skipped {skipped} invalid")
        return formatted

    def _format_record(self, raw: dict[str, Any]) -> dict | None:
        """Map one raw LinkedIn record to standard schema."""
        out: dict[str, Any] = {f: "" for f in STANDARD_FIELDS}
        temp: dict[str, str] = {}  # for intermediate fields

        for raw_key, raw_val in raw.items():
            std_key = FIELD_MAP.get(raw_key)
            if not std_key:
                continue
            cleaned = self._clean_value(raw_val)
            if not cleaned:
                continue

            if std_key.startswith("_"):
                # Store temp fields (first_name, last_name, location, etc.)
                temp[std_key] = cleaned
            elif not out.get(std_key):
                out[std_key] = cleaned

        # ── Build contact_person from first + last name if needed ──────
        if not out["contact_person"]:
            first = temp.get("_first_name", "")
            last = temp.get("_last_name", "")
            if first or last:
                out["contact_person"] = f"{first} {last}".strip()

        # ── Parse city + country from location string if needed ────────
        if temp.get("_location"):
            city, country = self._parse_location(temp["_location"])
            if not out["city"] and city:
                out["city"] = city
            if not out["country"] and country:
                out["country"] = country

        # ── Ensure website has a scheme ────────────────────────────────
        if out["website"]:
            out["website"] = self.clean_url(out["website"])

        # ── Ensure LinkedIn URL is clean ───────────────────────────────
        if out["acc_linkedin"]:
            out["acc_linkedin"] = self.clean_url(out["acc_linkedin"])

        # ── Validate: must have at minimum a name ──────────────────────
        if not out["contact_person"]:
            return None

        return out

    def _clean_value(self, val: Any) -> str:
        """Convert value to clean string."""
        if val is None:
            return ""
        if isinstance(val, list):
            val = val[0] if val else ""
        if isinstance(val, dict):
            for k in ("value", "text", "name", "url", "label"):
                if k in val:
                    return str(val[k]).strip()
            return ""
        return str(val).strip()

    def _parse_location(self, location: str) -> tuple[str, str]:
        """
        Parse 'City, Country' or 'City, State, Country' strings.
        Returns (city, country).
        """
        parts = [p.strip() for p in location.split(",")]
        if len(parts) >= 2:
            return parts[0], parts[-1]
        if len(parts) == 1:
            return "", parts[0]
        return "", ""

    def is_staffing_company(self, company_name: str, industry: str = "", description: str = "") -> bool:
        """
        Return True if the company appears to be in the staffing/resource industry.
        Checks company name, industry label, and description.
        """
        combined = f"{company_name} {industry} {description}".lower()
        return any(kw in combined for kw in STAFFING_KEYWORDS)

    def clean_phone(self, phone: str) -> str:
        """Strip non-numeric chars, keep + prefix."""
        if not phone:
            return ""
        cleaned = re.sub(r"[^\d+\-\s]", "", phone).strip()
        return cleaned

    def clean_email(self, email: str) -> str:
        """Validate basic email format."""
        if not email:
            return ""
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        return email.strip() if re.match(pattern, email.strip()) else ""

    def clean_url(self, url: str) -> str:
        """Ensure URL has http scheme."""
        if not url:
            return ""
        url = url.strip()
        if url and not url.startswith(("http://", "https://")):
            url = "https://" + url
        return url
