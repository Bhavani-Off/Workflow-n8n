from agents.query_analyzer import query_analyzer
from agents.response_generator import response_generator

issue = """
I cannot log in to my account.
The application keeps showing an internal server error.
I have an important payment to complete.
"""

analysis = query_analyzer.analyze(issue)

response = response_generator.generate(
    issue,
    analysis
)

print("\nIssue Analysis:")
print(analysis)

print("\nAI Generated Customer Response:")
print(response)