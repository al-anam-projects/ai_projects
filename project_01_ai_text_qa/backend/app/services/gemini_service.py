import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API")

client = genai.Client(api_key=api_key)


def generate_response(question : str):
    
    response = client.models.generate_content(
        
        model="gemini-3.5-flash-lite",
        contents=question
    )
    
    return response.text