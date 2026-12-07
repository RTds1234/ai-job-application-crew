# tests/test_basic.py - 3 tests for the API. The crew is mocked,
# so no real Groq call happens.
from unittest.mock import patch
from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)  # a fake browser that talks to our app

# What our fake crew will return instead of calling the AI
FAKE_RESULT = {
    "skills_match": "Match score: 80/100",
    "documents": "Fake cover letter",
    "interview_prep": "Fake questions",
}

# Input long enough to pass our validation rules
VALID_BODY = {
    "resume": "Python developer with SQL and Pandas experience. " * 2,
    "job_description": "Junior AI Engineer needing Python and APIs skills.",
}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_returns_crew_result():
    # Replace run_crew (as api.py sees it) with a fake for this test only
    with patch("src.api.run_crew", return_value=FAKE_RESULT) as fake_crew:
        response = client.post("/generate", json=VALID_BODY)
    assert response.status_code == 200
    assert response.json() == FAKE_RESULT
    fake_crew.assert_called_once()  # the crew was called exactly once


def test_generate_rejects_short_resume():
    bad_body = {**VALID_BODY, "resume": "too short"}
    response = client.post("/generate", json=bad_body)
    assert response.status_code == 422  # validation error