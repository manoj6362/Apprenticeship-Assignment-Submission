"""Tests for expense summary endpoints."""
from __future__ import annotations

from fastapi.testclient import TestClient


def test_summary_returns_total_and_count(client: TestClient) -> None:
    """The general summary should include total expenses and count."""

    payloads = [
        {
            "title": "Groceries",
            "amount": 1200,
            "category": "Food",
            "date": "2026-01-01",
        },
        {
            "title": "Dinner",
            "amount": 300,
            "category": "Food",
            "date": "2026-01-02",
        },
        {
            "title": "Taxi",
            "amount": 100,
            "category": "Transport",
            "date": "2026-01-03",
        },
    ]

    for payload in payloads:
        assert client.post("/expenses", json=payload).status_code == 201

    response = client.get("/expenses/summary")

    assert response.status_code == 200
    assert response.json() == {"total_expenses": 1600.0, "count": 3}


def test_category_summary_returns_category_total_and_count(client: TestClient) -> None:
    """Category summary should aggregate only matching expenses."""

    client.post(
        "/expenses",
        json={
            "title": "Groceries",
            "amount": 1200,
            "category": "Food",
            "date": "2026-01-01",
        },
    )
    client.post(
        "/expenses",
        json={
            "title": "Dinner",
            "amount": 300,
            "category": "Food",
            "date": "2026-01-02",
        },
    )
    client.post(
        "/expenses",
        json={
            "title": "Taxi",
            "amount": 100,
            "category": "Transport",
            "date": "2026-01-03",
        },
    )

    response = client.get("/expenses/summary", params={"category": "food"})

    assert response.status_code == 200
    assert response.json() == {"category": "Food", "total": 1500.0, "count": 2}
