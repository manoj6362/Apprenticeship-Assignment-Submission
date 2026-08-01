# Smart Expense Tracker API

Smart Expense Tracker API is a FastAPI-based REST service for recording, listing, filtering, summarizing, and deleting expenses. It uses a local JSON file for persistence and is designed to be easy to run, test, and extend without any database dependency.

## Features

- Create expenses with validation for title, amount, category, and date.
- List all expenses.
- Filter expenses by category using case-insensitive matching.
- Optionally sort expenses by date.
- Summarize total spend across all expenses or by category.
- Delete expenses by UUID.
- Persist data in `src/expenses.json`.
- Expose interactive API docs through FastAPI Swagger UI at `/docs`.

## Folder Structure

```text
project-root/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── storage.py
│   ├── services.py
│   ├── routes.py
│   ├── utils.py
│   └── expenses.json
└── tests/
    ├── test_create.py
    ├── test_delete.py
    ├── test_filter.py
    ├── test_summary.py
    └── conftest.py
```

## Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the server

```bash
python -m uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Swagger UI is available at `http://127.0.0.1:8000/docs`.

## Run tests

```bash
python -m pytest
```

## API Examples

### Create an expense

Request:

```bash
curl -X POST "http://127.0.0.1:8000/expenses" \
  -H "Content-Type: application/json" \
  -d '{"title":"Groceries","amount":1200,"category":"Food","date":"2026-07-31"}'
```

Response:

```json
{
  "id": "7a5e0f4d-2f63-4b3d-aeab-1e4d47f6d7f2",
  "title": "Groceries",
  "amount": 1200.0,
  "category": "Food",
  "date": "2026-07-31"
}
```

### List expenses

Request:

```bash
curl "http://127.0.0.1:8000/expenses"
```

### Filter by category

Request:

```bash
curl "http://127.0.0.1:8000/expenses?category=Food"
```

### Summary

Request:

```bash
curl "http://127.0.0.1:8000/expenses/summary"
```

Response:

```json
{
  "total_expenses": 4200.0,
  "count": 5
}
```

Category summary:

```bash
curl "http://127.0.0.1:8000/expenses/summary?category=Food"
```

Response:

```json
{
  "category": "Food",
  "total": 2500.0,
  "count": 3
}
```

### Delete an expense

Request:

```bash
curl -X DELETE "http://127.0.0.1:8000/expenses/<uuid>"
```

Response:

- `204 No Content` when the expense is deleted.
- `404 Not Found` with `{"detail":"Expense not found"}` when the ID does not exist.

## Notes

- Missing, empty, and corrupted JSON storage files are handled safely by returning an empty expense list.
- Validation errors are returned in a structured JSON format.
- Tests use isolated temporary storage files, so they run independently.
