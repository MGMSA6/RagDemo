# app/services/retriever.py
import numpy as np
from app.db.cosmos import container
from app.services.embedder import get_embedding

def cosine(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a)*np.linalg.norm(b))

def retrieve(question, k=5):
    q_emb = get_embedding(question)

    items = list(container.read_all_items())
    scored = []

    for it in items:
        s = cosine(q_emb, it["embedding"])
        scored.append({
            "score": float(s),
            "text": it["text"],
            "file": it["file_name"],
            "page": it["page_number"]
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:k]