from app.embeddings import get_embedding

class Retriever:
    def __init__(self, vector_store):
        self.vector_store = vector_store

    def retrieve(self, query, k=5):
        query_embedding = get_embedding(query)
        return self.vector_store.search(query_embedding, k)