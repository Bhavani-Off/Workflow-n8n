import json
from openai import OpenAI
from config import settings


class LLMService:

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.GROQ_API_KEY,
            base_url=settings.GROQ_BASE_URL
        )

    def generate_response(self, prompt: str):

        try:
            response = self.client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3
            )

            return response.choices[0].message.content

        except Exception as error:
            raise RuntimeError(f"Groq API Error: {error}")


llm_service = LLMService()