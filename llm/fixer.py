import json
from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")


def get_fix(code, issues):
    prompt = f"""
You are a senior Python engineer.

Code:
{code}

Issues:
{issues}

Tasks:
1. Fix the code
2. Explain what was wrong

Return JSON:
{{
    "fixed_code": "...",
    "explanation": "..."
}}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        content = response.choices[0].message.content
        return json.loads(content)
    except:
        return {
            "fixed_code": code,
            "explanation": "Failed to parse response"
        }