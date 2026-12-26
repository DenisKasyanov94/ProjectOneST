import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette import status
from starlette.exceptions import HTTPException as StarletteHTTPException

from src.core.exceptions import AppError, ErrorCode

logger = logging.getLogger(__name__)

_INTERNAL_ERROR_DETAIL = "Internal server error"
_VALIDATION_ERROR_DETAIL = "Validation error"
_INVALID_JSON_DETAIL = "Invalid JSON"
_NOT_FOUND_DETAIL = "Not found"
_DEFAULT_HTTP_ERROR_DETAIL = "Request failed"

_HTTP_ERROR_DETAILS: dict[int, str] = {
    status.HTTP_400_BAD_REQUEST: "Bad request",
    status.HTTP_403_FORBIDDEN: "Forbidden",
    status.HTTP_405_METHOD_NOT_ALLOWED: "Method not allowed",
    status.HTTP_413_REQUEST_ENTITY_TOO_LARGE: "Payload too large",
    status.HTTP_415_UNSUPPORTED_MEDIA_TYPE: "Unsupported media type",
}


def _error_response(status_code: int, detail: str, code: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"detail": detail, "code": code},
    )


def _internal_error_response() -> JSONResponse:
    return _error_response(
        status.HTTP_500_INTERNAL_SERVER_ERROR,
        _INTERNAL_ERROR_DETAIL,
        ErrorCode.INTERNAL_ERROR,
    )


def _fallback_http_code(status_code: int) -> str:
    return f"http_{status_code}"


def _is_invalid_json(exc: RequestValidationError) -> bool:
    return any(error.get("type") == "json_invalid" for error in exc.errors())


async def handle_app_error(_request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, AppError):
        return _internal_error_response()
    return _error_response(exc.status_code, exc.detail, exc.code)


async def handle_request_validation_error(_request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, RequestValidationError):
        return _internal_error_response()
    if _is_invalid_json(exc):
        return _error_response(
            status.HTTP_400_BAD_REQUEST,
            _INVALID_JSON_DETAIL,
            ErrorCode.INVALID_JSON,
        )
    return _error_response(
        status.HTTP_422_UNPROCESSABLE_ENTITY,
        _VALIDATION_ERROR_DETAIL,
        ErrorCode.VALIDATION_ERROR,
    )


async def handle_http_exception(_request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, StarletteHTTPException):
        return _internal_error_response()
    if exc.status_code == status.HTTP_404_NOT_FOUND:
        return _error_response(
            status.HTTP_404_NOT_FOUND,
            _NOT_FOUND_DETAIL,
            ErrorCode.NOT_FOUND,
        )
    return _error_response(
        exc.status_code,
        _HTTP_ERROR_DETAILS.get(exc.status_code, _DEFAULT_HTTP_ERROR_DETAIL),
        _fallback_http_code(exc.status_code),
    )


async def handle_unexpected_error(_request: Request, exc: Exception) -> JSONResponse:
    logger.error("Unhandled exception", exc_info=exc)
    return _internal_error_response()


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppError, handle_app_error)
    app.add_exception_handler(RequestValidationError, handle_request_validation_error)
    app.add_exception_handler(StarletteHTTPException, handle_http_exception)
    app.add_exception_handler(Exception, handle_unexpected_error)
