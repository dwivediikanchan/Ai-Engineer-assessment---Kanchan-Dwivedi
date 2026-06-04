import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
DATA_PATH = BASE_DIR / "data" / "support_tickets.csv"

def load_data():
    df = pd.read_csv(DATA_PATH)

    if "created_at" in df.columns:
        df["created_at"] = pd.to_datetime(df["created_at"])

    return df
