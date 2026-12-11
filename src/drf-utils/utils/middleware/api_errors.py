"""Consistent JSON error handling for API requests."""

from django.http import JsonResponse
from rest_framework.views import exception_handler as drf_exception_handler


STATUS_MESSAGES = {
    400: "Invalid request",
    401: "Authentication required",
    403: "Permission denied",
    404: "Resource not found",
    405: "Method not allowed",
    406: "Not acceptable",
    415: "Unsupported media type",
    429: "Too many requests",
    500: "Internal server error",
    501: "Not implemented",
    502: "Bad gateway",
    503: "Service unavailable",
    504: "Gateway timeout",
}


def _error_payload(message="An error occurred", errors=None):
    return {
        "success": False,
        "message": message,
        "errors": errors if errors else None,
    }


def _detail_to_errors(detail):
    """Convert DRF's ErrorDetail structures into JSON-friendly error data."""
    if isinstance(detail, dict):
        return {str(key): _detail_to_errors(value) for key, value in detail.items()}
    if isinstance(detail, (list, tuple)):
        return [_detail_to_errors(value) for value in detail]
    return str(detail)


def api_exception_handler(exc, context):
    """Return the standard API envelope for exceptions handled by DRF."""
    response = drf_exception_handler(exc, context)
    if response is None:
        return None

    detail = response.data
    message = STATUS_MESSAGES.get(response.status_code, "Request failed")
    errors = None if isinstance(detail, dict) and "detail" in detail and len(detail) == 1 else _detail_to_errors(detail)

    response.data = _error_payload(message=message, errors=errors)
    return response


class APIErrorMiddleware:
    """Convert uncaught exceptions from API routes into JSON 500 responses."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except Exception:
            if not request.path.startswith("/api/"):
                raise

            from django.conf import settings

            errors = {"detail": "Internal server error"} if settings.DEBUG else None
            return JsonResponse(
                _error_payload(message=STATUS_MESSAGES[500], errors=errors),
                status=500,
            )
