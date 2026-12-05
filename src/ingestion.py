from io import StringIO 
from pathlib import Path 
import pandas as pd 
import requests 
from src.cleaning import normalize_columns 

HEADERS = {"User-Agent": "Mozilla/5.0"} 

EXCEL_FILES: dict[str, str] = { 
    "df_ventas": "Ventas.xlsx",
    "df_clientes": "Clientes.xlsx",
    "df_productos": "Productos.xlsx",
}

WEB_TABLES: dict[str, tuple[str, int]] = {  
    "df_pob": (
        "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population",
        0,
    ),
    "df_pib": (
        "https://www.worldometers.info/gdp/gdp-by-country/",
        0,
    ),
    "df_rpc": (
        "https://en.wikipedia.org/wiki/List_of_countries_by_average_wage",
        2,
    ),
}


def fetch_table(url: str, idx: int, session: requests.Session) -> pd.DataFrame:
  """Descarga una página web, extrae la tabla en `idx` y normaliza sus columnas."""
  resp = session.get(url, headers=HEADERS, timeout=15)  
  resp.raise_for_status() 
  table = pd.read_html(StringIO(resp.text))[idx] 
  return normalize_columns(table) 


def load_data(raw_dir: Path) -> dict[str, pd.DataFrame]:
  """Carga los archivos Excel locales y las tablas web en un diccionario de DataFrames."""
  data: dict[str, pd.DataFrame] = { 
      name: normalize_columns(pd.read_excel(raw_dir / fname))
      for name, fname in EXCEL_FILES.items()
  }
  with requests.Session() as session: 
    for name, (url, idx) in WEB_TABLES.items(): 
      data[name] = fetch_table(url, idx, session) 
  return data 