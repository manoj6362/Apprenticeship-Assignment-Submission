# AI Notes

## Initial AI-generated files

The initial project scaffold and baseline implementation were generated with AI assistance for the following files:

- `src/main.py`
- `src/models.py`
- `src/schemas.py`
- `src/storage.py`
- `src/services.py`
- `src/routes.py`
- `src/utils.py`
- `src/expenses.json`
- `tests/conftest.py`
- `tests/test_create.py`
- `tests/test_delete.py`
- `tests/test_filter.py`
- `tests/test_summary.py`
- `README.md`
- `requirements.txt`

## Manual modifications

The implementation was then reviewed and adjusted by hand to improve clarity and testability, especially around app factory wiring, storage isolation in tests, response-shape cleanup, and structured error responses.

## Validation improvements

- Added a custom validation error handler so FastAPI returns compact JSON errors instead of the default verbose validation payload.
- Added graceful JSON file loading that handles missing, empty, and corrupted storage files without crashing.
- Used isolated temporary storage files in pytest fixtures so tests do not share state.
- Added an explicit summary response schema so the OpenAPI docs describe the endpoint more clearly.
- Verified the documented FastAPI app entry point imports correctly and exposes Swagger UI at `/docs`.

## Refactoring done

- Split responsibilities into routes, services, storage, models, schemas, and utilities.
- Kept route handlers thin and moved persistence and business logic into the service layer.
- Centralized JSON file reads and writes in the storage module.
- Removed dead helper code and tightened summary-response handling so category summaries keep the stored label when available.

## Testing performed

- Verified create, list, filter, summary, and delete flows through pytest-based API tests.
- Covered validation errors, missing-expense behavior, and storage resilience for missing, empty, and corrupted JSON files.
- Ran the full pytest suite and confirmed all tests pass.

## AI suggestions rejected

- A database-backed design was rejected because the assessment requires local JSON persistence only.
- A single-file implementation was rejected because it would make the code harder to maintain and test.
- Extra dependencies for a repository or ORM layer were rejected because they are unnecessary for the required scope.
