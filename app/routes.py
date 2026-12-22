import os

import requests
from flask import flash, jsonify, redirect, render_template, url_for

from app import app
from app.forms import ImageUploadForm

REQUEST_TIMEOUT_SECONDS = 30


@app.route("/")
@app.route("/index")
def index():
    return render_template("home.html")


@app.route("/explore")
def explore():
    return render_template("explore.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/listing")
def listing():
    return render_template("listing-page.html")


@app.route("/get-listing-images")
def get_listing_images():
    """Return the listing images held in Oracle Content Management."""
    response = requests.get(
        f"{os.environ['OCM_BASE_URL']}/content/management/api/v1.1/items",
        auth=(os.environ["OCM_USER"], os.environ["OCM_PASSWORD"]),
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return jsonify(response.json().get("items", []))


@app.route("/uploadFile", methods=["GET", "POST"])
def upload_file():
    """Send an uploaded photo to the Oracle Integration Cloud scanning flow."""
    form = ImageUploadForm()
    if form.validate_on_submit():
        response = requests.post(
            os.environ["OIC_SCAN_URL"],
            data=form.file.data.read(),
            headers={"Content-Type": "application/octet-stream", "Data": "Binary"},
            auth=(os.environ["OIC_USER"], os.environ["OIC_PASSWORD"]),
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        app.logger.info("Image scan result: %s", response.text)
        flash("Photo uploaded and scanned.")
        return redirect(url_for("upload_file"))

    return render_template("upload.html", form=form)
