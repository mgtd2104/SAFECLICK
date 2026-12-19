"""Regression tests for AI-led analysis and score composition."""
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.schemas import AiAssessment, AiFinding
from backend.app.services import llm_client

client = TestClient(app)

def test_ai_assessment_can_be_primary_risk_source(monkeypatch):
    assessment = AiAssessment(
        risk_score=68,
        threat_category="phishing",
        summary="The message uses account-threat language to pressure the recipient.",
        confidence=87,
        findings=[AiFinding(title="Urgency pressure", evidence="account will be blocked", explanation="Creates pressure to act quickly.", severity="high")],
        recommendations=["Verify through the official banking app."],
    )
    monkeypatch.setattr(llm_client, "assist", lambda *args, **kwargs: llm_client.AiOutcome(True, assessment))
    response = client.post("/api/analyze", json={"text": "Your account may be blocked. Verify now.", "options": {"use_ai": True}})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] >= 68
    assert data["ai_assessment"]["threat_category"] == "phishing"
    assert data["ai_assessment"]["findings"][0]["title"] == "Urgency pressure"
    assert data["score"] == sum(item["contribution"] for item in data["indicators"])

def test_ai_cannot_reduce_strong_rule_score(monkeypatch):
    scam = "This is the CBI. A case has been filed against you. Do not tell anyone. Stay on the call and pay the verification fee now."
    baseline = client.post("/api/analyze", json={"text": scam}).json()
    low_ai = AiAssessment(risk_score=5, threat_category="unknown", summary="Low confidence.", confidence=20)
    monkeypatch.setattr(llm_client, "assist", lambda *args, **kwargs: llm_client.AiOutcome(True, low_ai))
    response = client.post("/api/analyze", json={"text": scam, "options": {"use_ai": True}})
    assert response.json()["score"] == baseline["score"]
