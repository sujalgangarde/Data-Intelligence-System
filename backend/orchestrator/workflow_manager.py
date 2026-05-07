from backend.orchestrator.classifier import QueryClassifier
from backend.orchestrator.router import WorkflowRouter
from backend.orchestrator.aggregator import ResponseAggregator


class WorkflowManager:
    def __init__(self):
        self.classifier = QueryClassifier()
        self.router = WorkflowRouter()
        self.aggregator = ResponseAggregator()

    def execute(self, question: str, sql_callable, rag_callable):
        query_type = self.classifier.classify(question)
        routes = self.router.route(query_type)
        sql_result = sql_callable() if "sql" in routes else None
        rag_result = rag_callable() if "rag" in routes else None
        return self.aggregator.aggregate(query_type, sql_result=sql_result, doc_result=rag_result)
