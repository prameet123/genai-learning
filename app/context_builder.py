def select_documents(documents: list, token_budget: int, min_relevance: float = 0.70):
    selected_documents = []
    used_tokens = 0

    # Sort documents by highest relevance
    documents = sorted(documents, key=lambda doc: doc["relevance"], reverse=True)

    for document in documents:

        if document["relevance"] < min_relevance:
            continue

        if used_tokens + document["tokens"] > token_budget:
            continue

        selected_documents.append(document)
        used_tokens += document["tokens"]

    return {
        "documents": selected_documents,
        "used_tokens": used_tokens,
        "remaining_tokens": token_budget - used_tokens,
    }


documents = [
    {"id": "A", "tokens": 2000, "relevance": 0.95},
    {"id": "B", "tokens": 1500, "relevance": 0.90},
    {"id": "C", "tokens": 1000, "relevance": 0.85},
    {"id": "D", "tokens": 500, "relevance": 0.30},
    {"id": "E", "tokens": 500, "relevance": 0.10},
]

result = select_documents(
    documents,
    token_budget=4500,
    min_relevance=0.70
)


print(result)
