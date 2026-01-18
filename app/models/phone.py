from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import uuid


def now_iso() -> str:
    return datetime.now().replace(microsecond=0).isoformat()


@dataclass(frozen=True)
class Phone:
    phone_id: str
    contact_id: str
    phone_number: str
    label: str
    created_at: str
    updated_at: str

    @staticmethod
    def new(contact_id: str, phone_number: str, label: str = "work") -> "Phone":
        ts = now_iso()
        return Phone(
            phone_id=str(uuid.uuid4()),
            contact_id=contact_id,
            phone_number=phone_number,
            label=label,
            created_at=ts,
            updated_at=ts,
        )
