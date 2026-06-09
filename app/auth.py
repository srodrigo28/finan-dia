from __future__ import annotations

from functools import wraps

from flask import g, jsonify, redirect, session, url_for

from .api.models.user_model import find_user_by_id


def load_logged_user(app) -> None:
    user_id = session.get("user_id")
    g.current_user = None

    if user_id is None:
        return

    user = find_user_by_id(app.config["DATABASE_PATH"], user_id)
    if not user:
        session.clear()
        return

    g.current_user = user


def login_user(user: dict, remember: bool = True) -> None:
    session.clear()
    session["user_id"] = user["id"]
    session["remember_me"] = remember
    session.permanent = True


def logout_user() -> None:
    session.clear()


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.get("current_user") is None:
            return redirect(url_for("web.show_login"))
        return view(*args, **kwargs)

    return wrapped_view


def api_login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.get("current_user") is None:
            return jsonify({"ok": False, "message": "Sua sessao expirou. Faca login novamente."}), 401
        return view(*args, **kwargs)

    return wrapped_view
