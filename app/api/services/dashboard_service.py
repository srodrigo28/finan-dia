from __future__ import annotations


DASHBOARD_DATA = {
    "day": {
        "label": "Dia",
        "header_period": "Hoje",
        "line_labels": ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "23h"],
        "datasets": {
            "orcamentos": [0, 0, 0, 0, 0.2, 0.1, 0, 0, 0],
            "aguardando": [0, 0, 0, 0, 1, 0, 0, 0, 0],
            "aprovados": [0, 0, 0, 0, 2, 0, 0, 0, 0],
            "clientes": [0, 0, 0, 0, 0, 0, 0, 2, 0],
        },
        "summary": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 5, "change": "+12% vs ontem", "icon": "badge-dollar-sign"},
            {"key": "aguardando", "label": "Aguardando", "value": 3, "change": "+7% vs ontem", "icon": "clock-3"},
            {"key": "aprovados", "label": "Aprovados", "value": 8, "change": "+20% vs ontem", "icon": "circle-check-big"},
            {"key": "clientes", "label": "Clientes", "value": 12, "change": "+15% vs ontem", "icon": "users"},
        ],
        "distribution": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 5, "percentage": 22},
            {"key": "aguardando", "label": "Aguardando", "value": 3, "percentage": 13},
            {"key": "aprovados", "label": "Aprovados", "value": 8, "percentage": 35},
            {"key": "clientes", "label": "Clientes", "value": 12, "percentage": 30},
        ],
        "total_moved": {"value": "R$ 5.650,00", "change": "+8% vs ontem"},
    },
    "week": {
        "label": "Semana",
        "header_period": "Esta semana",
        "line_labels": ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"],
        "datasets": {
            "orcamentos": [2, 4, 3, 5, 6, 2, 1],
            "aguardando": [1, 2, 2, 3, 3, 2, 1],
            "aprovados": [1, 3, 4, 4, 5, 3, 2],
            "clientes": [3, 4, 5, 5, 6, 4, 3],
        },
        "summary": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 28, "change": "+18% vs semana anterior", "icon": "badge-dollar-sign"},
            {"key": "aguardando", "label": "Aguardando", "value": 14, "change": "+4% vs semana anterior", "icon": "clock-3"},
            {"key": "aprovados", "label": "Aprovados", "value": 21, "change": "+11% vs semana anterior", "icon": "circle-check-big"},
            {"key": "clientes", "label": "Clientes", "value": 37, "change": "+16% vs semana anterior", "icon": "users"},
        ],
        "distribution": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 28, "percentage": 28},
            {"key": "aguardando", "label": "Aguardando", "value": 14, "percentage": 14},
            {"key": "aprovados", "label": "Aprovados", "value": 21, "percentage": 21},
            {"key": "clientes", "label": "Clientes", "value": 37, "percentage": 37},
        ],
        "total_moved": {"value": "R$ 18.420,00", "change": "+12% vs semana anterior"},
    },
    "month": {
        "label": "Mês",
        "header_period": "Este mês",
        "line_labels": ["S1", "S2", "S3", "S4"],
        "datasets": {
            "orcamentos": [14, 18, 21, 25],
            "aguardando": [9, 11, 12, 10],
            "aprovados": [11, 15, 19, 22],
            "clientes": [18, 24, 27, 31],
        },
        "summary": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 78, "change": "+22% vs mês anterior", "icon": "badge-dollar-sign"},
            {"key": "aguardando", "label": "Aguardando", "value": 42, "change": "+6% vs mês anterior", "icon": "clock-3"},
            {"key": "aprovados", "label": "Aprovados", "value": 67, "change": "+19% vs mês anterior", "icon": "circle-check-big"},
            {"key": "clientes", "label": "Clientes", "value": 112, "change": "+24% vs mês anterior", "icon": "users"},
        ],
        "distribution": [
            {"key": "orcamentos", "label": "Orçamentos", "value": 78, "percentage": 26},
            {"key": "aguardando", "label": "Aguardando", "value": 42, "percentage": 14},
            {"key": "aprovados", "label": "Aprovados", "value": 67, "percentage": 22},
            {"key": "clientes", "label": "Clientes", "value": 112, "percentage": 38},
        ],
        "total_moved": {"value": "R$ 72.300,00", "change": "+17% vs mês anterior"},
    },
}

SERIES_COLORS = {
    "orcamentos": "#2f6bff",
    "aguardando": "#ffb11a",
    "aprovados": "#22c55e",
    "clientes": "#22d3ee",
}


def get_dashboard_payload(period: str) -> dict:
    safe_period = period if period in DASHBOARD_DATA else "day"
    payload = DASHBOARD_DATA[safe_period]
    return {
        "period": safe_period,
        "label": payload["label"],
        "header_period": payload["header_period"],
        "line_labels": payload["line_labels"],
        "datasets": payload["datasets"],
        "summary": payload["summary"],
        "distribution": payload["distribution"],
        "total_moved": payload["total_moved"],
        "colors": SERIES_COLORS,
    }
