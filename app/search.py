
from app.db import get_connection
from app.embeddings import create_embedding


def search_documents(question: str, limit: int = 3):
    # Convert the user's question into a vector.
    query_embedding = create_embedding(question)

    sql = """
        SELECT
            content,
            source,
            embedding <=> %s::vector AS distance
        FROM knowledge_chunks
        WHERE embedding IS NOT NULL
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                sql,
                (
                    str(query_embedding),
                    str(query_embedding),
                    limit,
                ),
            )
            rows = cur.fetchall()

    return [
        {
            "content": row[0],
            "source": row[1],
            "distance": float(row[2]),
        }
        for row in rows
    ]


if __name__ == "__main__":
    question = "How can I get my money back?"

    results = search_documents(question)

    for result in results:
        print(f"Source: {result['source']}")
        print(f"Distance: {result['distance']:.4f}")
        print(f"Content: {result['content']}")
        print("-" * 50)
