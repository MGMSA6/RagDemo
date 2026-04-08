# app/api/chat.py
from fastapi import APIRouter, HTTPException
import traceback

from app.models.schemas import ChatRequest, EvaluateRequest
from app.services.answer_service import answer
from app.services.evaluator import evaluate
from app.services.retriver import retrieve

router = APIRouter()


@router.post("/chat")
async def chat(req: ChatRequest):
    """Answer a question using retrieved document context."""
    try:
        result = answer(req.question, k=req.k)
        return result
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/evaluate")
async def evaluate_answer(req: EvaluateRequest):
    """Evaluate a generated answer for faithfulness and relevance."""
    try:
        result = evaluate(req.question, req.answer, req.contexts)
        return result
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/retrieve")
async def retrieve_chunks(question: str, k: int = 5):
    """Retrieve the top-k relevant chunks for a given question."""
    try:
        results = retrieve(question, k=k)
        return {"results": results}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
