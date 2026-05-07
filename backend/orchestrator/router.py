class WorkflowRouter:
    def route(self, query_type: str) -> list[str]:
        if query_type == "sql":
            return ["sql"]
        if query_type == "rag":
            return ["rag"]
        return ["sql", "rag"]
