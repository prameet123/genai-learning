import tiktoken

from app.search import search_documents
from app.context_builder import select_documents
from app.prompt_builder import build_prompt, SYSTEM_INSTRUCTIONS
from app.token_budget import calculate_document_budget, count_tokens
from app.llm import generate_response
from app.config import CONTEXT_WINDOW, MAX_OUTPUT_TOKENS, SAFETY_BUFFER

encoding = tiktoken.get_encoding("cl100k_base")


def build_context(question: str, token_budget: int):

    documents = search_documents(question, limit=5)

    for document in documents:

        document["relevance"] = 1 - document["distance"]

        document["tokens"] = len(encoding.encode(document["content"]))

    result = select_documents(documents, token_budget=token_budget, min_relevance=0.70)

    return result


def generate_rag_answer(question: str):

    budget = calculate_document_budget(question, SYSTEM_INSTRUCTIONS)

    if budget <= 0:
        raise ValueError("Insufficient token budget")

    context = build_context(question, budget)

    documents = context["documents"]

    max_input = CONTEXT_WINDOW - MAX_OUTPUT_TOKENS - SAFETY_BUFFER

    while documents:
        prompt = build_prompt(question, documents)

        if count_tokens(prompt) <= max_input:
            answer = generate_response(prompt)

            return {
                "answer": answer,
                "sources": list(dict.fromkeys(doc["source"] for doc in documents)),
            }

        documents.pop()

    return {"answer": "I don't have enough information.", "sources": []}


if __name__ == "__main__":
    result = generate_rag_answer("How can I reset my password?")

    print(result)
