"""API route definitions for the Smart Expense Tracker API."""
from __future__ import annotations

from collections.abc import Callable
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status

from .schemas import ExpenseCreate, ExpenseRead, ExpenseSummary
from .services import ExpenseService


def create_router(get_service: Callable[[], ExpenseService]) -> APIRouter:
    """Build an API router wired to a specific service factory."""

    router = APIRouter()

    @router.post("/expenses", response_model=ExpenseRead, status_code=status.HTTP_201_CREATED)
    def create_expense(
        payload: ExpenseCreate,
        service: ExpenseService = Depends(get_service),
    ) -> ExpenseRead:
        """Create a new expense."""

        expense = service.create_expense(payload)
        return ExpenseRead.model_validate(expense.to_dict())

    @router.get("/expenses", response_model=list[ExpenseRead])
    def list_expenses(
        category: str | None = Query(default=None),
        sort_by_date: bool = Query(default=False),
        service: ExpenseService = Depends(get_service),
    ) -> list[ExpenseRead]:
        """Return all expenses with optional filtering and sorting."""

        expenses = service.list_expenses(category=category, sort_by_date=sort_by_date)
        return [ExpenseRead.model_validate(expense.to_dict()) for expense in expenses]

    @router.get("/expenses/summary", response_model=ExpenseSummary, response_model_exclude_none=True)
    def get_summary(
        category: str | None = Query(default=None),
        service: ExpenseService = Depends(get_service),
    ) -> ExpenseSummary:
        """Return overall or category-based expense summary data."""

        return service.get_summary(category=category)

    @router.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
    def delete_expense(
        expense_id: UUID,
        service: ExpenseService = Depends(get_service),
    ) -> Response:
        """Delete an expense by its UUID."""

        service.delete_expense(expense_id)
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return router
