"""
skills/duplicate_remover.py
────────────────────────────────────────────────────────────────────────
Skill: Duplicate Remover
Deduplicates LinkedIn lead records using composite key matching.
"""

from logger import get_logger

log = get_logger("skill.dedup")


class DuplicateRemoverSkill:
    """Remove duplicate LinkedIn lead records before writing to sheets."""

    def __init__(self):
        self._seen: set[str] = set()

    def deduplicate(self, records: list[dict]) -> list[dict]:
        """
        Remove duplicates from a list of lead records.
        Matching priority:
          1. LinkedIn profile URL (acc_linkedin) — most reliable
          2. Email address
          3. (contact_person + company) composite
        """
        unique = []
        original_count = len(records)

        for rec in records:
            key = self._make_key(rec)
            if key not in self._seen:
                self._seen.add(key)
                unique.append(rec)

        removed = original_count - len(unique)
        if removed > 0:
            log.info(f"🔁 Removed {removed} duplicate records | {len(unique)} unique remain")
        else:
            log.info(f"✅ No duplicates found — {len(unique)} records")
        return unique

    def reset(self):
        """Clear seen set (call between separate runs if needed)."""
        self._seen.clear()

    def _make_key(self, rec: dict) -> str:
        linkedin = (rec.get("acc_linkedin") or "").strip().lower()
        email = (rec.get("email") or "").strip().lower()
        name = (rec.get("contact_person") or "").strip().lower()
        company = (rec.get("company") or "").strip().lower()

        # Prefer LinkedIn URL as the most unique identifier
        if linkedin:
            return f"li:{linkedin}"
        # Email is next best unique identifier
        if email:
            return f"em:{email}"
        # Fallback: person + company combo
        return f"{name}|{company}"
