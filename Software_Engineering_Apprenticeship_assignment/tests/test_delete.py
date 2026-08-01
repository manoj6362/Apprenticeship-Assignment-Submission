"""Tests for deleting expenses and not-found handling."""
from __future__ import annotations

from datetime import date
from uuid import UUID

from fastapi.testclient import TestClient


def test_delete_expense_returns_204(client: TestClient) -> None:
    """Deleting an existing expense should return 204 and remove the record."""

    create_response = client.post(
        "/expenses",
        json={
            "title": "Books",
            "amount": 45.5,
            "category": "Education",
            "date": date.today().isoformat(),
        },
    )
    expense_id = create_response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""
    assert client.get("/expenses").json() == []


def test_delete_missing_expense_returns_404(client: TestClient) -> None:
    """Deleting a non-existent expense should return a structured 404 error."""

    response = client.delete(f"/expenses/{UUID(int=1)}")

    assert response.status_code == 404
    assert response.json() == {"detail": "Expense not found"}
