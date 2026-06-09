from flask import jsonify, request, url_for

from ...auth import login_user, logout_user
from .. import api_bp
from ..services.auth_service import (
    authenticate_user,
    register_user,
    validate_login_payload,
    validate_register_payload,
)


@api_bp.post("/auth/login")
def login():
    payload = request.get_json(silent=True) or {}
    errors = validate_login_payload(payload)

    if errors:
        return jsonify({"ok": False, "message": "Corrija os campos informados.", "errors": errors}), 400

    user = authenticate_user(payload["email"], payload["password"])
    if not user:
        return jsonify(
            {
                "ok": False,
                "message": "E-mail ou senha invalidos.",
                "errors": {"credentials": "Verifique seus dados e tente novamente."},
            }
        ), 401

    login_user(user, remember=bool(payload.get("remember", True)))

    return jsonify(
        {
            "ok": True,
            "message": f"Bem-vindo de volta, {user['name']}.",
            "data": {"email": user["email"], "name": user["name"]},
            "redirect_to": url_for("web.show_dashboard"),
        }
    )


@api_bp.post("/auth/register")
def register():
    payload = request.get_json(silent=True) or {}
    errors = validate_register_payload(payload)

    if errors:
        return jsonify({"ok": False, "message": "Corrija os campos informados.", "errors": errors}), 400

    user, error_message = register_user(payload)
    if error_message:
        return jsonify({"ok": False, "message": error_message, "errors": {"email": error_message}}), 409

    login_user(user)

    return jsonify(
        {
            "ok": True,
            "message": f"Conta criada com sucesso para {user['name']}.",
            "data": user,
            "redirect_to": url_for("web.show_dashboard"),
        }
    ), 201


@api_bp.post("/auth/logout")
def logout():
    logout_user()
    return jsonify({"ok": True, "redirect_to": url_for("web.show_login")})
