
from services.llm_service import llm_service


class ResponseGenerator:

    def generate(self, issue: str, analysis: dict):

        priority = str(
            analysis.get("priority", "Medium")
        ).lower()

        category = str(
            analysis.get("category", "General")
        )

        knowledge_base = """
        OKDOLLAR CUSTOMER SUPPORT KNOWLEDGE BASE

        ACCOUNT:
        - Login issue: Verify credentials and authentication.
        - OTP issue: Check network connectivity and request a new OTP.
        - KYC issue: Check submitted documents and verification status.

        TECHNICAL:
        - Application not loading: Check internet connection and restart app.
        - API issue: Check API endpoints and error logs.
        - Database issue: Verify database connectivity.
        - Server error: Check application logs and server status.

        PAYMENT:
        - Payment failure: Verify payment status before confirmation.
        - Money deducted: Do not claim a refund or reversal without verification.
        - Transaction pending: Ask customer to check transaction status.
        - Refund delay: Explain how to check refund status.

        SECURITY:
        - Fraud: Advise customer to secure their account.
        - Unauthorized access: Recommend changing credentials immediately.
        - Suspicious activity: Advise customer not to share OTP or passwords.
        """

        if priority in ["high", "critical"]:

            instructions = """
            - Generate a professional acknowledgement response.
            - Inform the customer that the issue requires priority review.
            - Explain safe immediate next steps.
            - Do not claim that the issue has been resolved.
            - Do not promise a refund or payment reversal.
            - Do not invent resolution timelines.
            - Do not ask the customer to share OTP or passwords.
            """

        else:

            instructions = """
            - Generate a short, helpful customer response.
            - Provide clear troubleshooting steps.
            - Explain possible solutions using the knowledge base.
            - Use simple and professional language.
            - Provide a useful next step if the problem continues.
            """

        prompt = f"""
        You are a professional OkDollar customer support assistant.

        CUSTOMER ISSUE:
        {issue}

        ISSUE ANALYSIS:
        {analysis}

        CATEGORY:
        {category}

        PRIORITY:
        {priority}

        KNOWLEDGE BASE:
        {knowledge_base}

        INSTRUCTIONS:
        {instructions}

        IMPORTANT:
        - Keep the response within 4-3 short sentences.
        - keep three paragraphs, each with 1-4 sentences.
        - Need line breaks between paragraphs.
        - keep the response customer-friendly and professional.
        - Avoid unnecessary explanations.
        - Clearly explain the recommended action.
        - Avoid unnecessary explanations.
        - Never invent payment or transaction status.
        - Never claim a refund has been processed without verification.
        - Never expose internal technical information.
        - Never request passwords, OTPs or PINs.
        - Address the customer's actual issue.
        - Keep the response customer-friendly.

        Return only the customer response.
        """

        return llm_service.generate_response(prompt)


response_generator = ResponseGenerator()
