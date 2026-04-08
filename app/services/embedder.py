# app/services/embedder.py
from openai import AzureOpenAI
from app.config import settings

client = AzureOpenAI(
    api_key=settings.openai_api_key,
    api_version=settings.openai_api_version,
    azure_endpoint=settings.openai_endpoint,
)


def get_embedding(text):
    response = client.embeddings.create(
        model=settings.embed_deployment,
        input=text
    )
    return response.data[0].embedding