from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_docs_are_available():
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi_is_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "FastAPI"
