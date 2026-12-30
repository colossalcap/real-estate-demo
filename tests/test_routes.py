import io
import re
from unittest.mock import Mock, patch

import pytest
import requests

PAGES = ["/", "/index", "/explore", "/login", "/signup", "/contact", "/uploadFile"]
UNREACHABLE = requests.ConnectionError("unreachable")


def upload(client, content=b"image", filename="house.png"):
    return client.post("/uploadFile", data={"file": (io.BytesIO(content), filename)})


@pytest.mark.parametrize("path", PAGES)
def test_pages_load_without_oracle_settings(unconfigured_client, path):
    assert unconfigured_client.get(path).status_code == 200


@pytest.mark.parametrize("path", PAGES)
def test_element_ids_are_unique(client, path):
    ids = re.findall(r'\bid="([^"]+)"', client.get(path).text)
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("path", PAGES)
def test_local_links_and_assets_exist(client, path):
    targets = set(re.findall(r'(?:href|src)="(/[^"]*)"', client.get(path).text))
    assert targets
    assert [t for t in targets if client.get(t).status_code != 200] == []


def test_explore_counts_the_listings_it_shows(client):
    page = client.get("/explore").text
    assert f"{page.count('Offers at')} listings found" in page


def test_unknown_page_shows_error_page(client):
    response = client.get("/missing")
    assert response.status_code == 404
    assert "find that page" in response.text


def test_listing_images_returns_items(client):
    items = [{"id": "1", "name": "villa.png"}]
    with patch("requests.request", return_value=Mock(json=lambda: {"items": items})) as call:
        response = client.get("/get-listing-images")
    assert response.get_json() == items
    assert call.call_args.args == ("GET", "https://ocm.test/content/management/api/v1.1/items")


def test_listing_images_reports_missing_settings(unconfigured_client):
    response = unconfigured_client.get("/get-listing-images")
    assert response.status_code == 503
    assert response.get_json() == {"error": "Content Management is not configured."}


@pytest.mark.parametrize(
    "service",
    [
        {"side_effect": UNREACHABLE},
        {"return_value": Mock(raise_for_status=Mock(side_effect=requests.HTTPError("500")))},
        {"return_value": Mock(json=Mock(side_effect=ValueError("not JSON")))},
    ],
    ids=["unreachable", "error status", "not JSON"],
)
def test_listing_images_reports_service_failure(client, service):
    with patch("requests.request", **service):
        response = client.get("/get-listing-images")
    assert response.status_code == 502
    assert response.get_json() == {"error": "Content Management is unavailable."}


def test_upload_sends_image_to_scanner(client):
    with patch("requests.request", return_value=Mock(text="ok")) as call:
        response = upload(client)
    assert response.status_code == 302
    assert call.call_args.args == ("POST", "https://oic.test/scan")
    assert call.call_args.kwargs["data"] == b"image"
    assert "Photo uploaded and scanned." in client.get("/uploadFile").text


def test_upload_reports_missing_settings(unconfigured_client):
    response = upload(unconfigured_client)
    assert response.status_code == 503
    assert "not set up on this server" in response.text


def test_upload_reports_service_failure(client):
    with patch("requests.request", side_effect=UNREACHABLE):
        response = upload(client)
    assert response.status_code == 502
    assert "could not be scanned" in response.text


def test_upload_rejects_other_file_types(client):
    with patch("requests.request") as call:
        response = upload(client, filename="notes.txt")
    assert "Please upload a JPG or PNG image." in response.text
    call.assert_not_called()


def test_upload_rejects_oversized_files(client):
    with patch("requests.request") as call:
        response = upload(client, content=b"x" * (11 * 1024 * 1024))
    assert response.status_code == 413
    assert "The limit is 10 MB." in response.text
    call.assert_not_called()
