from agents.query_analyzer import query_analyzer
from agents.response_generator import response_generator
from agents.quality_reviewer import quality_reviewer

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

review = quality_reviewer.review(
    issue,
    analysis,
    response
)

print("\nAI Generated Response:")
print(response)

print("\nQuality Review:")
print(review)