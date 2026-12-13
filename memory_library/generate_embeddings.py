import asyncio
from functools import lru_cache

import openai

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 64


@lru_cache(maxsize=1)
def get_openai_client() -> openai.AsyncClient:
    # Created lazily so that importing the package does not require OPENAI_API_KEY.
    return openai.AsyncClient()


async def generate_embeddings(strings: list[str]):
    out = await get_openai_client().embeddings.create(
        input=strings,
        model=EMBEDDING_MODEL,
        dimensions=EMBEDDING_DIMENSIONS,
    )
    embeddings = [item.embedding for item in out.data]
    return embeddings


if __name__ == "__main__":
    texts = [
        "Hello how are you",
        "I like Machine Learning"
    ]
    print(asyncio.run(generate_embeddings(texts)))
