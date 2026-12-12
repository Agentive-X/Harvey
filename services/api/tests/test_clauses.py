from fastapi.testclient import TestClient

from app.clauses import build_inventory, split_sections
from app.main import app

client = TestClient(app)

CONTRACT = """MASTER SUBSCRIPTION AGREEMENT
1. Term
The initial term is twelve months and will automatically renew for successive one-year renewal terms.
2. Fees
Customer shall pay all fees within thirty days of invoice.
3. Limitation of Liability
In no event shall either party's aggregate liability exceed the fees paid in the prior twelve months.
4. Governing Law
This Agreement is governed by the laws of the State of Delaware.
"""


def by_id(inventory):
    return {c.category_id: c for c in inventory.categories}


def test_split_sections_uses_numbered_and_caps_headings() -> None:
    headings = [h for h, _ in split_sections(CONTRACT)]
    assert headings == ["MASTER SUBSCRIPTION AGREEMENT", "1. Term", "2. Fees", "3. Limitation of Liability", "4. Governing Law"]


def test_inventory_locates_and_quotes_clauses() -> None:
    result = by_id(build_inventory("t", CONTRACT))
    assert result["term-renewal"].located
    assert result["liability-cap"].matches[0].section_heading == "3. Limitation of Liability"
    assert "aggregate liability" in result["liability-cap"].matches[0].excerpt
    assert result["governing-law"].located
    assert not result["indemnification"].located
    assert not result["insurance"].located


def test_excerpts_are_exact_text_from_input() -> None:
    for category in build_inventory("t", CONTRACT).categories:
        for match in category.matches:
            core = match.excerpt.strip("…")
            assert core in f"{match.section_heading} " + CONTRACT.replace("\n", " ") or core in " ".join(
                f"{h} {b}" for h, b in split_sections(CONTRACT)
            )


def test_api_inventory_and_limitations() -> None:
    response = client.post("/api/clause-inventory", json={"title": "MSA", "text": CONTRACT})
    assert response.status_code == 200
    body = response.json()
    assert body["section_count"] == 5
    assert any("not legal advice" in item for item in body["limitations"])


def test_api_rejects_short_or_binary_text() -> None:
    assert client.post("/api/clause-inventory", json={"text": "too short"}).status_code == 422
    assert client.post("/api/clause-inventory", json={"text": "x" * 50 + "\x00"}).status_code == 422


def test_synthetic_sample_inventory() -> None:
    response = client.get("/api/contracts/sample-saas/clause-inventory")
    assert response.status_code == 200
    assert response.json()["located_count"] > 0
    assert client.get("/api/contracts/missing/clause-inventory").status_code == 404
