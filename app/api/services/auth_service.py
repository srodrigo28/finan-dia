import re

from flask import current_app
from sqlite3 import IntegrityError

from ..models.user_model import create_user, find_user_by_email, verify_user_password

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^\(\d{2}\)\s\d{4,5}-\d{4}$")
PASSWORD_RE = re.compile(r"^(?=.*[A-Za-z])(?=.*\d).{8,}$")
ACCOUNT_TYPES = {
    "autonomo": "Autonomo",
    "empresa": "Empresa",
    "contador": "Contador",
}


def validate_login_payload(payload: dict) -> dict:
    errors = {}
    email = str(payload.get("email", "")).strip().lower()
    password = str(payload.get("password", "")).strip()

    if not email:
        errors["email"] = "Informe seu e-mail."
    elif not EMAIL_RE.match(email):
        errors["email"] = "Informe um e-mail valido."

    if not password:
        errors["password"] = "Informe sua senha."

    return errors


def authenticate_user(email: str, password: str) -> dict | None:
    user = find_user_by_email(current_app.config["DATABASE_PATH"], email)
    if not user:
        return None

    if not verify_user_password(user, password):
        return None

    return user


def validate_register_payload(payload: dict) -> dict:
    errors = {}
    name = str(payload.get("name", "")).strip()
    phone = str(payload.get("phone", "")).strip()
    account_type = str(payload.get("account_type", "")).strip()
    email = str(payload.get("email", "")).strip().lower()
    password = str(payload.get("password", "")).strip()
    terms = bool(payload.get("terms"))

    if not name:
        errors["name"] = "Informe seu nome completo."
    elif len(name.split()) < 2:
        errors["name"] = "Informe nome e sobrenome."

    if not phone:
        errors["phone"] = "Informe seu telefone."
    elif not PHONE_RE.match(phone):
        errors["phone"] = "Use o formato (00) 00000-0000."

    if not account_type:
        errors["account_type"] = "Selecione o tipo de conta."
    elif account_type not in ACCOUNT_TYPES:
        errors["account_type"] = "Tipo de conta invalido."

    if not email:
        errors["email"] = "Informe seu e-mail."
    elif not EMAIL_RE.match(email):
        errors["email"] = "Informe um e-mail valido."

    if not password:
        errors["password"] = "Crie uma senha."
    elif not PASSWORD_RE.match(password):
        errors["password"] = "Use ao menos 8 caracteres com letra e numero."

    if not terms:
        errors["terms"] = "Voce precisa aceitar os Termos de Uso."

    return errors


def register_user(payload: dict) -> tuple[dict | None, str | None]:
    email = str(payload.get("email", "")).strip().lower()
    if find_user_by_email(current_app.config["DATABASE_PATH"], email):
        return None, "Este e-mail ja esta cadastrado."

    try:
        user = create_user(
            current_app.config["DATABASE_PATH"],
            name=str(payload.get("name", "")),
            email=email,
            password=str(payload.get("password", "")),
            phone=str(payload.get("phone", "")),
            account_type=str(payload.get("account_type", "")),
        )
    except IntegrityError:
        return None, "Este e-mail ja esta cadastrado."

    return user, None
