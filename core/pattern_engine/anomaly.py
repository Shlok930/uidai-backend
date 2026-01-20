class AnomalyEngine:
    @staticmethod
    def detect(df):
        df = df.copy()

        def flag_anomaly(x):
            if x > 50:
                return "SPIKE"
            if x < -50:
                return "DROP"
            return "NORMAL"

        df["anomaly"] = df["mom_growth_pct"].apply(flag_anomaly)
        return df
