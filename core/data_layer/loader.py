import pandas as pd
from pathlib import Path

class AadhaarDataLoader:
    def __init__(self):
        self.base = Path("data/raw")

    def load(self, category: str) -> pd.DataFrame:
        files = list((self.base / category).glob("*.csv"))

        if not files:
            raise ValueError(f"No CSV files found for {category}")

        df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)

        # Normalize column names (REMOVE TRAILING UNDERSCORES)
        df.columns = [c.rstrip("_") for c in df.columns]

        df["date"] = pd.to_datetime(
            df["date"],
            dayfirst=True,
            errors="coerce"
        )

        df = df.dropna(subset=["date"])
        df["month"] = df["date"].dt.to_period("M").astype(str)

        return df
