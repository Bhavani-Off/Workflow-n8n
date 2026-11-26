class DecisionMaker:

    def decide(self, issue, analysis, review, system_status=None):

        priority = str(
            analysis.get("priority", "Medium")
        ).lower().strip()

        category = str(
            analysis.get("category", "")
        ).lower().strip()

        # Security and fraud always require human review
        security_keywords = [
            "fraud",
            "hacked",
            "unauthorized access",
            "unauthorized transaction",
            "account compromised",
            "password stolen",
            "account takeover",
            "suspicious activity",
            "money stolen"
        ]

        if (
            category in ["security", "fraud"]
            or any(word in issue.lower() for word in security_keywords)
        ):
            return "HUMAN_REVIEW"

        # High and Critical require human review
        if priority in ["high", "critical"]:
            return "HUMAN_REVIEW"

        # Check quality review
        if review.get("needs_human", False):
            return "HUMAN_REVIEW"

        # Regenerate if response quality is insufficient
        if (
            not review.get("approved", False)
            or int(review.get("score", 0)) < 80
        ):
            return "REGENERATE"

        # Low and Medium automatically processed
        if priority in ["low", "medium"]:
            return "AUTO_REPLY"

        return "HUMAN_REVIEW"


decision_maker = DecisionMaker()