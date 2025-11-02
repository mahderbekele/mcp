import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")

def embed_text(text: str):
    """Create an embedding for the given text."""
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def query_vector_store(query: str):
    """Query your OpenAI vector store using the new Responses API."""
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=query,
        tools=[{
            "type": "file_search",
            "vector_store_ids": [VECTOR_STORE_ID]
        }],
        max_output_tokens=300
    )

    for item in response.output:
        if hasattr(item, "content") and item.content:
            for content_item in item.content:
                if getattr(content_item, "type", None) == "output_text":
                    return content_item.text

    return "⚠️ No text response found in the output."
