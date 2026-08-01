"""Utility helpers for expense normalization and reporting."""
from __future__ import annotations

from typing import Iterable

from .models import Expense


def category_matches(expense_category: str, requested_category: str) -> bool:
    """Perform a case-insensitive category comparison."""

    return expense_category.casefold() == requested_category.strip().casefold()


def sort_expenses_by_date(expenses: Iterable[Expense], descending: bool = False) -> list[Expense]:
    """Sort expenses by their date field."""

    return sorted(expenses, key=lambda expense: expense.date, reverse=descending)


def total_expense_amount(expenses: Iterable[Expense]) -> float:
    """Calculate the total amount for a collection of expenses."""

    return round(sum(expense.amount for expense in expenses), 2)


def validation_error_message(errors: list[dict[str, object]]) -> str:
    """Turn Pydantic validation errors into a compact JSON error message."""

    if not errors:
        return "Invalid request"

    first_error = errors[0]
    location = first_error.get("loc", ())
    field_name = ".".join(str(item) for item in location if item != "body")
    message = str(first_error.get("msg", "Invalid request"))
    if message.startswith("Value error, "):
        message = message.removeprefix("Value error, ")
    if field_name:
        return f"{field_name}: {message}"
    return message
