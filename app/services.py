from app.settings import settings
from dotenv import load_dotenv
from openai import OpenAI
import os


load_dotenv()


def generate_response(messages: str) -> str:
    OPENROUTER_BASE_URL = settings.openrouter_base_url
    OPENROUTER_API_KEY = settings.openrouter_api_key

    client = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=OPENROUTER_API_KEY)
    response = client.chat.completions.create(
        model="google/gemini-3.1-flash-lite-preview",
        messages=[{"role": "user", "content": messages}],
    )

    return response.choices[0].message.content or "No response"
