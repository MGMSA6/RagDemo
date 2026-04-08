# app/services/evaluator.py
"""Simple faithfulness / relevance evaluator using the LLM-as-a-judge pattern."""
from openai import AzureOpenAI

from app.config import settings

_client = AzureOpenAI(
    api_key=settings.openai_api_key,
    api_version=settings.openai_api_version,
    azure_endpoint=settings.openai_endpoint,
)

_EVAL_PROMPT = """You are an impartial evaluator.

Given the CONTEXT and an ANSWER, rate the answer on two criteria on a scale of 1-5:
1. Faithfulness – Is the answer grounded in the context? (1=not at all, 5=fully grounded)
2. Relevance   – Does the answer address the question? (1=not at all, 5=perfectly)

Respond ONLY in JSON like this (no extra text):
{{"faithfulness": <int>, "relevance": <int>, "reasoning": "<one sentence>"}}

### Context
{context}

### Question
{question}

### Answer
{answer}
"""


def evaluate(question: str, answer: str, contexts: list[dict]) -> dict:
    """Score an answer for faithfulness and relevance.

    Args:
        question: The original user question.
        answer: The generated answer to evaluate.
        contexts: Retrieved context chunks (list of dicts with key "text").

    Returns:
        A dict with faithfulness, relevance, and reasoning keys.
    """
    context_str = "\n\n".join(c["text"] for c in contexts)
    prompt = _EVAL_PROMPT.format(
        context=context_str, question=question, answer=answer
    )

    response = _client.chat.completions.create(
        model=settings.chat_deployment,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"},
    )

    import json
    result = json.loads(response.choices[0].message.content)
    return result
