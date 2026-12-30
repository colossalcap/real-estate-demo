import pytest

from app import create_app

SETTINGS = {
    "OCM_BASE_URL": "https://ocm.test",
    "OCM_USER": "test",
    "OCM_PASSWORD": "test",
    "OIC_SCAN_URL": "https://oic.test/scan",
    "OIC_USER": "test",
    "OIC_PASSWORD": "test",
}


@pytest.fixture
def client(monkeypatch):
    """A test client with every Oracle service configured."""
    for name, value in SETTINGS.items():
        monkeypatch.setenv(name, value)
    return create_app({"TESTING": True, "WTF_CSRF_ENABLED": False}).test_client()


@pytest.fixture
def unconfigured_client(client, monkeypatch):
    """The same client with no Oracle settings, as in a fresh checkout."""
    for name in SETTINGS:
        monkeypatch.delenv(name)
    return client
