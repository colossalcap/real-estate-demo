"""Clients for the Oracle Content Management and Integration Cloud REST APIs."""
import os

import requests

REQUEST_TIMEOUT_SECONDS = 30


class ServiceNotConfigured(Exception):
    """The environment variables for an Oracle service are missing."""


class ServiceUnavailable(Exception):
    """An Oracle service could not be reached or returned an error."""


def fetch_listing_images():
    """Return the listing images held in Oracle Content Management."""
    base_url, user, password = _settings("OCM_BASE_URL", "OCM_USER", "OCM_PASSWORD")
    response = _request(
        "GET", f"{base_url}/content/management/api/v1.1/items", auth=(user, password)
    )
    try:
        return response.json().get("items", [])
    except ValueError as error:
        raise ServiceUnavailable("Content Management did not return JSON") from error


def scan_image(image):
    """Send image bytes to the Integration Cloud scanning flow and return its reply."""
    url, user, password = _settings("OIC_SCAN_URL", "OIC_USER", "OIC_PASSWORD")
    response = _request(
        "POST",
        url,
        data=image,
        headers={"Content-Type": "application/octet-stream", "Data": "Binary"},
        auth=(user, password),
    )
    return response.text


def _settings(*names):
    missing = [name for name in names if not os.environ.get(name)]
    if missing:
        raise ServiceNotConfigured(f"Missing settings: {', '.join(missing)}")
    return [os.environ[name] for name in names]


def _request(method, url, **kwargs):
    try:
        response = requests.request(method, url, timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)
        response.raise_for_status()
    except requests.RequestException as error:
        raise ServiceUnavailable(str(error)) from error
    return response
