from fastapi.testclient import TestClient

from app.checklists import PROFILES
from app.clauses import CATEGORIES
from app.main import app

client = TestClient(app)

DPA = """DATA PROCESSING AGREEMENT
1. Processing
The Processor shall process Personal Data only on documented instructions from the Controller.
2. Sub-processors
The Processor shall not engage another sub-processor without prior written authorisation.
3. Personal Data Breach
The Processor shall notify the Controller without undue delay after becoming aware of a personal data breach.
4. Return or deletion
At the end of the services the Processor shall return or delete all personal data.
"""


def checklist(text: str, profile: str) -> dict:
    response = client.post("/api/clause-checklist", json={"title": "Test", "text": text, "profile": profile})
    assert response.status_code == 200, response.text
    return response.json()["checklist"]


def test_profiles_only_reference_known_categories() -> None:
    known = {c.category_id for c in CATEGORIES}
    for profile in PROFILES.values():
        assert set(profile.expected) | set(profile.common) <= known, profile.profile_id
        assert not set(profile.expected) & set(profile.common)


def test_dpa_flags_expected_but_missing() -> None:
    result = checklist(DPA, "dpa")
    missing = set(result["expected_but_missing"])
    assert {"International data transfers", "Audit rights"} <= missing
    assert "Sub-processors" not in missing
    assert "Breach notification" not in missing
    assert "Return or deletion of data" not in missing
    assert "Processing on instructions" not in missing


def test_unreviewed_profiles_say_so() -> None:
    result = checklist(DPA, "saas_subscription")
    assert result["reviewed_by"] is None
    assert "not been reviewed by a lawyer" in result["note"]
    listed = client.get("/api/checklist-profiles").json()
    assert {p["profile_id"] for p in listed} == {"saas_subscription", "professional_services", "dpa"}
    assert all(p["reviewed"] is False for p in listed)


def test_unknown_profile_is_rejected() -> None:
    response = client.post("/api/clause-checklist", json={"text": DPA, "profile": "lease"})
    assert response.status_code == 422
