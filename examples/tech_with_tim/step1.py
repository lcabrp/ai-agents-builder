import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Client automatically reads OPENAI_API_KEY from environment or .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY") or None)
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": "Explain what an AI agent is in one sentence."},
    ],
)

print(response.choices[0].message.content)

