from datetime import datetime

import pytest
from litestar.testing import TestClient

from gestion_lafab.app import create_app
from tests.fakes import ENV, Clock, FakePaheko
from tests.rapprochement_data import FORM_EXPORT, FORM_MONTH, MEMBERS

NOW = datetime(2026, 11, 10, 14, 32)

FOREIGN = [
    {"Host": "evil.example:8000"},
    {"Origin": "https://evil.example", "Referer": "https://evil.example/page"},
    {
        "Host": "evil.example",
        "Origin": "https://evil.example",
        "Sec-Fetch-Site": "cross-site",
    },
]

PAGES = [
    "/",
    "/connexion",
    "/adhesions",
    "/adhesions/lecture",
    "/initiations",
    "/initiations/lecture",
    "/initiations/rapprochement",
    "/static/datastar.js",
]


@pytest.fixture
def client():
    paheko = FakePaheko()
    paheko.members = list(MEMBERS)
    app = create_app(dict(ENV), paheko.transport(), Clock(NOW))
    with TestClient(app) as c:
        yield c


# /operations/generalites/acces
@pytest.mark.parametrize("headers", FOREIGN)
@pytest.mark.parametrize("path", PAGES)
def test_get_served_whatever_its_origin(client, headers, path):
    response = client.get(path, headers=headers)
    assert response.status_code == 200


# /operations/generalites/acces
@pytest.mark.parametrize("headers", FOREIGN)
def test_reconciliation_served_whatever_its_origin(client, headers):
    response = client.post(
        "/initiations/rapprochement",
        data={FORM_MONTH: "2026-10"},
        files={FORM_EXPORT: ("", b"", "application/octet-stream")},
        headers=headers,
    )
    assert response.status_code == 200
    download = client.get("/initiations/rapprochement.csv", headers=headers)
    assert download.status_code == 200
