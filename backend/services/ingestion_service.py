from pathlib import Path
import pandas as pd


class IngestionService:
    @staticmethod
    def load_structured(path: str) -> pd.DataFrame:
        p = Path(path)
        if p.suffix.lower() == ".csv":
            return pd.read_csv(path)
        if p.suffix.lower() in {".xlsx", ".xls"}:
            return pd.read_excel(path)
        raise ValueError("Unsupported structured file")

    @staticmethod
    def detect_schema(df: pd.DataFrame) -> dict:
        return {c: str(t) for c, t in df.dtypes.items()}
