class TrendEngine:
    @staticmethod
    def classify(df):
        df = df.copy()

        def label_trend(x):
            if x > 5:
                return "UP"
            if x < -5:
                return "DOWN"
            return "STABLE"

        df["trend"] = df["mom_growth_pct"].apply(label_trend)
        return df
