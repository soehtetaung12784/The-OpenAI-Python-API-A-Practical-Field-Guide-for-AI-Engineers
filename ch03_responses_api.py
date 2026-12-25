"""Chapter 03: OpenAI Responses API — Text, System Role, and JSON Output."""

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# 1. Basic text generation
basic = client.responses.create(
    model="gpt-4o",
    input="Explain AWS Glue in simple terms.",
)
print("--- Basic Output ---")
print(basic.output_text)

# 2. System message and parameters
guided = client.responses.create(
    model="gpt-4o",
    input=[
        {"role": "system", "content": "You are a helpful data engineering assistant."},
        {
            "role": "user",
            "content": "List key features of Amazon Redshift in bullet points.",
        },
    ],
    temperature=0.3,
    max_output_tokens=300,
)
print("\n--- Guided Output ---")
print(guided.output_text)

# 3. Structured JSON output (Responses API uses text={"format": ...})
structured = client.responses.create(
    model="gpt-4o",
    input=(
        "Extract key information as JSON with keys service, type, deployment, "
        "and description from this text: 'AWS Glue is a serverless ETL service.'"
    ),
    text={"format": {"type": "json_object"}},
)
print("\n--- Structured JSON Output ---")
print(structured.output_text)
