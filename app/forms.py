from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired


class ImageUploadForm(FlaskForm):
    file = FileField(
        "Property photo",
        validators=[
            FileRequired(),
            FileAllowed(["jpg", "jpeg", "png"], "Please upload a JPG or PNG image."),
        ],
    )
