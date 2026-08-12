from openai import OpenAI

from app.config import (
    LLM_API_KEY,
    LLM_BASE_URL,
    EMBEDDING_MODEL,
)


client = OpenAI(
    api_key=LLM_API_KEY,
    base_url=LLM_BASE_URL,
)


def create_embedding(text: str):
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text,
    )

    return response.data[0].embedding