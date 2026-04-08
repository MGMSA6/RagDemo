# app/services/answer_service.py
from openai import AzureOpenAI

from app.config import settings
from app.services.retriver import retrieve
from app.services.prompt_builder import build_prompt

_client = AzureOpenAI(
    api_key=settings.openai_api_key,
    api_version=settings.openai_api_version,
    azure_endpoint=settings.openai_endpoint,
)


def answer(question: str, k: int = 5) -> dict:
    """Retrieve relevant chunks and generate an answer with the LLM.

    Args:
        question: The user's question.
        k: Number of context chunks to retrieve.

    Returns:
        A dict with keys: answer, sources.
    """
    contexts = retrieve(question, k=k)
    prompt = build_prompt(question, contexts)

    response = _client.chat.completions.create(
        model=settings.chat_deployment,
        messages=[
            {"role": "system", "content": "You are a helpful RAG assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    answer_text = response.choices[0].message.content

    sources = [
        {"file": c["file"], "page": c["page"], "score": round(c["score"], 4)}
        for c in contexts
    ]

    return {"answer": answer_text, "sources": sources}
