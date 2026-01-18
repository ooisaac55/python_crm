from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict
import uuid


def now_iso() -> str:
    return datetime.now().replace(microsecond=0).isoformat()


@dataclass(frozen=True)
class Contact:
    id: str
    type: str
    company_name: str
    contact_name: str
    poc: str
    email: str
    address: str
    status: str
    payment_comment: str
    last_order_date: str
    delivery_date: str
    created_at: str
    updated_at: str

    @staticmethod
    def new(
        *,
        type: str,
        company_name: str,
        contact_name: str,
        poc: str = "",
        email: str = "",
        address: str = "",
        status: str = "",
        payment_comment: str = "",
        last_order_date: str = "",
        delivery_date: str = "",
    ) -> "Contact":
        ts = now_iso()
        return Contact(
            id=str(uuid.uuid4()),
            type=type,
            company_name=company_name,
            contact_name=contact_name,
            poc=poc,
            email=email,
            address=address,
            status=status,
            payment_comment=payment_comment,
            last_order_date=last_order_date,
            delivery_date=delivery_date,
            created_at=ts,
            updated_at=ts,
        )

    def to_row(self) -> Dict[str, str]:
        # CSV repository writes dict rows
        return {k: (v if v is not None else "") for k, v in asdict(self).items()}
