from flask import Blueprint

web_bp = Blueprint("web", __name__)


from .controllers import dashboard_controller, login_controller  # noqa: E402,F401
