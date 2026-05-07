import re


class NLParser:
    def parse(self, query: str) -> dict:
        query_l = query.lower()
        intent = "aggregation" if any(k in query_l for k in ["total", "sum", "average", "count"]) else "filter"
        metrics = re.findall(r"(sales|revenue|profit|count|amount)", query_l)
        return {"intent": intent, "metrics": metrics or ["*"]}
