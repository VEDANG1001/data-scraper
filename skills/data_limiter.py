"""
skills/data_limiter.py
────────────────────────────────────────────────────────────────────────
Skill: Data Limiter
Truncates a list of records to a specific count limit.
"""

from logger import get_logger

log = get_logger("skill.data_limiter")


class DataLimiterSkill:
    """Helper skill to limit the number of records processed or written."""

    @staticmethod
    def limit_records(records: list[dict], limit: int | None) -> list[dict]:
        """
        Truncate a list of records to the specified limit count.

        Args:
            records: List of business records
            limit: Maximum number of records to return (None or <= 0 for no limit)

        Returns:
            Sliced list of records
        """
        if not limit or limit <= 0:
            return records

        if len(records) <= limit:
            return records

        log.info(f"✂️ Limiting records from {len(records)} to {limit}")
        return records[:limit]
