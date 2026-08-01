"""JSON file persistence for expenses."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

from .models import Expense

EXPENSES_FILE = Path(__file__).with_name("expenses.json")


def _resolve_path(file_path: str | Path | None = None) -> Path:
    """Resolve the JSON file location used for persistence."""

    if file_path is None:
        return EXPENSES_FILE
    return Path(file_path)


def load_expenses(file_path: str | Path | None = None) -> list[Expense]:
    """Load expenses from disk while handling missing or invalid files gracefully."""

    path = _resolve_path(file_path)
    if not path.exists():
        return []

    try:
        raw_content = path.read_text(encoding="utf-8").strip()
    except OSError:
        return []

    if not raw_content:
        return []

    try:
        payload = json.loads(raw_content)
    except json.JSONDecodeError:
        return []

    if not isinstance(payload, list):
        return []

    expenses: list[Expense] = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        try:
            expenses.append(Expense.from_dict(item))
        except (KeyError, TypeError, ValueError):
            continue
    return expenses


def save_expenses(expenses: Iterable[Expense], file_path: str | Path | None = None) -> None:
    """Persist expenses atomically to the JSON file."""

    path = _resolve_path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    payload = [expense.to_dict() for expense in expenses]
    temp_path = path.with_suffix(path.suffix + ".tmp")
    temp_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    temp_path.replace(path)
