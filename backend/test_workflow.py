from services.support_workflow import support_workflow

issue = """
I cannot log in to my account.
The application keeps showing an internal server error.
I have an important payment to complete.
"""

result = support_workflow.process_ticket(issue)

print("\n========== FINAL WORKFLOW RESULT ==========")

print("\nDecision:")
print(result["decision"])

print("\nStatus:")
print(result["status"])

print("\nCustomer Response:")
print(result["response"])

print("\nQuality Review:")
print(result["review"])