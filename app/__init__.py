from pathlib import Path

from flask import Flask, g, url_for

from .api import api_bp
from .auth import load_logged_user
from .config import Config
from .web import web_bp
from .api.models.user_model import init_db


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, template_folder="web/templates", static_folder="web/static")
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    init_db(app.config["DATABASE_PATH"])

    @app.before_request
    def _load_current_user():
        load_logged_user(app)

    @app.context_processor
    def inject_global_template_state():
        def asset_url(filename: str) -> str:
            static_file = Path(app.static_folder) / filename
            version = int(static_file.stat().st_mtime) if static_file.exists() else 1
            return url_for("static", filename=filename, v=version)

        return {
            "current_user": g.get("current_user"),
            "asset_url": asset_url,
        }

    return app
