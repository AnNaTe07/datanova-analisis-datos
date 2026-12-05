import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

load_dotenv()


def get_server_engine() -> Engine:
    """Conecta al servidor MySQL sin seleccionar una base de datos."""
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD", "")

    if not user:
        raise ValueError("Falta DB_USER en el archivo .env")

    encoded_password = quote_plus(password)
    url = f"mysql+pymysql://{user}:{encoded_password}@{host}:{port}/?charset=utf8mb4"
    return create_engine(url, pool_pre_ping=True)


def create_database(db_name: str | None = None) -> None:
    """Crea la base de datos en MySQL si todavía no existe."""
    target_db = db_name or os.getenv("DB_NAME")
    if not target_db:
        raise ValueError("Falta indicar el nombre de la base o DB_NAME en .env")

    engine = get_server_engine()
    with engine.begin() as conn:
        conn.execute(
            text(
                f"CREATE DATABASE IF NOT EXISTS `{target_db}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        )
    engine.dispose()


def get_engine() -> Engine:
    """Conecta a la base de datos configurada en DB_NAME."""
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    db_name = os.getenv("DB_NAME")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD", "")

    if not user or not db_name:
        raise ValueError("Faltan DB_USER o DB_NAME en el archivo .env")

    encoded_password = quote_plus(password)
    url = f"mysql+pymysql://{user}:{encoded_password}@{host}:{port}/{db_name}?charset=utf8mb4"
    return create_engine(url, pool_pre_ping=True)