# vector_store.py
import faiss
import os
import pickle

class VectorStore:
    def __init__(self, embedding_dim, index_path="faiss.index", meta_path="meta.pkl"):
        self.index_path = index_path
        self.meta_path = meta_path

        if os.path.exists(index_path):
            print("🔹 Loading FAISS index from disk")
            self.index = faiss.read_index(index_path)
        else:
            print("🔹 Creating new FAISS index")
            self.index = faiss.IndexFlatL2(embedding_dim)

        if os.path.exists(meta_path):
            print("🔹 Loading metadata from disk")
            with open(meta_path, "rb") as f:
                self.metadata = pickle.load(f)
        else:
            self.metadata = []

    def add_embeddings(self, embeddings, chunks, doc_id):
        self.index.add(embeddings)

        for chunk in chunks:
            self.metadata.append({
                "doc_id": doc_id,
                "text": chunk
            })

        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def search(self, query_embedding, top_k=3):
        distances, indices = self.index.search(query_embedding, top_k)
        return [self.metadata[i] for i in indices[0]]
