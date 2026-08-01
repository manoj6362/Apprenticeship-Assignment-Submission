"""Tests for creating expenses and validation errors."""
from __future__ import annotations

from datetime import date, timedelta
from uuid import UUID

from fastapi.testclient import TestClient


def test_create_expense_returns_201_and_persists(client: TestClient) -> None:
    """A valid expense should be created and returned."""

    payload = {
        "title": "Groceries",
        "amount": 1200,
        "category": "Food",
        "date": date.today().isoformat(),
    }

    response = client.post("/expenses", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert UUID(body["id"])
    assert body["title"] == payload["title"]
    assert body["amount"] == payload["amount"]
    assert body["category"] == payload["category"]
    assert body["date"] == payload["date"]

    list_response = client.get("/expenses")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


def test_create_expense_rejects_invalid_payloads(client: TestClient) -> None:
    """Validation should reject empty titles, negative amounts, and future dates."""

    future_date = (date.today() + timedelta(days=1)).isoformat()
    response = client.post(
        "/expenses",
        json={
            "title": "",
            "amount": -5,
            "category": "",
            "date": future_date,
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"]


def test_create_expense_rejects_missing_fields(client: TestClient) -> None:
    """Missing required fields should produce a structured validation error."""

    response = client.post("/expenses", json={"title": "Coffee"})

    assert response.status_code == 422
    assert response.json() == {"detail": "amount: Field required"}
