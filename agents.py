class PlannerAgent:
    def plan(self, query: str):
        return [
            f"theoretical background of {query}",
            f"recent advances in {query}",
            f"limitations and open problems in {query}",
        ]

class GapAgent:
    def find_gaps(self, documents):
        return [
            "Insufficient real-world evaluation",
            "Limited longitudinal studies",
            "Ethical implications underexplored",
        ]
