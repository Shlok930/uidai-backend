class InsightEngine:
    def generate(self, row, value_col):
        month = row.get("month")
        growth = row.get("mom_growth_pct", 0)
        anomaly = row.get("anomaly")
        trend = row.get("trend")

        if anomaly == "SPIKE" and growth > 40:
            return {
                "month": month,
                "type": "SPIKE",
                "message": f"{value_col} spiked by {round(growth, 2)}%",
                "category": "Migration / Demand Surge"
            }

        if anomaly == "DROP" and growth < -40:
            return {
                "month": month,
                "type": "DROP",
                "message": f"{value_col} dropped by {round(growth, 2)}%",
                "category": "Access / Disruption"
            }

        if trend == "UP" and growth > 5:
            return {
                "month": month,
                "type": "UP_TREND",
                "message": f"{value_col} growing steadily",
                "category": "Positive Adoption"
            }

        if trend == "DOWN" and growth < -5:
            return {
                "month": month,
                "type": "DOWN_TREND",
                "message": f"{value_col} declining",
                "category": "Awareness Gap"
            }

        return None
