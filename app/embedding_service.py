# embedding_service.py
from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np

class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        print("\n🔹 EMBEDDING DOCUMENT CHUNKS")
        print("Number of chunks:", len(texts))
        print("Sample chunk text:", texts[0][:100])
        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        print("Embeddings shape:", embeddings.shape)
        print("Sample embedding vector (first 10 values):")
        print(embeddings)

        print("Vector length (should be 1.0):", np.linalg.norm(embeddings[0]))
        return embeddings

    def embed_query(self, query: str) -> np.ndarray:
        print("\n🔹 EMBEDDING QUERY")
        print("Query text:", query)
        embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        print("Query vector shape:", embedding.shape)
        print("Query vector (first 10 values):")
        print(embedding[0][:10])

        print("Query vector length (should be 1.0):", np.linalg.norm(embedding[0]))
        return embedding

