class QueryClassifier:
    def classify(self, question: str) -> str:
        q = question.lower()
        has_sql = any(k in q for k in ["sum", "total", "count", "trend", "revenue", "sales"])
        has_doc = any(k in q for k in ["policy", "document", "report", "explain", "why"])
        if has_sql and has_doc:
            return "hybrid"
        return "sql" if has_sql else "rag"
