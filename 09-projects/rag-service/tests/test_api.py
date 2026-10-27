import pytest
from fastapi.testclient import TestClient

import app.main as main
from app.pipeline import RAGPipeline

CORPUS = {
    "refund.md": (
        "Refunds are issued within fourteen days of the initial charge. "
        "After ninety days a manual credit note is required."
    ),
    "ratelimit.md": (
        "Growth keys allow one hundred requests per second with a burst of two hundred. "
        "A rejected request returns HTTP 429 with a Retry-After header."
    ),
}


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(main.settings, "api_key", None)
    main.pipeline = RAGPipeline()
    for doc_id, text in CORPUS.items():
        main.pipeline.ingest(doc_id, text)
    return TestClient(main.app)


def test_health_reports_chunk_count(client):
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["chunks"] > 0


def test_stats_reports_configuration(client):
    body = client.get("/stats").json()
    assert body["documents"] == 2
    assert body["embedding_provider"] == "hashing"
    assert body["chunks"] > 0


def test_ingest_then_query_returns_answer_and_citations(client):
    response = client.post(
        "/query", json={"question": "Within how many days are refunds issued?"}
    )
    assert response.status_code == 200
    body = response.json()
    assert "fourteen" in body["answer"].lower()
    assert body["citations"]
    assert body["sources"]
    assert body["sources"][0]["doc_id"] == "refund.md"
    assert "total" in body["timings_ms"]


def test_query_on_unrelated_question_does_not_crash(client):
    response = client.post("/query", json={"question": "quantum chromodynamics lattice"})
    assert response.status_code == 200
    assert "answer" in response.json()


def test_search_endpoint_returns_ranked_documents(client):
    body = client.post(
        "/search", json={"question": "HTTP 429 rate limit", "top_k": 2}
    ).json()
    assert body["results"]
    assert body["results"][0]["doc_id"] == "ratelimit.md"


def test_add_document_endpoint_indexes_new_text(client):
    response = client.post(
        "/documents",
        json={"doc_id": "sso.md", "text": "SCIM provisioning runs every forty minutes."},
    )
    assert response.status_code == 200
    assert response.json()["chunks_created"] >= 1
    assert client.get("/stats").json()["documents"] == 3


def test_empty_document_is_rejected(client):
    response = client.post("/documents", json={"doc_id": "empty.md", "text": "   "})
    assert response.status_code == 422


def test_api_key_is_enforced_when_configured(client, monkeypatch):
    monkeypatch.setattr(main.settings, "api_key", "secret-key")
    assert client.post("/query", json={"question": "refunds"}).status_code == 401
    assert (
        client.post(
            "/query",
            json={"question": "refunds"},
            headers={"X-API-Key": "secret-key"},
        ).status_code
        == 200
    )
