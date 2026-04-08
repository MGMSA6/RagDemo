# app/services/ingestion.py
import uuid

from app.db.cosmos import container
from app.services.chunker import chunk_text
from app.services.embedder import get_embedding


def ingest(doc_id: str, file_name: str, pages: list[dict]) -> None:
    """Chunk, embed, and store all pages of a document in Cosmos DB.

    Args:
        doc_id: Unique identifier for the document.
        file_name: Original file name (for metadata).
        pages: List of {page_number, text} dictionaries from the parser.
    """
    for page in pages:
        page_number = page["page_number"]
        chunks = chunk_text(page["text"])

        for i, chunk in enumerate(chunks):
            embedding = get_embedding(chunk)
            item = {
                "id": str(uuid.uuid4()),
                "doc_id": doc_id,
                "file_name": file_name,
                "page_number": page_number,
                "chunk_index": i,
                "text": chunk,
                "embedding": embedding,
            }
            container.upsert_item(item)
