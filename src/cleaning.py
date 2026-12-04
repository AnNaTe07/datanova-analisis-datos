import re
import unicodedata
import pandas as pd


def normalize_column_name(col: str) -> str:
    """Convierte un nombre de columna a snake_case sin tildes ni caracteres especiales."""
    text = str(col).strip().lower()
    text = unicodedata.normalize("NFD", text)
    text = text.encode("ascii", "ignore").decode("utf-8")
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normaliza los nombres de columnas de un DataFrame."""
    df_clean = df.copy()
    df_clean.columns = [normalize_column_name(c) for c in df_clean.columns]
    return df_clean


def clean_clientes(df: pd.DataFrame) -> pd.DataFrame:
    """Limpieza base para la tabla de clientes."""
    return normalize_columns(df)


def clean_productos(df: pd.DataFrame) -> pd.DataFrame:
    """Limpieza base para la tabla de productos."""
    return normalize_columns(df)


def clean_ventas(df: pd.DataFrame) -> pd.DataFrame:
    """Limpieza base para la tabla de ventas."""
    return normalize_columns(df)