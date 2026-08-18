"""FastAPI exception handlers mapping domain errors to HTTP status codes.

Routers MUST NOT translate errors themselves — the registered handlers here
do that once.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from fired_up_pizza.errors import (
    AppError,
    ConflictError,
    NotFoundError,
    ValidationError,
)


def register_exception_handlers(app: FastAPI) -> None:
    """Register domain-error-to-HTTP-status mappings on the application.

    Parameters
    ----------
    app : FastAPI
    """

    @app.exception_handler(NotFoundError)
    async def _not_found(_request: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(ConflictError)
    async def _conflict(_request: Request, exc: ConflictError) -> JSONResponse:
        return JSONResponse(status_code=409, content={"detail": str(exc)})

    @app.exception_handler(ValidationError)
    async def _validation_error(
        _request: Request, exc: ValidationError
    ) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": str(exc)})

    @app.exception_handler(AppError)
    async def _app_error(_request: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(status_code=500, content={"detail": str(exc)})
