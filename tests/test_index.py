from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_homepage_renders_event_information() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "<title>BandungPy Mini Pycon 2027 — Ngarumpy</title>" in response.text
    assert "Ngarumpy" in response.text
    assert "Ngarum<span>Py</span>" in response.text
    assert "26 June 2027" in response.text
    assert "BandungPy" in response.text
    assert "A little conference for big ideas." not in response.text
    assert "One day to learn something new" not in response.text


def test_homepage_has_navigation_and_contacts() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert 'href="/code-of-conduct"' in response.text
    assert 'href="https://instagram.com/bandungpy"' in response.text
    assert 'href="mailto:bandungpy@gmail.com"' in response.text
    assert "data-menu-toggle" in response.text
    assert 'aria-controls="main-navigation"' in response.text
    assert "Location & Venue" in response.text
    assert "Call for Speaker" in response.text
    assert "Talk Format" in response.text
    assert "Call for Sponsor" in response.text
    assert 'href="/#sponsors"' in response.text
    assert 'id="sponsors"' in response.text
    assert (
        'href="mailto:bandungpy@gmail.com?subject=Sponsorship%20BandungPy%20Mini%20Pycon%202027"'
        in response.text
    )
    assert "Become a sponsor" in response.text
    assert "Buy Ticket" in response.text
    assert 'href="/#tickets"' in response.text
    assert 'id="tickets"' in response.text
    assert "Contacts" in response.text
    assert "Venue coming soon" in response.text
    assert 'class="footer-brand"' not in response.text
    assert 'class="footer-coc"' not in response.text


def test_code_of_conduct_page_uses_source_text_and_has_language_toggle() -> None:
    response = client.get("/code-of-conduct")

    assert response.status_code == 200
    assert "The Short Version" in response.text
    assert (
        "We value the participation of each member of the Python community"
        in response.text
    )
    assert (
        "Kami menghargai partisipasi setiap anggota komunitas Python" in response.text
    )
    assert "data-language-toggle" in response.text
