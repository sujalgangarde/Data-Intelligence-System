class RAGResponseGenerator:
    def generate(self, query: str, passages: list[dict]) -> dict:
        joined = "\n".join([p["chunk"][:300] for p in passages])
        return {"answer": f"Context-grounded response for: {query}", "context": joined, "sources": passages}
