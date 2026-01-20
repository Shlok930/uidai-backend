class ActionEngine:
    @staticmethod
    def recommend(insight):
        t = insight["type"]

        if t == "SPIKE":
            return "Deploy temporary enrolment/update centers and scale backend capacity."

        if t == "DROP":
            return "Investigate access issues, disasters, or policy bottlenecks."

        if t == "UP_TREND":
            return "Maintain current capacity and monitor closely."

        if t == "DOWN_TREND":
            return "Initiate awareness campaigns and review service coverage."

        return "No action required."
