from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_contract_list_contains_only_fixed_synthetic_samples() -> None:
    response = client.get("/api/contracts")

    assert response.status_code == 200
    contracts = response.json()
    assert [contract["contract_id"] for contract in contracts] == [
        "sample-saas",
        "sample-services",
    ]
    assert all(contract["synthetic"] is True for contract in contracts)
    for contract in contracts:
        detail = client.get(f"/api/contracts/{contract['contract_id']}").json()
        assert contract["section_count"] == len(detail["sections"])


def test_contract_detail_returns_exact_sample_sections_and_limitations() -> None:
    response = client.get("/api/contracts/sample-saas")

    assert response.status_code == 200
    contract = response.json()
    assert contract["synthetic"] is True
    assert contract["sections"][0] == {
        "section_id": "service",
        "heading": "Service description",
        "text": (
            "This fictional sample describes a hosted workspace for "
            "demonstration records. No service is provided."
        ),
    }
    assert any("No legal interpretation" in item for item in contract["limitations"])


def test_unknown_contract_id_returns_not_found() -> None:
    response = client.get("/api/contracts/not-a-sample")

    assert response.status_code == 404
    assert response.json() == {"detail": "Synthetic sample not found."}
