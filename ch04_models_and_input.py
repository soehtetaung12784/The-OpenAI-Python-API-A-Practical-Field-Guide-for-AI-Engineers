"""Chapter 04: Selecting OpenAI Models and Structuring Inputs."""

import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def summarise_article(text: str, model: str = "gpt-4o-mini") -> str:
    """Use a fast, cost-effective model for everyday summarisation."""
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": "You are a concise technical editor.",
            },
            {
                "role": "user",
                "content": f"Summarise the following text in 3 key points:\n\n{text}",
            },
        ],
    )
    return response.output_text


def describe_local_image(image_path: str, prompt: str) -> str:
    """Send a local image as a base64 data URL with a text prompt."""
    encoded = base64.b64encode(Path(image_path).read_bytes()).decode("utf-8")
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{encoded}",
                    },
                ],
            }
        ],
    )
    return response.output_text


if __name__ == "__main__":
    print(summarise_article("AWS Glue is a fully managed serverless ETL service."))
