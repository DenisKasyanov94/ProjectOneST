from enum import StrEnum


class ErrorCode(StrEnum):
    VALIDATION_ERROR = "validation_error"
    IMMUTABLE_FIELD = "immutable_field"
    INVALID_EVENT = "invalid_event"
    INVALID_URL_SCHEME = "invalid_url_scheme"
    UNSUPPORTED_FILE_TYPE = "unsupported_file_type"
    FILE_TOO_LARGE = "file_too_large"
    INVALID_JSON = "invalid_json"
    BATCH_NOT_FOUND = "batch_not_found"
    PRODUCT_NOT_FOUND = "product_not_found"
    WEBHOOK_NOT_FOUND = "webhook_not_found"
    TASK_NOT_FOUND = "task_not_found"
    WRONG_BATCH = "wrong_batch"
    ALREADY_AGGREGATED = "already_aggregated"
    BATCH_CLOSED = "batch_closed"
    NOT_FOUND = "not_found"
    CONFLICT = "conflict"
    STATE_CONFLICT = "state_conflict"
    BROKER_UNAVAILABLE = "broker_unavailable"
    STORAGE_UNAVAILABLE = "storage_unavailable"
    EXTERNAL_UNAVAILABLE = "external_unavailable"
    UPSTREAM_TIMEOUT = "upstream_timeout"
    SERVICE_UNAVAILABLE = "service_unavailable"
    INTERNAL_ERROR = "internal_error"


class AppError(Exception):
    status_code: int = 500
    code: str = ErrorCode.INTERNAL_ERROR
    detail: str = "Internal server error"

    def __init__(self, *, code: ErrorCode | None = None, detail: str | None = None) -> None:
        if code is not None:
            self.code = str(code)
        if detail is not None:
            self.detail = detail
        super().__init__(self.detail)


class ValidationError(AppError):
    status_code: int = 422
    code: str = ErrorCode.VALIDATION_ERROR
    detail: str = "Validation error"


class PayloadTooLargeError(AppError):
    status_code: int = 413
    code: str = ErrorCode.FILE_TOO_LARGE
    detail: str = "Payload too large"


class MalformedRequestError(AppError):
    status_code: int = 400
    code: str = ErrorCode.INVALID_JSON
    detail: str = "Invalid JSON"


class ResourceNotFoundError(AppError):
    status_code: int = 404
    code: str = ErrorCode.NOT_FOUND
    detail: str = "Resource not found"


class StateConflictError(AppError):
    status_code: int = 409
    code: str = ErrorCode.STATE_CONFLICT
    detail: str = "State conflict"


class ConflictError(AppError):
    status_code: int = 409
    code: str = ErrorCode.CONFLICT
    detail: str = "Conflict"


class ExternalServiceError(AppError):
    status_code: int = 502
    code: str = ErrorCode.EXTERNAL_UNAVAILABLE
    detail: str = "External service unavailable"


class UpstreamTimeoutError(AppError):
    status_code: int = 504
    code: str = ErrorCode.UPSTREAM_TIMEOUT
    detail: str = "Upstream timeout"


class InfrastructureUnavailableError(AppError):
    status_code: int = 503
    code: str = ErrorCode.SERVICE_UNAVAILABLE
    detail: str = "Service unavailable"


class InternalError(AppError):
    status_code: int = 500
    code: str = ErrorCode.INTERNAL_ERROR
    detail: str = "Internal server error"
