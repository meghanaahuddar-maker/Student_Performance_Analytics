import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")
client = genai.Client(api_key=api_key)
def ask_ai(question):
    try:
        response = client.models.generate_content(
            model="models/gemini-3.5-flash",
            contents=question
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"