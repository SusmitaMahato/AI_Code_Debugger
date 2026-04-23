import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def simplify_explanation(text):
    prompt = f"""
    You are a code debugger.

    1. Find the bug
    2. Fix it
    3. Explain briefly

    Code:\n{text}"""

    response = model.generate_content(prompt)

    # print(response)
    return response.text
    