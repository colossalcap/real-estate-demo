import io
import re
from unittest.mock import Mock, patch

import pytest

from app import app


@pytest.fixture
def client(monkeypatch):
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    for name in ("OCM_USER", "OCM_PASSWORD", "OIC_USER", "OIC_PASSWORD"):
        monkeypatch.setenv(name, "test")
    monkeypatch.setenv("OCM_BASE_URL", "https://ocm.test")
    monkeypatch.setenv("OIC_SCAN_URL", "https://oic.test/scan")
    return app.test_client()


@pytest.mark.parametrize(
    "path",
    ["/", "/index", "/explore", "/login", "/signup", "/contact", "/listing", "/uploadFile"],
)
def test_pages_load(client, path):
    assert client.get(path).status_code == 200


def test_listing_images_returns_items(client):
    items = [{"id": "1", "name": "villa.png"}]
    with patch("app.routes.requests.get", return_value=Mock(json=lambda: {"items": items})):
        response = client.get("/get-listing-images")
    assert response.get_json() == items


def test_upload_sends_image_to_scanner(client):
    with patch("app.routes.requests.post", return_value=Mock(text="ok")) as post:
        response = client.post("/uploadFile", data={"file": (io.BytesIO(b"image"), "house.png")})
    assert response.status_code == 302
    assert post.call_args.kwargs["data"] == b"image"


def test_upload_rejects_other_file_types(client):
    with patch("app.routes.requests.post") as post:
        response = client.post("/uploadFile", data={"file": (io.BytesIO(b"x"), "notes.txt")})
    assert b"Please upload a JPG or PNG image." in response.data
    post.assert_not_called()


def test_upload_rejects_oversized_files(client):
    with patch("app.routes.requests.post") as post:
        response = client.post(
            "/uploadFile", data={"file": (io.BytesIO(b"x" * (11 * 1024 * 1024)), "big.png")}
        )
    assert response.status_code == 413
    post.assert_not_called()


@pytest.mark.parametrize("path", ["/", "/explore", "/login", "/signup", "/uploadFile"])
def test_element_ids_are_unique(client, path):
    ids = re.findall(r'\bid="([^"]+)"', client.get(path).get_data(as_text=True))
    assert len(ids) == len(set(ids))
