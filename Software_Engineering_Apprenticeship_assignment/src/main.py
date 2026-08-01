"""FastAPI application entry point for the Smart Expense Tracker API."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .routes import create_router
from .services import ExpenseNotFoundError, ExpenseService
from .utils import validation_error_message

APP_TITLE = "Smart Expense Tracker API"
APP_DESCRIPTION = "A clean REST API for tracking, filtering, and summarizing personal expenses."
APP_VERSION = "1.0.0"


def create_app(storage_file: str | Path | None = None) -> FastAPI:
    """Create and configure the FastAPI application."""

    app = FastAPI(title=APP_TITLE, description=APP_DESCRIPTION, version=APP_VERSION)

    def get_service() -> ExpenseService:
        return ExpenseService(storage_file)

    @app.exception_handler(RequestValidationError)
    async def request_validation_exception_handler(
        request: Request,  # noqa: ARG001
        exc: RequestValidationError,
    ) -> JSONResponse:
        """Convert validation errors into a compact JSON error payload."""

        return JSONResponse(
            status_code=422,
            content={"detail": validation_error_message(exc.errors())},
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:  # noqa: ARG001
        """Return FastAPI HTTP errors using the required JSON shape."""

        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail},
        )

    @app.exception_handler(ExpenseNotFoundError)
    async def expense_not_found_handler(request: Request, exc: ExpenseNotFoundError) -> JSONResponse:  # noqa: ARG001
        """Map domain not-found errors to a 404 response."""

        return JSONResponse(status_code=404, content={"detail": str(exc)})

    app.include_router(create_router(get_service))
    return app


app = create_app()
