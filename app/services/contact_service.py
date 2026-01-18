from __future__ import annotations

import re
from typing import Dict, List, Optional, Sequence, Tuple

from app.models.contact import Contact
from app.storage.csv_repo import CsvRepo


DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ContactService:
    COLUMNS: Sequence[str] = (
        "id",
        "type",
        "company_name",
        "contact_name",
        "poc",
        "email",
        "address",
        "status",
        "payment_comment",
        "last_order_date",
        "delivery_date",
        "created_at",
        "updated_at",
    )

    def __init__(self, repo: CsvRepo) -> None:
        self.repo = repo

    # -------- Validation helpers --------
    @staticmethod
    def validate_type(value: str) -> Tuple[bool, str]:
        v = (value or "").strip().lower()
        if v not in ("b2b", "c2c"):
            return False, "type must be 'b2b' or 'c2c'"
        return True, v

    @staticmethod
    def validate_date_optional(value: str) -> Tuple[bool, str]:
        v = (value or "").strip()
        if v == "":
            return True, ""
        if not DATE_RE.match(v):
            return False, "date must be YYYY-MM-DD or blank"
        return True, v

    # -------- Core actions --------
    def add_contact(self, contact: Contact) -> Contact:
        self.repo.append(contact.to_row())
        return contact

    def list_contacts(self) -> List[Dict[str, str]]:
        return self.repo.read_all()

    def search(
        self,
        rows: List[Dict[str, str]],
        *,
        query: str,
        column: Optional[str] = None,
    ) -> List[Dict[str, str]]:
        q = (query or "").strip().lower()
        if not q:
            return []

        if column:
            col = column
            return [r for r in rows if q in (r.get(col, "") or "").lower()]

        # global search across all columns
        cols = list(self.COLUMNS)
        matches: List[Dict[str, str]] = []
        for r in rows:
            hay = " ".join((r.get(c, "") or "") for c in cols).lower()
            if q in hay:
                matches.append(r)
        return matches
