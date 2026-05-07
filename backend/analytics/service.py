import pandas as pd


class AnalyticsService:
    def profile(self, df: pd.DataFrame):
        return {
            "row_count": len(df),
            "column_count": len(df.columns),
            "numeric_summary": df.describe(include="all").fillna("").to_dict(),
        }
