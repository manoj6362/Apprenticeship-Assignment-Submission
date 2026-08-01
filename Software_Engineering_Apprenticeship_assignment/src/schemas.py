"""Pydantic schemas for request validation and API responses."""
from __future__ import annotations

from datetime import date as date_type
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ExpenseBase(BaseModel):
    """Shared expense fields."""

    title: str = Field(..., description="Expense title")
    amount: float = Field(..., gt=0, description="Expense amount must be positive")
    category: str = Field(..., description="Expense category")
    date: date_type = Field(..., description="Expense date in YYYY-MM-DD format")

    @field_validator("title", "category", mode="before")
    @classmethod
    def strip_and_validate_text(cls, value: object) -> str:
        """Trim whitespace and reject empty strings."""

        if not isinstance(value, str):
            raise ValueError("must be a string")

        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("must not be empty")
        return cleaned_value

    @field_validator("date")
    @classmethod
    def reject_future_dates(cls, value: date_type) -> date_type:
        """Prevent expenses from being recorded with future dates."""

        if value > date_type.today():
            raise ValueError("date cannot be in the future")
        return value


class ExpenseCreate(ExpenseBase):
    """Payload accepted by the create expense endpoint."""


class ExpenseRead(ExpenseBase):
    """Expense payload returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID


class ExpenseSummary(BaseModel):
    """Summary response used by the summary endpoint."""

    category: str | None = None
    total_expenses: float | None = None
    total: float | None = None
    count: int
