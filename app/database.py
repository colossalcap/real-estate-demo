"""Oracle Autonomous Database access.

Run `python -m app.database` to check the connection and print the listings.
"""
import os

import oracledb


def get_connection():
    """Open a connection using the credentials in the environment.

    The driver connects directly, so Oracle Instant Client is not needed. The
    wallet settings only matter for databases that require mutual TLS.
    """
    wallet_dir = os.environ.get("ORACLE_WALLET_DIR") or None
    return oracledb.connect(
        user=os.environ["ORACLE_DB_USER"],
        password=os.environ["ORACLE_DB_PASSWORD"],
        dsn=os.environ["ORACLE_DB_DSN"],
        config_dir=wallet_dir,
        wallet_location=wallet_dir,
        wallet_password=os.environ.get("ORACLE_WALLET_PASSWORD") or None,
    )


def fetch_listings():
    """Return every row of the property listing table."""
    with get_connection() as connection, connection.cursor() as cursor:
        cursor.execute('SELECT * FROM ADMIN."Property-Listing"')
        return cursor.fetchall()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    for listing in fetch_listings():
        print(listing)
