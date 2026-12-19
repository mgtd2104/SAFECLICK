"""Validated request and response models for SafeClick."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator
from backend.app.utils.constants import MAX_TEXT_CHARS, MAX_URL_CHARS

class AnalyzeOptions(BaseModel):
    model_config = ConfigDict(extra="forbid")
    use_ai: bool = False

class AnalyzeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str | None = Field(default=None, max_length=MAX_TEXT_CHARS)
    url: str | None = Field(default=None, max_length=MAX_URL_CHARS)
    options: AnalyzeOptions = Field(default_factory=AnalyzeOptions)
    @model_validator(mode="after")
    def require_text_or_url(self):
        if not (self.text or "").strip() and not (self.url or "").strip():
            raise ValueError("Provide at least one of 'text' or 'url'.")
        return self

class Indicator(BaseModel):
    id: str
    title: str
    family: str
    evidence: str
    explanation: str
    contribution: int

class AiFinding(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(max_length=100)
    evidence: str = Field(max_length=300)
    explanation: str = Field(max_length=500)
    severity: Literal["low", "medium", "high", "critical"]

class AiAssessment(BaseModel):
    """Structured, untrusted model assessment; validated before use."""
    model_config = ConfigDict(extra="forbid")
    # additional_risk keeps compatibility with earlier project tests/configs.
    additional_risk: int = Field(default=0, ge=0, le=20)
    risk_score: int = Field(default=0, ge=0, le=100)
    threat_category: Literal["phishing", "digital_arrest", "fake_app", "malicious_url", "other", "unknown"] = "unknown"
    summary: str = Field(default="", max_length=700)
    confidence: int = Field(default=0, ge=0, le=100)
    findings: list[AiFinding] = Field(default_factory=list, max_length=8)
    recommendations: list[str] = Field(default_factory=list, max_length=6)

class Metadata(BaseModel):
    detector_version: str
    external_check_used: bool = False

class AnalyzeResponse(BaseModel):
    score: int = Field(ge=0, le=100)
    category: Literal["low", "medium", "high", "critical"]
    indicators: list[Indicator] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    ai_assessment: AiAssessment | None = None
    metadata: Metadata

class ErrorDetail(BaseModel):
    code: str
    message: str
class ErrorResponse(BaseModel):
    error: ErrorDetail
def error_body(code: str, message: str) -> dict:
    return ErrorResponse(error=ErrorDetail(code=code, message=message)).model_dump()
