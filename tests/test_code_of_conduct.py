from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_code_of_conduct_page_returns_200() -> None:
    response = client.get("/code-of-conduct")

    assert response.status_code == 200
