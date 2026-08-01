"""Business logic for the Smart Expense Tracker API."""
from __future__ import annotations

from pathlib import Path
from uuid import UUID

from . import storage
from .models import Expense
from .schemas import ExpenseCreate
from .utils import category_matches, sort_expenses_by_date, total_expense_amount


class ExpenseNotFoundError(Exception):
    """Raised when a requested expense does not exist."""


class ExpenseService:
    """Encapsulates the expense use-cases and storage interaction."""

    def __init__(self, storage_file: str | Path | None = None) -> None:
        self._storage_file = storage_file

    def create_expense(self, payload: ExpenseCreate) -> Expense:
        """Create and persist a new expense."""

        expense = Expense.from_create_payload(payload)
        expenses = storage.load_expenses(self._storage_file)
        expenses.append(expense)
        storage.save_expenses(expenses, self._storage_file)
        return expense

    def list_expenses(self, category: str | None = None, sort_by_date: bool = False) -> list[Expense]:
        """Return expenses with optional category filtering and date sorting."""

        expenses = storage.load_expenses(self._storage_file)
        if category:
            expenses = [expense for expense in expenses if category_matches(expense.category, category)]
        if sort_by_date:
            expenses = sort_expenses_by_date(expenses)
        return expenses

    def get_summary(self, category: str | None = None) -> dict[str, float | int | str]:
        """Return expense totals and counts, optionally filtered by category."""

        expenses = self.list_expenses(category=category, sort_by_date=False)
        total = total_expense_amount(expenses)
        if category:
            display_category = expenses[0].category if expenses else category.strip()
            return {
                "category": display_category,
                "total": total,
                "count": len(expenses),
            }
        return {
            "total_expenses": total,
            "count": len(expenses),
        }

    def delete_expense(self, expense_id: UUID) -> None:
        """Remove an expense from storage."""

        expenses = storage.load_expenses(self._storage_file)
        remaining_expenses = [expense for expense in expenses if expense.id != expense_id]
        if len(remaining_expenses) == len(expenses):
            raise ExpenseNotFoundError("Expense not found")
        storage.save_expenses(remaining_expenses, self._storage_file)
