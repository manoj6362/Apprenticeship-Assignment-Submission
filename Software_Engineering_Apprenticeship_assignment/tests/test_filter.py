"""Tests for listing expenses, filtering, and sorting."""
from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from src import storage


def test_list_expenses_returns_all_records(client: TestClient) -> None:
    """Listing should return all persisted expenses."""

    create_payloads = [
        {
            "title": "Lunch",
            "amount": 25,
            "category": "Food",
            "date": "2026-01-02",
        },
        {
            "title": "Bus Pass",
            "amount": 90,
            "category": "Transport",
            "date": "2026-01-01",
        },
    ]

    for payload in create_payloads:
        assert client.post("/expenses", json=payload).status_code == 201

    response = client.get("/expenses")

    assert response.status_code == 200
    assert [item["title"] for item in response.json()] == ["Lunch", "Bus Pass"]


def test_filter_expenses_is_case_insensitive(client: TestClient) -> None:
    """Category filters should match regardless of case."""

    client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 25,
            "category": "Food",
            "date": "2026-01-02",
        },
    )
    client.post(
        "/expenses",
        json={
            "title": "Train",
            "amount": 40,
            "category": "Transport",
            "date": "2026-01-03",
        },
    )

    response = client.get("/expenses", params={"category": "food"})

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_list_expenses_can_sort_by_date(client: TestClient) -> None:
    """The optional sort flag should order expenses by date."""

    client.post(
        "/expenses",
        json={
            "title": "Late expense",
            "amount": 10,
            "category": "Misc",
            "date": "2026-01-03",
        },
    )
    client.post(
        "/expenses",
        json={
            "title": "Early expense",
            "amount": 10,
            "category": "Misc",
            "date": "2026-01-01",
        },
    )

    response = client.get("/expenses", params={"sort_by_date": "true"})

    assert response.status_code == 200
    assert [item["title"] for item in response.json()] == ["Early expense", "Late expense"]


def test_storage_handles_missing_empty_and_corrupted_files(tmp_path: Path) -> None:
    """The storage layer should degrade safely when the JSON file is unusable."""

    missing_file = tmp_path / "missing.json"
    empty_file = tmp_path / "empty.json"
    corrupted_file = tmp_path / "corrupted.json"

    empty_file.write_text("   ", encoding="utf-8")
    corrupted_file.write_text("not valid json", encoding="utf-8")

    assert storage.load_expenses(missing_file) == []
    assert storage.load_expenses(empty_file) == []
    assert storage.load_expenses(corrupted_file) == []
