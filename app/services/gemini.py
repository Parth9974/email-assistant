import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.ai.models import TaskExtraction
from app.ai.prompts import SYSTEM_PROMPT

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_tasks(subject: str, body: str) -> TaskExtraction:

    prompt = f"""
Subject:
{subject}

Body:
{body}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[
            SYSTEM_PROMPT,
            prompt,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TaskExtraction,
            temperature=0.2,
        ),
    )

    return response.parsed