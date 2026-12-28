from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_counter_page_renders() -> None:
    response = client.get("/counter")

    assert response.status_code == 200
    assert "Counter" in response.text
    assert ">0<" in response.text
    assert 'hx-post="/counter/increment?count=0"' in response.text
    assert 'hx-post="/counter/decrement?count=0"' in response.text
    assert 'hx-post="/counter/reset?count=0"' in response.text


def test_counter_increment() -> None:
    response = client.post("/counter/increment?count=3")

    assert response.status_code == 200
    assert ">4<" in response.text
    assert 'hx-post="/counter/increment?count=4"' in response.text


def test_counter_decrement() -> None:
    response = client.post("/counter/decrement?count=3")

    assert response.status_code == 200
    assert ">2<" in response.text
    assert 'hx-post="/counter/decrement?count=2"' in response.text


def test_counter_reset() -> None:
    response = client.post("/counter/reset?count=99")

    assert response.status_code == 200
    assert ">0<" in response.text
    assert 'hx-post="/counter/increment?count=0"' in response.text
