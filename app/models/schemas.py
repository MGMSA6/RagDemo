# app/models/schemas.py
from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str
    k: int = 5


class EvaluateRequest(BaseModel):
    question: str
    answer: str
    contexts: list[dict]
