"""Oracle Autonomous Database access.

Run `python -m app.database` to check the connection and print the listings.
"""
import os
from pathlib import Path

import cx_Oracle

DEFAULT_CLIENT_DIR = (
    Path(__file__).resolve().parent.parent / "Oracle-client" / "instantclient_21_7"
)


def get_connection():
    """Open a connection using the credentials in the environment."""
    return cx_Oracle.connect(
        user=os.environ["ORACLE_DB_USER"],
        password=os.environ["ORACLE_DB_PASSWORD"],
        dsn=os.environ["ORACLE_DB_DSN"],
    )


def fetch_listings():
    """Return every row of the property listing table."""
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute('SELECT * FROM ADMIN."Property-Listing"')
            return cursor.fetchall()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    cx_Oracle.init_oracle_client(
        lib_dir=os.environ.get("ORACLE_CLIENT_DIR") or str(DEFAULT_CLIENT_DIR)
    )
    for listing in fetch_listings():
        print(listing)
