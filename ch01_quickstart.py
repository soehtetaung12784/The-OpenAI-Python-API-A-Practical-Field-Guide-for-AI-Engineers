"""Chapter 01: OpenAI Python API Quickstart (Chat Completions)."""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain AWS Glue in simple terms."},
    ],
    temperature=0.7,
)

print(response.choices[0].message.content)
