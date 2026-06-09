from datetime import datetime

from flask import g, redirect, render_template, url_for

from ...auth import login_required, logout_user
from .. import web_bp


MONTH_LABELS = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Marco",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}


@web_bp.get("/dashboard")
@login_required
def show_dashboard():
    user_name = g.current_user["name"]
    name_parts = user_name.split()
    initials = "".join(part[:1] for part in name_parts[:2]).upper()
    first_name = name_parts[0]
    today = datetime.now()
    current_date_label = f"{today.day:02d}/{MONTH_LABELS[today.month]}"
    return render_template(
        "dashboard.html",
        active_menu="dashboard",
        user_name=user_name,
        user_first_name=first_name,
        user_initials=initials,
        current_date_label=current_date_label,
    )


@web_bp.get("/logout")
def show_logout():
    logout_user()
    return redirect(url_for("web.show_login"))
