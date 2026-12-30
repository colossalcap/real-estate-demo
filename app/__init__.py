"""Property listing demo: a Flask front end over Oracle Cloud services."""
import os
import secrets

from flask import Flask

MAX_UPLOAD_MB = 10


def create_app(config=None):
    """Build the Flask app. `config` overrides the defaults, e.g. in tests."""
    app = Flask(__name__)
    app.config.update(
        # Falls back to a random key, so sessions reset on restart unless one is set.
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        # Uploads are read into memory before being forwarded, so cap their size.
        MAX_CONTENT_LENGTH=MAX_UPLOAD_MB * 1024 * 1024,
    )
    app.config.update(config or {})

    from app.routes import pages

    app.register_blueprint(pages)
    return app
