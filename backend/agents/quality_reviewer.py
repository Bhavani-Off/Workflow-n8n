
from services.llm_service import llm_service
import json


class QualityReviewer:

    def review(self, issue: str, analysis: dict, response: str):

        prompt = f"""
        You are an expert AI customer support quality reviewer.

        CUSTOMER ISSUE:
        {issue}

        ISSUE ANALYSIS:
        {analysis}

        AI GENERATED RESPONSE:
        {response}

        Review the response based on:
        1. Accuracy
        2. Relevance
        3. Professional tone
        4. Completeness
        5. Unsupported claims

        Return ONLY valid JSON:

        {{
            "approved": true,
            "score": 90,
            "accuracy": "Good",
            "relevance": "Good",
            "tone": "Professional",
            "issues": [],
            "feedback": "Response is accurate and helpful"
        }}

        RULES:
        - Score must be between 0 and 100.
        - approved must be true only if score >= 80.
        - Reject responses containing fabricated contact details.
        - Reject responses containing fabricated payment confirmations.
        - Never assume a response is safe just because it is professionally written.
        - Do not add explanations outside JSON.
        """

        result = llm_service.generate_response(prompt)

        try:
            review = json.loads(result.strip())

        except json.JSONDecodeError:
            cleaned = (
                result.replace("```json", "")
                .replace("```", "")
                .strip()
            )
            review = json.loads(cleaned)

        # Get AI-analyzed priority
        priority = str(
            analysis.get("priority", "Medium")
        ).lower().strip()

        category = str(
            analysis.get("category", "")
        ).lower().strip()

        # Security and fraud keywords
        security_keywords = [
            "fraud",
            "hacked",
            "unauthorized access",
            "unauthorized transaction",
            "account compromised",
            "password stolen",
            "account takeover",
            "suspicious activity",
            "money stolen",
            "someone accessed my account"
        ]

        is_security_issue = (
            category in ["security", "fraud"]
            or any(
                keyword in issue.lower()
                for keyword in security_keywords
            )
        )

        # Determine human review based on priority
        review["needs_human"] = (
            priority in ["high", "critical"]
            or is_security_issue
        )

        # Validate quality score
        try:
            score = int(review.get("score", 0))
        except (ValueError, TypeError):
            score = 0

        review["score"] = max(0, min(score, 100))
        review["approved"] = (
            review.get("approved") is True
            and review["score"] >= 80
        )

        print("Quality Review:", review)

        return review


quality_reviewer = QualityReviewer()
