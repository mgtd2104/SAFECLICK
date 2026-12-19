"""Analysis endpoint: AI-led interpretation plus deterministic rule evidence."""
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from backend.app.schemas import AnalyzeRequest, AnalyzeResponse, Indicator, Metadata
from backend.app.services import llm_client, recommendations, text_analyzer, url_analyzer
from backend.app.services.risk_scorer import MAX_SCORE, category_for, evaluate
from backend.app.utils.constants import DETECTOR_VERSION

router = APIRouter()

def analyze_payload(payload: AnalyzeRequest) -> AnalyzeResponse:
    indicators = []
    if (payload.text or "").strip():
        indicators += text_analyzer.analyze_text(payload.text)
    if (payload.url or "").strip():
        indicators += url_analyzer.analyze_url(payload.url)
    rule_score, _, ordered = evaluate(indicators)

    outcome = llm_client.assist(payload.text or "", payload.url or "", consent=payload.options.use_ai)
    assessment = outcome.assessment
    score = rule_score
    if assessment:
        # AI is the primary language/context assessment. Deterministic rule
        # score remains a safety floor so a model cannot dismiss strong evidence.
        ai_score = assessment.risk_score
        if ai_score == 0 and assessment.additional_risk:
            ai_score = min(100, rule_score + assessment.additional_risk)
        score = max(rule_score, ai_score)
        delta = max(0, score - rule_score)
        if delta:
            ordered = ordered + [Indicator(
                id="ai.context_assessment", title="AI context assessment", family="AI analysis",
                evidence=assessment.summary or "The AI model identified additional contextual risk.",
                explanation="AI assessment is combined with deterministic indicators; the model cannot reduce the rule-based safety score.",
                contribution=delta,
            )]
    category = category_for(score)
    recs = recommendations.recommendations_for(category, ordered)
    if assessment:
        recs = list(dict.fromkeys((assessment.recommendations or []) + recs))[:8]
    return AnalyzeResponse(
        score=score, category=category, indicators=ordered, recommendations=recs,
        ai_assessment=assessment,
        metadata=Metadata(
            detector_version=DETECTOR_VERSION,
            external_check_used=outcome.used,
        ),
    )

@router.post("/api/analyze", response_model=AnalyzeResponse, response_model_exclude_none=True)
async def analyze(payload: AnalyzeRequest) -> AnalyzeResponse:
    return analyze_payload(payload)

@router.get("/api/analyze", include_in_schema=False)
async def analyze_wrong_method() -> JSONResponse:
    return JSONResponse(status_code=405, content={"error": {"code": "method_not_allowed", "message": "Use POST to analyse content."}})
