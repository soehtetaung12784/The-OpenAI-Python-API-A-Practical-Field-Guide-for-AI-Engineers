"""Chapter 09: Error Handling, Exponential Backoff Retries, and Rate Limits."""

import time
from dotenv import load_dotenv
from openai import (
    APIError,
    AuthenticationError,
    BadRequestError,
    NotFoundError,
    OpenAI,
    RateLimitError,
)

load_dotenv()
client = OpenAI()


def chat_with_retry(messages: list[dict], max_retries: int = 5, base_delay: float = 1.0):
    """Send a chat request with exponential backoff for transient API errors."""
    for attempt in range(max_retries):
        try:
            return client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
            )
        except AuthenticationError as exc:
            print(f"Invalid API key: {exc}")
            raise
        except BadRequestError as exc:
            print(f"Invalid request: {exc}")
            raise
        except NotFoundError as exc:
            print(f"Resource or model not found: {exc}")
            raise
        except (RateLimitError, APIError) as exc:
            if attempt == max_retries - 1:
                raise
            wait_time = base_delay * (2 ** attempt)
            print(
                f"Retry {attempt + 1}/{max_retries} after {wait_time:.0f}s "
                f"(reason: {type(exc).__name__})..."
            )
            time.sleep(wait_time)


if __name__ == "__main__":
    reply = chat_with_retry([{"role": "user", "content": "Hello!"}])
    print(reply.choices[0].message.content)
