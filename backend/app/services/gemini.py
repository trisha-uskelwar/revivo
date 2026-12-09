
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parents[3]
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None

MODEL = "gemini-3.5-flash-lite"


def troubleshoot_product(product_name, brand, issue):

    if not client:
        raise ValueError("Gemini API key is missing. Check your .env file.")

    prompt = f"""
    You are Revivo, an AI-powered product care assistant.

    Product: {product_name}
    Brand: {brand or 'Not specified'}
    Problem: {issue}

    Provide:
    1. Possible causes.
    2. Safe preliminary checks.
    3. Recommended troubleshooting steps.
    4. When to contact a qualified technician.

    Safety requirements:
    - Never instruct users to open electrical appliances.
    - Never recommend handling live electrical components.
    - Explain uncertainty and avoid inventing manufacturer instructions.
    - Prioritize user safety.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
