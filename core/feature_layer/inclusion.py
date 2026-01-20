class InclusionEngine:
    @staticmethod
    def compute(df, value_col):
        df = df.copy()

        max_val = df[value_col].max() if df[value_col].max() > 0 else 1

        df["inclusion_gap_index"] = 1 - (df[value_col] / max_val)

        return df
