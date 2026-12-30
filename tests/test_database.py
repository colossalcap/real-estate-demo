from unittest.mock import MagicMock, patch

import pytest

from app import database


@pytest.fixture
def connect(monkeypatch):
    monkeypatch.setenv("ORACLE_DB_USER", "demo")
    monkeypatch.setenv("ORACLE_DB_PASSWORD", "secret")
    monkeypatch.setenv("ORACLE_DB_DSN", "demo_low")
    monkeypatch.delenv("ORACLE_WALLET_DIR", raising=False)
    monkeypatch.delenv("ORACLE_WALLET_PASSWORD", raising=False)
    with patch("oracledb.connect", return_value=MagicMock()) as connect:
        yield connect


def test_connects_without_a_wallet(connect):
    database.get_connection()
    connect.assert_called_once_with(
        user="demo",
        password="secret",
        dsn="demo_low",
        config_dir=None,
        wallet_location=None,
        wallet_password=None,
    )


def test_connects_with_a_wallet(connect, monkeypatch):
    monkeypatch.setenv("ORACLE_WALLET_DIR", "/wallet")
    monkeypatch.setenv("ORACLE_WALLET_PASSWORD", "wallet-secret")
    database.get_connection()
    settings = connect.call_args.kwargs
    assert settings["config_dir"] == settings["wallet_location"] == "/wallet"
    assert settings["wallet_password"] == "wallet-secret"


def test_fetch_listings_returns_every_row(connect):
    connection = connect.return_value.__enter__.return_value
    cursor = connection.cursor.return_value.__enter__.return_value
    cursor.fetchall.return_value = [(1, "Villa")]
    assert database.fetch_listings() == [(1, "Villa")]
