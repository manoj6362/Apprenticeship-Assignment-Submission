"""Shared pytest fixtures for the Smart Expense Tracker API tests."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.main import create_app


@pytest.fixture()
def storage_file(tmp_path: Path) -> Path:
    """Provide an isolated JSON persistence file for each test."""

    return tmp_path / "expenses.json"


@pytest.fixture()
def client(storage_file: Path) -> TestClient:
    """Build a TestClient wired to an isolated storage file."""

    app = create_app(storage_file)
    with TestClient(app) as test_client:
        yield test_client
