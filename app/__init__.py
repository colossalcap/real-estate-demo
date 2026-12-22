import os
import secrets

from flask import Flask

app = Flask(__name__)
# Falls back to a random key, so sessions reset on restart unless one is set.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

from app import routes  # noqa: E402,F401  (registers the routes on `app`)
