"""Environment-based configuration for NVIDIA NIM and deployment."""
from __future__ import annotations
import ipaddress
import os
from dotenv import load_dotenv

# Load local configuration without overriding deployment environment variables.
load_dotenv()
from dataclasses import dataclass
from urllib.parse import urlsplit
from backend.app.utils.constants import AI_TIMEOUT_SECONDS
_TRUTHY = frozenset({"1", "true", "yes", "on"})

def _flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in _TRUTHY

def llm_enabled() -> bool:
    return _flag("ENABLE_LLM")
def allow_private_network() -> bool:
    return _flag("LLM_ALLOW_PRIVATE_NETWORK")
@dataclass(frozen=True)
class LlmSettings:
    base_url: str
    api_key: str
    model: str
    timeout: int

def llm_settings() -> LlmSettings | None:
    base_url = os.environ.get("LLM_BASE_URL", "").strip().rstrip("/")
    model = os.environ.get("LLM_MODEL", "").strip()
    api_key = os.environ.get("NVIDIA_NIM_API_KEY", os.environ.get("LLM_API_KEY", "")).strip()
    if not (base_url and model):
        return None
    return LlmSettings(base_url, api_key, model, int(os.environ.get("LLM_TIMEOUT_SECONDS", AI_TIMEOUT_SECONDS)))

def host_is_blocked(host: str) -> bool:
    host = (host or "").strip().strip("[]").lower()
    if not host or host == "localhost" or host.endswith((".localhost", ".local", ".internal")):
        return True
    try:
        return not ipaddress.ip_address(host).is_global
    except ValueError:
        return False

def endpoint_allowed(url: str) -> bool:
    parts = urlsplit((url or "").strip())
    if parts.scheme.lower() not in {"http", "https"}:
        return False
    host = parts.hostname or ""
    if allow_private_network():
        return True
    # Public HTTPS providers only. The endpoint is operator-configured, never user-supplied.
    return parts.scheme.lower() == "https" and not host_is_blocked(host)
