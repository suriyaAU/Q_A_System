# rag_service.py
from app.embedding_service import EmbeddingService
from app.vector_store import VectorStore

class RAGService:
    def __init__(self, embedding_dim: int = 384):
        self.embedder = EmbeddingService()
        self.vector_store = VectorStore(embedding_dim)

    def ingest(self, chunks, doc_id):
        embeddings = self.embedder.embed_texts(chunks)
        self.vector_store.add_embeddings(embeddings, chunks, doc_id)

    def retrieve(self, query, top_k=3):
        query_embedding = self.embedder.embed_query(query)
        return self.vector_store.search(query_embedding, top_k)
