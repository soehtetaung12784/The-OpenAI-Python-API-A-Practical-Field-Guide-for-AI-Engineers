"""Chapter 05: Multimodal Input — Single Image, Multiple Images, and PDF Files."""

import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def analyse_architecture_image(image_path: str) -> str:
    """Explain a local PNG architecture diagram."""
    b64 = base64.b64encode(Path(image_path).read_bytes()).decode("utf-8")
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": "Explain this architecture and its key components.",
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{b64}",
                    },
                ],
            }
        ],
    )
    return response.output_text


def compare_two_charts(url_1: str, url_2: str) -> str:
    """Compare two remote chart images in a single request."""
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": "Compare these two charts and highlight key differences.",
                    },
                    {"type": "input_image", "image_url": url_1},
                    {"type": "input_image", "image_url": url_2},
                ],
            }
        ],
    )
    return response.output_text


def summarise_pdf(pdf_path: str) -> str:
    """Send a local PDF document as base64-encoded file_data."""
    b64 = base64.b64encode(Path(pdf_path).read_bytes()).decode("utf-8")
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": "Summarise this report and list key findings.",
                    },
                    {
                        "type": "input_file",
                        "filename": Path(pdf_path).name,
                        "file_data": f"data:application/pdf;base64,{b64}",
                    },
                ],
            }
        ],
    )
    return response.output_text
