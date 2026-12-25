"""Chapter 07: Structured Outputs — JSON Object Mode & Strict JSON Schema."""

import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# 1. Strict JSON Schema output
schema_response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "Extract product information."},
        {"role": "user", "content": "Explain AWS Glue."},
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "product_info",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "type": {"type": "string"},
                    "summary": {"type": "string"},
                    "key_features": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                },
                "required": ["name", "type", "summary", "key_features"],
                "additionalProperties": False,
            },
        },
    },
)

raw_json = schema_response.choices[0].message.content
parsed = json.loads(raw_json)
print("Service:", parsed["name"])
print("Features:", parsed["key_features"])
