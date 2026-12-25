"""Chapter 02: Secure API Key Loading with Environment Variables."""

import os
from dotenv import load_dotenv
from openai import OpenAI


def create_client() -> OpenAI:
    """Load OPENAI_API_KEY from environment or .env file and validate it."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "Please set OPENAI_API_KEY in your environment variables or .env file."
        )
    return OpenAI(api_key=api_key)


if __name__ == "__main__":
    client = create_client()
    print("OpenAI client initialised successfully.")
