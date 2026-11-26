from agents.query_analyzer import query_analyzer

issue = """
I cannot log in to my account.
The application keeps showing an internal server error.
I have an important payment to complete.
"""

result = query_analyzer.analyze(issue)

print("AI Query Analysis:")
print(result)