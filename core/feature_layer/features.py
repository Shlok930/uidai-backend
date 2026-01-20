import pandas as pd

class FeatureLayer:
    @staticmethod
    def build(df: pd.DataFrame, value_col: str) -> pd.DataFrame:
        df = (
            df.groupby("month", as_index=False)[value_col]
            .sum()
            .sort_values("month")
        )

        df["prev_value"] = df[value_col].shift(1).fillna(0)
        df["mom_change"] = df[value_col] - df["prev_value"]

        df["mom_growth_pct"] = (
            df["mom_change"] / df["prev_value"].replace(0, 1)
        ) * 100

        df["inclusion_gap_index"] = (df["mom_growth_pct"] < -30).astype(int)
        df["migration_pressure_index"] = (df["mom_growth_pct"] > 60).astype(int)

        return df
