import sqlite3
from pathlib import Path

from werkzeug.security import check_password_hash, generate_password_hash

DEFAULT_USER_EMAIL = "admin@finandia.com"
DEFAULT_USER_PASSWORD = "Senha123!"
DEFAULT_USER_NAME = "Equipe FinanDia"


def _get_connection(database_path: str | Path) -> sqlite3.Connection:
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(database_path: str | Path) -> None:
    database_file = Path(database_path)
    database_file.parent.mkdir(parents=True, exist_ok=True)

    with _get_connection(database_file) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                phone TEXT,
                account_type TEXT
            )
            """
        )

        existing_columns = {
            row["name"]
            for row in connection.execute("PRAGMA table_info(users)").fetchall()
        }
        if "phone" not in existing_columns:
            connection.execute("ALTER TABLE users ADD COLUMN phone TEXT")
        if "account_type" not in existing_columns:
            connection.execute("ALTER TABLE users ADD COLUMN account_type TEXT")

        existing_user = connection.execute(
            "SELECT id FROM users WHERE email = ?",
            (DEFAULT_USER_EMAIL,),
        ).fetchone()

        if not existing_user:
            connection.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (
                    DEFAULT_USER_NAME,
                    DEFAULT_USER_EMAIL,
                    generate_password_hash(DEFAULT_USER_PASSWORD),
                ),
            )
        connection.commit()


def find_user_by_email(database_path: str | Path, email: str) -> dict | None:
    with _get_connection(database_path) as connection:
        row = connection.execute(
            "SELECT id, name, email, password_hash, phone, account_type FROM users WHERE email = ?",
            (email.lower().strip(),),
        ).fetchone()

    return dict(row) if row else None


def find_user_by_id(database_path: str | Path, user_id: int) -> dict | None:
    with _get_connection(database_path) as connection:
        row = connection.execute(
            "SELECT id, name, email, password_hash, phone, account_type FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    return dict(row) if row else None


def verify_user_password(user: dict, password: str) -> bool:
    return check_password_hash(user["password_hash"], password)


def create_user(
    database_path: str | Path,
    *,
    name: str,
    email: str,
    password: str,
    phone: str,
    account_type: str,
) -> dict:
    with _get_connection(database_path) as connection:
        cursor = connection.execute(
            """
            INSERT INTO users (name, email, password_hash, phone, account_type)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                name.strip(),
                email.lower().strip(),
                generate_password_hash(password),
                phone.strip(),
                account_type.strip(),
            ),
        )
        connection.commit()

        row = connection.execute(
            """
            SELECT id, name, email, phone, account_type
            FROM users
            WHERE id = ?
            """,
            (cursor.lastrowid,),
        ).fetchone()

    return dict(row)
