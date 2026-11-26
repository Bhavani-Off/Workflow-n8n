from services.llm_service import llm_service

response = llm_service.generate_response(
    "You are a customer support assistant. "
    "A customer says their application is not loading. "
    "Give a short and helpful response."
)

print("Groq Response:")
print(response)