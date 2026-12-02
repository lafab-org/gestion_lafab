import socket
import threading
import time
from datetime import datetime

import pytest
import uvicorn
from litestar.testing import TestClient

from gestion_lafab.app import create_app
from tests.fakes import ENV, LOCAL, Clock, FakePaheko
from tests.rapprochement_data import FORM_EXPORT, FORM_MONTH, MEMBERS

NOW = datetime(2026, 11, 10, 14, 32)

FOREIGN_HOSTS = [
    "evil.example",
    "evil.example:8000",
    "127.0.0.1",
    "127.0.0.1:8001",
    "localhost:8001",
    "[::1]:8000",
]
FOREIGN_ORIGINS = [
    "",
    "null",
    "https://evil.example",
    "http://localhost:3000",
    "http://127.0.0.1:8001",
    "https://127.0.0.1:8000",
]
CROSS_SITE = ["", "cross-site", "same-site", "other"]

PAGES = [
    "/",
    "/connexion",
    "/adhesions",
    "/adhesions/lecture",
    "/initiations",
    "/initiations/lecture",
    "/initiations/rapprochement",
]

REFUSED = (
    [{"Host": h} for h in FOREIGN_HOSTS]
    + [{"Origin": o} for o in FOREIGN_ORIGINS]
    + [{"Sec-Fetch-Site": v} for v in CROSS_SITE]
)
SERVED = [
    {},
    {"Host": "localhost:8000"},
    {"Origin": "http://127.0.0.1:8000"},
    {"Origin": "http://localhost:8000"},
    {"Sec-Fetch-Site": "same-origin"},
    {"Sec-Fetch-Site": "none"},
    {"Referer": "https://evil.example/page"},
    {
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-User": "?1",
    },
    {
        "Host": "127.0.0.1:8000",
        "Origin": "http://localhost:8000",
        "Sec-Fetch-Site": "same-origin",
    },
]


@pytest.fixture
def paheko():
    fake = FakePaheko()
    fake.members = list(MEMBERS)
    return fake


@pytest.fixture
def client(paheko):
    app = create_app(dict(ENV), paheko.transport(), Clock(NOW))
    with TestClient(app, base_url=LOCAL) as c:
        yield c


def reconcile(client, month):
    return client.post(
        "/initiations/rapprochement",
        data={FORM_MONTH: month},
        files={FORM_EXPORT: ("", b"", "application/octet-stream")},
    )


# /operations/generalites/hote
@pytest.mark.parametrize("host", FOREIGN_HOSTS)
@pytest.mark.parametrize("path", PAGES)
def test_foreign_host_refused(client, paheko, host, path):
    calls = paheko.calls
    response = client.get(path, headers={"Host": host})
    assert response.status_code == 403
    assert paheko.calls == calls


# /operations/generalites/hote
def test_missing_host_refused(paheko):
    app = create_app(dict(ENV, PORT="8000"), paheko.transport(), Clock(NOW))
    server = uvicorn.Server(
        uvicorn.Config(app, host="127.0.0.1", port=0, log_level="warning")
    )
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.01)
    port = server.servers[0].sockets[0].getsockname()[1]
    try:
        with socket.create_connection(("127.0.0.1", port)) as s:
            s.sendall(b"GET /connexion HTTP/1.0\r\n\r\n")
            reply = s.recv(4096)
    finally:
        server.should_exit = True
        thread.join(timeout=10)
    assert reply.startswith((b"HTTP/1.1 403", b"HTTP/1.0 403"))
    assert paheko.calls == 0


# /operations/generalites/origine
@pytest.mark.parametrize("origin", FOREIGN_ORIGINS)
@pytest.mark.parametrize("path", PAGES)
def test_foreign_origin_refused(client, paheko, origin, path):
    calls = paheko.calls
    response = client.get(path, headers={"Origin": origin})
    assert response.status_code == 403
    assert paheko.calls == calls


# /operations/generalites/intersite
@pytest.mark.parametrize("value", CROSS_SITE)
@pytest.mark.parametrize("path", PAGES)
def test_not_same_origin_refused(client, paheko, value, path):
    calls = paheko.calls
    response = client.get(path, headers={"Sec-Fetch-Site": value})
    assert response.status_code == 403
    assert paheko.calls == calls


# /operations/generalites/hote /operations/generalites/origine
# /operations/generalites/intersite
@pytest.mark.parametrize("headers", REFUSED)
def test_refused_reconciliation_changes_nothing(client, headers):
    assert reconcile(client, "2026-10").status_code == 200
    before = client.get("/initiations/rapprochement.csv")
    assert "2026-10" in before.headers["content-disposition"]
    response = client.post(
        "/initiations/rapprochement",
        data={FORM_MONTH: "2026-09"},
        files={FORM_EXPORT: ("", b"", "application/octet-stream")},
        headers=headers,
    )
    assert response.status_code == 403
    after = client.get("/initiations/rapprochement.csv")
    assert after.headers["content-disposition"] == before.headers["content-disposition"]
    assert after.content == before.content


# /operations/generalites/hote /operations/generalites/origine
# /operations/generalites/intersite
@pytest.mark.parametrize("headers", REFUSED)
def test_refused_download(client, headers):
    reconcile(client, "2026-10")
    assert (
        client.get("/initiations/rapprochement.csv", headers=headers).status_code == 403
    )


# /operations/generalites/servie
@pytest.mark.parametrize("headers", SERVED)
@pytest.mark.parametrize("path", PAGES)
def test_served(client, headers, path):
    assert client.get(path, headers=headers).status_code == 200


# /operations/generalites/servie
@pytest.mark.parametrize("headers", SERVED)
def test_served_reconciliation(client, headers):
    response = client.post(
        "/initiations/rapprochement",
        data={FORM_MONTH: "2026-10"},
        files={FORM_EXPORT: ("", b"", "application/octet-stream")},
        headers=headers,
    )
    assert response.status_code == 200
    assert (
        client.get("/initiations/rapprochement.csv", headers=headers).status_code == 200
    )


# /operations/generalites/hote /operations/generalites/origine
# /operations/generalites/servie
def test_port_follows_configuration(paheko):
    app = create_app(dict(ENV, PORT="8123"), paheko.transport(), Clock(NOW))
    with TestClient(app, base_url="http://127.0.0.1:8123") as c:
        for headers in (
            {},
            {"Host": "localhost:8123"},
            {"Origin": "http://localhost:8123"},
        ):
            assert c.get("/connexion", headers=headers).status_code == 200
        assert (
            c.get("/connexion", headers={"Host": "127.0.0.1:8000"}).status_code == 403
        )
        assert (
            c.get("/connexion", headers={"Origin": "http://127.0.0.1:8000"}).status_code
            == 403
        )
