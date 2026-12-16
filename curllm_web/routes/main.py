"""Web client landing page."""

from flask import Blueprint, current_app, render_template, render_template_string
from jinja2 import TemplateNotFound

main_bp = Blueprint("main", __name__)

_FALLBACK = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>curllm web client</title>
<main>
  <h1>curllm web client</h1>
  <p>The web interface template is missing from this installation.</p>
  <p><a href="{{ url_for('health.health') }}">Check service health</a></p>
</main>
</html>"""


@main_bp.route("/")
def index():
    """Keep missing includes and rendering errors visible to operators."""
    try:
        template = current_app.jinja_env.get_template("index.html")
    except TemplateNotFound as error:
        if error.name != "index.html":
            raise
        return render_template_string(_FALLBACK)
    return render_template(template)
