from datetime import datetime


class ResponseAggregator:
    def aggregate(self, query_type: str, sql_result=None, doc_result=None):
        return {
            "query_type": query_type,
            "sql_result": sql_result,
            "document_context": doc_result,
            "summary": "Hybrid intelligence response generated.",
            "visualization": {"type": "table" if sql_result else "text"},
            "generated_at": datetime.utcnow(),
        }
