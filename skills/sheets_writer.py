"""
skills/sheets_writer.py
────────────────────────────────────────────────────────────────────────
Skill: Google Sheets Writer
Appends structured lead records to a Google Sheet.
Handles auth via OAuth2 service account credentials.

Output columns (strict order):
  Country | City | Contact Person | Designation | Acc LinkedIn |
  Email | Website | Company | Head Count | Mobile No.
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import Any

# pyrefly: ignore [missing-import]
from google.oauth2.credentials import Credentials
# pyrefly: ignore [missing-import]
from google.oauth2 import service_account
# pyrefly: ignore [missing-import]
from google_auth_oauthlib.flow import InstalledAppFlow  
# pyrefly: ignore [missing-import]
from google.auth.transport.requests import Request
# pyrefly: ignore [missing-import]
from googleapiclient.discovery import build

from config import Config
from logger import get_logger

log = get_logger("skill.sheets")

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


class SheetsWriterSkill:
    """Appends rows to Google Sheets, auto-creating headers if needed."""

    def __init__(self):
        self.sheet_id = Config.GOOGLE_SHEET_ID
        self.tab_name = Config.SHEET_TAB_NAME
        self.headers = Config.SHEET_HEADERS
        self._service = None

    def _get_service(self):
        if self._service:
            return self._service

        creds = None
        creds_file = Path(Config.GOOGLE_CREDENTIALS_FILE)
        token_file = Path("token.json")

        # Try token.json first (OAuth2 flow)
        if token_file.exists():
            creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)

        # Refresh if expired
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        # Run OAuth2 flow if no valid creds
        if not creds or not creds.valid:
            if not creds_file.exists():
                raise FileNotFoundError(
                    f"Google credentials file not found: {creds_file}\n"
                    "Download it from Google Cloud Console → APIs → Credentials."
                )
            with open(creds_file) as f:
                creds_data = json.load(f)

            if creds_data.get("type") == "service_account":
                creds = service_account.Credentials.from_service_account_file(
                    str(creds_file), scopes=SCOPES
                )
            else:
                flow = InstalledAppFlow.from_client_secrets_file(str(creds_file), SCOPES)
                creds = flow.run_local_server(port=0)
                with open(token_file, "w") as f:
                    f.write(creds.to_json())

        self._service = build("sheets", "v4", credentials=creds)
        log.info("✅ Google Sheets service initialized")
        return self._service

    def ensure_headers(self):
        """Write header row if sheet is empty. Creates tab if missing."""
        service = self._get_service()

        spreadsheet = service.spreadsheets().get(spreadsheetId=self.sheet_id).execute()
        sheets = spreadsheet.get("sheets", [])
        sheet_titles = [s.get("properties", {}).get("title") for s in sheets]

        if self.tab_name not in sheet_titles:
            body = {
                "requests": [
                    {
                        "addSheet": {
                            "properties": {"title": self.tab_name}
                        }
                    }
                ]
            }
            service.spreadsheets().batchUpdate(
                spreadsheetId=self.sheet_id, body=body
            ).execute()
            log.info(f"📁 Created sheet tab '{self.tab_name}'")

        result = (
            service.spreadsheets()
            .values()
            .get(spreadsheetId=self.sheet_id, range=f"{self.tab_name}!A1:A1")
            .execute()
        )
        if not result.get("values"):
            self._append_rows([self.headers])
            log.info("📋 Header row written to sheet")

    def append_records(self, records: list[dict]) -> int:
        """
        Append a list of lead records to the sheet.
        Checks existing rows first — skips any (contact_person + company)
        that already exists in the sheet (deduplication guard).

        Args:
            records: List of dicts — must have all 10 required fields populated.

        Returns:
            Number of rows actually appended (excludes skipped duplicates)
        """
        self.ensure_headers()

        # ── Read existing sheet data to build dedup set ────────────────
        existing_keys = self._get_existing_keys()
        if existing_keys:
            log.info(f"   Dedup check: {len(existing_keys)} existing records in sheet")

        # ── Filter out duplicates ──────────────────────────────────────
        new_records = []
        skipped = []
        for rec in records:
            key = (
                str(rec.get("contact_person", "")).strip().lower(),
                str(rec.get("company", "")).strip().lower(),
            )
            if key in existing_keys:
                log.warning(
                    f"   ⚠️  Skipping duplicate: {rec.get('contact_person')} @ {rec.get('company')}"
                )
                skipped.append(rec)
            else:
                new_records.append(rec)
                existing_keys.add(key)  # prevent same-batch duplicates too

        if skipped:
            log.info(f"   Skipped {len(skipped)} duplicate(s) already in sheet")

        if not new_records:
            log.warning("   No new unique rows to append — all records already exist in sheet")
            return 0

        rows = [self._record_to_row(rec) for rec in new_records]
        self._append_rows(rows)
        log.info(f"✅ Appended {len(rows)} rows to Google Sheet → tab: '{self.tab_name}'")
        return len(rows)

    def _get_existing_keys(self) -> set:
        """
        Read all existing rows in the sheet and return a set of
        (contact_person_lower, company_lower) tuples for dedup checking.
        Columns: A=Country, B=City, C=Contact Person, ..., H=Company
        """
        try:
            service = self._get_service()
            result = (
                service.spreadsheets()
                .values()
                .get(
                    spreadsheetId=self.sheet_id,
                    range=f"{self.tab_name}!C:H",  # Contact Person (C) + Company (H)
                )
                .execute()
            )
            rows = result.get("values", [])
            keys = set()
            for i, row in enumerate(rows):
                if i == 0:
                    continue  # skip header row
                # C=col0, H=col5 (relative to C:H range)
                contact = row[0].strip().lower() if len(row) > 0 else ""
                company = row[5].strip().lower() if len(row) > 5 else ""
                if contact or company:
                    keys.add((contact, company))
            return keys
        except Exception as e:
            log.warning(f"Could not read existing sheet data for dedup: {e}")
            return set()

    def _record_to_row(self, record: dict[str, Any]) -> list:
        """
        Convert record dict to ordered list matching the 10 sheet headers.

        Column order:
          Country | City | Contact Person | Designation | Acc LinkedIn |
          Email | Website | Company | Head Count | Mobile No.
        """
        mobile = record.get("mobile_no", "")
        # Prefix phone numbers with ' to prevent Google Sheets from mangling them
        if mobile and str(mobile).startswith("+"):
            mobile = f"'{mobile}"

        field_map = {
            "Country":        record.get("country", ""),
            "City":           record.get("city", ""),
            "Contact Person": record.get("contact_person", ""),
            "Designation":    record.get("designation", ""),
            "Acc LinkedIn":   record.get("acc_linkedin", ""),
            "Email":          record.get("email", ""),
            "Website":        record.get("website", ""),
            "Company":        record.get("company", ""),
            "Head Count":     record.get("head_count", ""),
            "Mobile No.":     mobile,
        }
        return [field_map.get(h, "") for h in self.headers]

    def _append_rows(self, rows: list[list]) -> None:
        service = self._get_service()
        body = {"values": rows}
        service.spreadsheets().values().append(
            spreadsheetId=self.sheet_id,
            range=f"{self.tab_name}!A1",
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body=body,
        ).execute()
