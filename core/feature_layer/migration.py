class MigrationEngine:
    @staticmethod
    def compute(df, value_col):
        df = df.copy()

        if value_col not in df.columns:
            df["migration_index"] = 0
            return df

        df["migration_index"] = (
            df["mom_change"].abs() / (df[value_col] + 1)
        )

        return df
