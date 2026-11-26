
import json
from services.llm_service import llm_service


class QueryAnalyzer:

    def analyze(self, issue: str):

        prompt = f"""
You are an expert AI customer support ticket analyzer
for OkDollar, Auto Transfer, Bulk Payment, MADB and MMQR applications.

Analyze the customer issue and classify it accurately.

CUSTOMER ISSUE:
{issue}

Return ONLY valid JSON:

{{
    "category": "Technical",
    "priority": "High",
    "sentiment": "Negative",
    "intent": "Application troubleshooting",
    "summary": "Customer cannot open the application"
}}

PRIORITY CLASSIFICATION RULES:

HIGH PRIORITY:
1. Application crashes, closes automatically or cannot open.
2. Money deducted but transaction failed.
3. Money transfer pending for more than 30 minutes.
4. QR payment fails with a server error.
5. Payment failures affecting financial transactions.
6. Wallet balance mismatch or payment confirmation problems.

MEDIUM PRIORITY:
1. OTP not received.
2. Login failure or invalid credentials.
3. Temporary authentication problems.
4. Minor application issues with available workarounds.
5. General account access issues.

CRITICAL PRIORITY:
1. Confirmed financial fraud.
2. Unauthorized transactions.
3. Account takeover.
4. Stolen credentials or active security threats.

LOW PRIORITY:
1. General information requests.
2. Feature explanations.
3. Basic how-to questions.
4. Minor non-blocking inconvenience.

IMPORTANT RULES:

- Application crashes or automatic closure must be HIGH.
- Money deducted but payment failed must be HIGH.
- Transfer pending beyond 30 minutes must be HIGH.
- QR payment server errors must be HIGH.
- OTP not received must be MEDIUM.
- Invalid login credentials must be MEDIUM.
- Do not classify every payment-related question as HIGH.
- Determine priority from the actual issue, not just words like urgent.
- Sentiment and priority must be classified independently.
- Never invent transaction verification results.
- Return exactly one valid JSON object.
- Do not include Markdown or explanations.

"""

        result = llm_service.generate_response(prompt)

        try:
            return json.loads(result.strip())
        except json.JSONDecodeError:
            cleaned = result.replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned)


query_analyzer = QueryAnalyzer()
