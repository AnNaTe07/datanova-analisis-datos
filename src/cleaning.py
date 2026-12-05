import re 
import unicodedata  
import pandas as pd 
_NON_ALNUM = re.compile(r"[^a-z0-9]+") 

def normalize_column_name(col: str) -> str:
  """Normaliza el nombre de una columna a snake_case sin tildes ni símbolos."""
  text = str(col).strip().lower()  
  text = unicodedata.normalize("NFD", text)  
  text = text.encode("ascii", "ignore").decode("utf-8") 
  text = _NON_ALNUM.sub("_", text) 
  return text.strip("_")


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
  """Devuelve una copia del DataFrame con todos los nombres de columnas normalizados."""
  df_clean = df.copy()  
  df_clean.columns = [normalize_column_name(c) for c in df_clean.columns]
  return df_clean


