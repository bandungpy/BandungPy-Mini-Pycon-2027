from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_homepage_renders() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "<title>Full Stack Python</title>" in response.text


def test_homepage_links_to_counter() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert 'href="/counter"' in response.text
