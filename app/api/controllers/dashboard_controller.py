from flask import jsonify, request

from ...auth import api_login_required
from .. import api_bp
from ..services.dashboard_service import get_dashboard_payload


@api_bp.get("/dashboard/overview")
@api_login_required
def dashboard_overview():
    period = request.args.get("period", "day").lower()
    return jsonify({"ok": True, "data": get_dashboard_payload(period)})
