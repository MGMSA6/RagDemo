# app/services/chunker.py
from typing import Generator


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    """Split *text* into overlapping chunks of roughly *chunk_size* words.

    Args:
        text: The raw text to split.
        chunk_size: Approximate number of words per chunk.
        overlap: Number of words to overlap between consecutive chunks.

    Returns:
        A list of text chunk strings.
    """
    words = text.split()
    chunks: list[str] = []
    step = chunk_size - overlap
    if step <= 0:
        step = chunk_size

    for start in range(0, len(words), step):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        if chunk.strip():
            chunks.append(chunk)
        if end >= len(words):
            break

    return chunks
