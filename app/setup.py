from __future__ import annotations

import argparse
import importlib.metadata
import sqlite3
import subprocess
import sys
import venv
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
VENV_DIR = APP_DIR / ".venv"
REQUIREMENTS_FILE = APP_DIR / "requirements.txt"
DATABASE_FILE = APP_DIR / "data" / "finandia.sqlite3"


def log(message: str) -> None:
    print(f"[setup] {message}")


def get_venv_python() -> Path:
    if sys.platform.startswith("win"):
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def ensure_virtualenv() -> Path:
    venv_python = get_venv_python()
    if venv_python.exists():
        log("Ambiente virtual encontrado.")
        return venv_python

    log("Nenhum ambiente virtual encontrado. Criando .venv...")
    builder = venv.EnvBuilder(with_pip=True)
    builder.create(VENV_DIR)
    log("Ambiente virtual criado com sucesso.")
    return venv_python


def ensure_running_in_venv(venv_python: Path) -> None:
    current_python = Path(sys.executable).resolve()
    expected_python = venv_python.resolve()

    if current_python == expected_python:
        log("Ambiente virtual ativo.")
        return

    log("Ambiente virtual nao esta ativo. Reiniciando com o Python do .venv...")
    result = subprocess.run(
        [str(expected_python), str(__file__), *sys.argv[1:]],
        cwd=str(PROJECT_ROOT),
    )
    raise SystemExit(result.returncode)


def parse_requirements() -> list[tuple[str, str | None]]:
    requirements: list[tuple[str, str | None]] = []
    if not REQUIREMENTS_FILE.exists():
        log("Arquivo requirements.txt nao encontrado.")
        return requirements

    for raw_line in REQUIREMENTS_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        if "==" in line:
            package, version = line.split("==", 1)
            requirements.append((package.strip(), version.strip()))
        else:
            requirements.append((line, None))

    return requirements


def is_requirement_installed(package_name: str, expected_version: str | None) -> bool:
    try:
        installed_version = importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return False

    if expected_version is None:
        return True

    return installed_version == expected_version


def ensure_dependencies() -> None:
    missing = []
    for package_name, version in parse_requirements():
        if not is_requirement_installed(package_name, version):
            missing.append(f"{package_name}=={version}" if version else package_name)

    if not missing:
        log("Bibliotecas obrigatorias ja estao instaladas.")
        return

    log(f"Instalando dependencias ausentes: {', '.join(missing)}")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", str(REQUIREMENTS_FILE)],
        cwd=str(PROJECT_ROOT),
        check=True,
    )
    log("Dependencias instaladas com sucesso.")


def ensure_database_connection() -> None:
    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        with sqlite3.connect(DATABASE_FILE) as connection:
            connection.execute("SELECT 1")
    except sqlite3.Error:
        log("Nao foi possivel conectar ao banco de dados.")
        raise SystemExit(1)

    log("Banco de dados acessivel.")


def start_application() -> None:
    log("Iniciando a aplicacao Flask...")
    subprocess.run([sys.executable, "-m", "app.run"], cwd=str(PROJECT_ROOT), check=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepara o ambiente local e sobe o projeto Flask.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Executa apenas as verificacoes e nao inicia a aplicacao.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    venv_python = ensure_virtualenv()
    ensure_running_in_venv(venv_python)
    ensure_dependencies()
    ensure_database_connection()
    if args.check:
        log("Verificacoes concluidas com sucesso.")
        return

    start_application()


if __name__ == "__main__":
    main()
