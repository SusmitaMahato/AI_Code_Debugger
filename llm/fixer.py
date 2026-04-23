import json
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def get_fix(code, issues):
    prompt = f"""
You are a code debugger.

Return response in this EXACT format:

FIXED_CODE:
<code here>

EXPLANATION:
<short explanation>

Code:
{code}

Issues:
{issues}

Tasks:
1. Fix the code
2. Explain what was wrong

Return ONLY valid JSON in this format:
{{
    "fixed_code": "...",
    "explanation": "..."
}}
"""

    try:
        response = model.generate_content(prompt)

        content = response.text.strip()

        # 🔥 IMPORTANT: Gemini sometimes adds extra text
        # Try to extract JSON safely
        start = content.find("{")
        end = content.rfind("}") + 1
        json_text = content[start:end]

        return json.loads(json_text)

    except Exception as e:
        return {
            "fixed_code": code,
            "explanation": f"Error: {str(e)}"
        }