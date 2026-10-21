from app.db import get_connection
from app.embeddings import create_embedding

documents = [
    {
        "content": "Customers can request a refund within 30 days of purchase.",
        "source": "refund_policy.md",
    },
    {
        "content": "To reset your password, open Security Settings and choose Reset Password.",
        "source": "account_help.md",
    },
]


def ingest_documents():
    with get_connection() as conn:
        with conn.cursor() as cur:
            for document in documents:
                embedding = create_embedding(document["content"])

                cur.execute(
                    """
                    INSERT INTO knowledge_chunks
                        (content, source, embedding)
                    VALUES (%s, %s, %s)
                    """,
                    (
                        document["content"],
                        document["source"],
                        str(embedding),
                    ),
                )

    print(f"Successfully ingested {len(documents)} documents.")


if __name__ == "__main__":
    ingest_documents()