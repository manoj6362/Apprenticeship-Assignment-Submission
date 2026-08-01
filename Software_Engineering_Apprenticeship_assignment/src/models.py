"""Domain models for the Smart Expense Tracker API."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date as date_type
from typing import Any
from uuid import UUID, uuid4


@dataclass(slots=True, frozen=True)
class Expense:
    """Immutable expense entity used by the service and storage layers."""

    id: UUID
    title: str
    amount: float
    category: str
    date: date_type

    @classmethod
    def from_create_payload(cls, payload: Any) -> "Expense":
        """Build a new expense entity from a validated payload."""

        return cls(
            id=uuid4(),
            title=payload.title,
            amount=float(payload.amount),
            category=payload.category,
            date=payload.date,
        )

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Expense":
        """Rehydrate an expense from persisted JSON data."""

        return cls(
            id=UUID(str(data["id"])),
            title=str(data["title"]),
            amount=float(data["amount"]),
            category=str(data["category"]),
            date=date_type.fromisoformat(str(data["date"])),
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialize the expense to a JSON-friendly dictionary."""

        return {
            "id": str(self.id),
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date.isoformat(),
        }
