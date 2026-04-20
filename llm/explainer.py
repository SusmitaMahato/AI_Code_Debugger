from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")


def simplify_explanation(text):
    prompt = f"Explain this in very simple terms (like I’m 5 years old):\n{text}"

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content