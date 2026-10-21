
from sentence_transformers import SentenceTransformer

# Loads a model that generates 384-dimensional embeddings.
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def create_embedding(text: str) -> list[float]:
    vector = model.encode(
        text,
        normalize_embeddings=True,
    )

    return vector.tolist()


if __name__ == "__main__":
    text = "Customers can request a refund within 30 days."
    embedding = create_embedding(text)

    print("Vector dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])
