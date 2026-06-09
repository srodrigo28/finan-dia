from pathlib import Path

import pytest

from app import create_app


@pytest.fixture()
def client(tmp_path: Path):
    app = create_app(
        {
            "TESTING": True,
            "DATABASE_PATH": tmp_path / "test.sqlite3",
            "SECRET_KEY": "test-secret-key",
        }
    )
    return app.test_client()


def test_login_page_loads(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert b"Bem-vindo de volta" in response.data


def test_register_page_loads(client):
    response = client.get("/register")

    assert response.status_code == 200
    assert b"Criar minha conta" in response.data


def test_dashboard_requires_login(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_login_requires_valid_email(client):
    response = client.post("/api/auth/login", json={"email": "invalido", "password": "123"})

    assert response.status_code == 400
    assert response.get_json()["errors"]["email"] == "Informe um e-mail valido."


def test_register_requires_terms(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Maria Silva",
            "phone": "(11) 98765-4321",
            "account_type": "empresa",
            "email": "maria@empresa.com",
            "password": "Senha123",
            "terms": False,
        },
    )

    assert response.status_code == 400
    assert response.get_json()["errors"]["terms"] == "Voce precisa aceitar os Termos de Uso."


def test_register_creates_user_and_logs_in(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Joao Pereira",
            "phone": "(11) 98765-4321",
            "account_type": "autonomo",
            "email": "joao.pereira@teste.com",
            "password": "Senha123",
            "terms": True,
        },
    )

    assert response.status_code == 201
    assert response.get_json()["ok"] is True
    assert response.get_json()["redirect_to"].endswith("/dashboard")

    dashboard_response = client.get("/dashboard")
    assert dashboard_response.status_code == 200
    assert b"Dashboard" in dashboard_response.data


def test_login_accepts_seed_user_and_persists_session(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "admin@finandia.com", "password": "Senha123!"},
    )

    assert response.status_code == 200
    assert response.get_json()["ok"] is True
    assert response.get_json()["redirect_to"].endswith("/dashboard")

    with client.session_transaction() as session:
        assert session["user_id"] > 0

    dashboard_response = client.get("/dashboard")
    assert dashboard_response.status_code == 200


def test_logged_user_is_redirected_away_from_login(client):
    client.post(
        "/api/auth/login",
        json={"email": "admin@finandia.com", "password": "Senha123!"},
    )

    response = client.get("/login")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_dashboard_api_returns_mock_data_for_period(client):
    client.post(
        "/api/auth/login",
        json={"email": "admin@finandia.com", "password": "Senha123!"},
    )

    response = client.get("/api/dashboard/overview?period=week")

    assert response.status_code == 200
    payload = response.get_json()["data"]
    assert payload["period"] == "week"
    assert payload["label"] == "Semana"
    assert len(payload["summary"]) == 4
