import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")

print("API Key loaded:", OPENAI_API_KEY[:15] if OPENAI_API_KEY else None)