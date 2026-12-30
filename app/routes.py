from flask import (
    Blueprint,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    url_for,
)

from app import oracle_cloud, sample_data
from app.forms import ImageUploadForm

pages = Blueprint("pages", __name__)


@pages.route("/")
@pages.route("/index")
def index():
    return render_template(
        "home.html", listings=sample_data.LISTINGS, agents=sample_data.AGENTS
    )


@pages.route("/explore")
def explore():
    return render_template(
        "explore.html",
        # Repeated to fill the page, as there are only three sample listings.
        listings=sample_data.LISTINGS * 4,
        filters=sample_data.SEARCH_FILTERS,
        sort_options=sample_data.SORT_OPTIONS,
    )


@pages.route("/contact")
def contact():
    return render_template("contact.html", agents=sample_data.AGENTS)


@pages.route("/login")
def login():
    return render_template("login.html")


@pages.route("/signup")
def signup():
    return render_template("signup.html")


@pages.route("/get-listing-images")
def get_listing_images():
    """Return the listing images held in Oracle Content Management as JSON."""
    try:
        return jsonify(oracle_cloud.fetch_listing_images())
    except oracle_cloud.ServiceNotConfigured as error:
        current_app.logger.warning("Listing images: %s", error)
        return jsonify(error="Content Management is not configured."), 503
    except oracle_cloud.ServiceUnavailable as error:
        current_app.logger.error("Listing images: %s", error)
        return jsonify(error="Content Management is unavailable."), 502


@pages.route("/uploadFile", methods=["GET", "POST"])
def upload_file():
    """Send an uploaded photo to the Oracle Integration Cloud scanning flow."""
    form = ImageUploadForm()
    status = 200
    if form.validate_on_submit():
        try:
            result = oracle_cloud.scan_image(form.file.data.read())
        except oracle_cloud.ServiceNotConfigured as error:
            current_app.logger.warning("Image scan: %s", error)
            form.file.errors = ["Photo scanning is not set up on this server."]
            status = 503
        except oracle_cloud.ServiceUnavailable as error:
            current_app.logger.error("Image scan: %s", error)
            form.file.errors = ["The photo could not be scanned. Please try again later."]
            status = 502
        else:
            current_app.logger.info("Image scan result: %s", result)
            flash("Photo uploaded and scanned.")
            return redirect(url_for("pages.upload_file"))

    return render_template("upload.html", form=form), status


@pages.app_errorhandler(404)
def page_not_found(_error):
    return render_template("error.html", message="We couldn't find that page."), 404


@pages.app_errorhandler(413)
def upload_too_large(_error):
    limit_mb = current_app.config["MAX_CONTENT_LENGTH"] // (1024 * 1024)
    message = f"That photo is too large. The limit is {limit_mb} MB."
    return render_template("error.html", message=message), 413
