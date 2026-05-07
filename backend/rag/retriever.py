from backend.rag.embeddings import embed


class Retriever:
    def __init__(self, store):
        self.store = store

    def retrieve(self, query: str, k: int = 4):
        qv = embed([query])[0]
        return self.store.search(qv, k=k)
