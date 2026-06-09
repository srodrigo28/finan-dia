from flask import g, redirect, render_template, url_for

from .. import web_bp
from ...api.models.user_model import DEFAULT_USER_EMAIL, DEFAULT_USER_PASSWORD


@web_bp.get("/")
@web_bp.get("/login")
def show_login():
    if g.get("current_user"):
        return redirect(url_for("web.show_dashboard"))
    return render_template(
        "login.html",
        demo_email=DEFAULT_USER_EMAIL,
        demo_password=DEFAULT_USER_PASSWORD,
    )


@web_bp.get("/register")
def show_register():
    if g.get("current_user"):
        return redirect(url_for("web.show_dashboard"))
    return render_template("register.html")
