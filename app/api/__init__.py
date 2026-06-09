from flask import Blueprint

api_bp = Blueprint("api", __name__)


from .controllers import auth_controller, dashboard_controller  # noqa: E402,F401
