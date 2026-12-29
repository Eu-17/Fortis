"""While Fortis is running, another website must not be able to use it."""
import pytest
from fastapi.testclient import TestClient

from server.app import app

FORTIS = "http://127.0.0.1:8757"
OTHER_WEBSITE = "https://evil.example"


@pytest.fixture
def client():
    with TestClient(app, base_url=FORTIS) as c:
        yield c


def test_another_website_cannot_read_clients(client):
    reply = client.get("/engagements", headers={"Origin": OTHER_WEBSITE})
    assert reply.status_code == 403


def test_another_website_cannot_open_files(client, monkeypatch):
    opened = []  # collects the requests, so nothing really opens during the test
    monkeypatch.setattr("server.app.subprocess.Popen", opened.append)
    reply = client.post("/api/open-path", json={"path": "/"}, headers={"Origin": OTHER_WEBSITE})
    assert reply.status_code == 403
    assert opened == []


def test_a_disguised_address_is_refused(client):
    # A website can point its own address at this computer (DNS rebinding)
    reply = client.get("/engagements", headers={"Host": "evil.example:8757"})
    assert reply.status_code == 403


def test_fortis_own_page_still_works(client):
    reply = client.get("/engagements", headers={"Origin": FORTIS})
    assert reply.status_code == 200