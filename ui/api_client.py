
"""Backend API client for SafeClick."""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request


# -----------------------------------------
# API CONFIGURATION
# -----------------------------------------

def _resolve_api_base_url() -> str:

    for var in (
        "API_BASE_URL",
        "BACKEND_URL",
        "SAFECLICK_API_URL"
    ):

        value = os.environ.get(var)

        if value:
            return value.strip().rstrip("/")

    return "https://safeclick-backend-82ii.onrender.com"


API_BASE_URL = _resolve_api_base_url()

MAX_INPUT_CHARS = 10_000

REQUEST_TIMEOUT_SECONDS = 120

MAX_ATTEMPTS = 3

RETRY_DELAY_SECONDS = 5

_RETRYABLE_STATUS_CODES = {502, 503, 504}


# -----------------------------------------
# ERROR MESSAGES
# -----------------------------------------

_CONNECTION_ERROR = (
    "Could not reach the analysis service. "
    "Check that it is running and try again."
)

_TIMEOUT_ERROR = (
    "The analysis service took too long to respond. "
    "The backend may be waking up from sleep. "
    "Please try again."
)

_GENERIC_ERROR = (
    "The analysis service returned an error. "
    "Please try again."
)

_STATUS_MESSAGES = {

    400: "The request was invalid. Please try again.",

    401: "Authentication required. Contact the administrator.",

    403: "Access forbidden. Contact the administrator.",

    404: "The analysis endpoint was not found. Check the API URL.",

    405: "The analysis service rejected the request.",

    413: "The input is too large. Shorten it and try again.",

    415: "The request format was not accepted.",

    422: "The input could not be validated.",

    500: "The analysis service encountered an internal error.",

    502: "The service is unavailable and may be waking up.",

    503: "The service is temporarily unavailable.",

    504: "The analysis service timed out."

}


# -----------------------------------------
# CUSTOM EXCEPTION
# -----------------------------------------

class AnalysisError(RuntimeError):
    """Raised when the analysis service fails."""


# -----------------------------------------
# SERVER ERROR HANDLING
# -----------------------------------------

def _server_message(
    error: urllib.error.HTTPError,
    request_url: str
) -> str:

    try:

        body = json.loads(
            error.read().decode("utf-8")
        )

        message = body["error"]["message"]

        if isinstance(message, str) and 0 < len(message) <= 300:

            return (
                f"HTTP {error.code}: {message} "
                f"(request: {request_url})"
            )

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError
    ):

        pass

    friendly = _STATUS_MESSAGES.get(
        error.code,
        _GENERIC_ERROR
    )

    return (
        f"HTTP {error.code}: {friendly} "
        f"(request: {request_url})"
    )


# -----------------------------------------
# ANALYSIS REQUEST
# -----------------------------------------

def analyze(
    text: str,
    url: str,
    use_ai: bool = False
) -> dict:

    """Send content to the SafeClick analysis backend."""

    if len(text) > MAX_INPUT_CHARS:

        raise AnalysisError(
            "Input exceeds the maximum allowed length."
        )

    if len(url) > MAX_INPUT_CHARS:

        raise AnalysisError(
            "URL exceeds the maximum allowed length."
        )

    payload = {
        "options": {
            "use_ai": use_ai
        }
    }

    if text:
        payload["text"] = text

    if url:
        payload["url"] = url

    request_url = f"{API_BASE_URL}/api/analyze"

    request = urllib.request.Request(

        request_url,

        data=json.dumps(payload).encode("utf-8"),

        headers={
            "Content-Type": "application/json"
        },

        method="POST"

    )

    last_error = None

    # Retry for backend cold starts

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:

            with urllib.request.urlopen(
                request,
                timeout=REQUEST_TIMEOUT_SECONDS
            ) as response:

                result = json.loads(
                    response.read().decode("utf-8")
                )

                if not isinstance(result, dict):

                    raise AnalysisError(
                        "Invalid response received from the analysis service."
                    )

                return result

        except urllib.error.HTTPError as error:

            last_error = error

            if (
                error.code in _RETRYABLE_STATUS_CODES
                and attempt < MAX_ATTEMPTS
            ):

                time.sleep(RETRY_DELAY_SECONDS)

                continue

            raise AnalysisError(
                _server_message(error, request_url)
            ) from error

        except TimeoutError as error:

            last_error = error

            if attempt < MAX_ATTEMPTS:

                time.sleep(RETRY_DELAY_SECONDS)

                continue

            raise AnalysisError(
                f"Timeout after {REQUEST_TIMEOUT_SECONDS}s: "
                f"{_TIMEOUT_ERROR} (request: {request_url})"
            ) from error

        except (
            urllib.error.URLError,
            OSError,
            ValueError
        ) as error:

            last_error = error

            if attempt < MAX_ATTEMPTS:

                time.sleep(RETRY_DELAY_SECONDS)

                continue

            raise AnalysisError(
                f"{_CONNECTION_ERROR} "
                f"(request: {request_url})"
            ) from error

    raise AnalysisError(
        f"Connection error after {MAX_ATTEMPTS} attempts: "
        f"{last_error}"
    )
