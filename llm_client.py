import os
import logging
import time
from typing import Optional, Generator
from openai import OpenAI, RateLimitError, APIConnectionError, APIError
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OpenAIClient:
    """
    Wrapper for the OpenAI API to handle chat completions 
    for AML and Fraud detection analysis.
    """
    def __init__(self, api_key: Optional[str] = None):
        load_dotenv()
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API Key not found. Please set OPENAI_API_KEY in .env")
        
        # Clean the API key from potential whitespace/quotes
        self.api_key = self.api_key.strip().strip("'").strip('"')

        logger.info(f"Initializing OpenAIClient with key: {self.api_key[:10]}...{self.api_key[-4:]}")

        self.client = OpenAI(api_key=self.api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o")
        self.default_temperature = float(os.getenv("OPENAI_TEMPERATURE", "0.3"))

    def generate_response(self, system_prompt: str, user_query: str, temperature: Optional[float] = None, max_retries: int = 3) -> str:
        """Generates a synchronous response from OpenAI."""
        temp = temperature if temperature is not None else self.default_temperature
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_query}
                    ],
                    max_tokens=1500,
                    temperature=temp,
                    response_format={"type": "json_object"} if "JSON" in system_prompt else None
                )
                return response.choices[0].message.content
            except RateLimitError:
                logger.warning(f"Rate limit hit. Retrying in {2 ** attempt}s...")
                time.sleep(2 ** attempt)
            except APIConnectionError:
                logger.error("Network connection error. Retrying...")
                time.sleep(1)
            except APIError as e:
                logger.error(f"OpenAI API error: {e}")
                raise
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                raise
        raise Exception("Max retries exceeded for OpenAI API")

    def stream_response(self, system_prompt: str, user_query: str, temperature: Optional[float] = None) -> Generator[str, None, None]:
        """Streams the response from OpenAI for UI integration."""
        temp = temperature if temperature is not None else self.default_temperature
        try:
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query}
                ],
                max_tokens=1500,
                temperature=temp,
                stream=True
            )
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content
        except RateLimitError:
            logger.error("Rate limit hit during streaming.")
            yield "⚠️ Rate limit hit. Please wait a moment."
        except APIConnectionError:
            logger.error("Connection lost during streaming.")
            yield "⚠️ Connection lost. Please check your network."
        except Exception as e:
            logger.error(f"Streaming error: {e}")
            yield f"⚠️ An error occurred: {str(e)}"