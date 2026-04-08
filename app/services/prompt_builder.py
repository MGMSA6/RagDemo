# app/services/prompt_builder.py


def build_prompt(question: str, contexts: list[dict]) -> str:
    """Build the system + user prompt for the LLM given retrieved context chunks.

    Args:
        question: The user's question.
        contexts: List of context dicts with keys: text, file, page, score.

    Returns:
        A formatted string ready to be sent as the user message.
    """
    context_blocks = []
    for i, ctx in enumerate(contexts, start=1):
        block = (
            f"[{i}] Source: {ctx['file']} (page {ctx['page']}, "
            f"relevance: {ctx['score']:.2f})\n{ctx['text']}"
        )
        context_blocks.append(block)

    context_str = "\n\n".join(context_blocks)

    prompt = (
        "You are a helpful AI assistant. Answer the user's question using ONLY "
        "the context provided below. If the context does not contain enough "
        "information, say so honestly.\n\n"
        f"### Context\n{context_str}\n\n"
        f"### Question\n{question}"
    )
    return prompt
