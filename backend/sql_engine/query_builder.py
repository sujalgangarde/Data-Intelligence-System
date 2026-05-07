class SQLQueryBuilder:
    def build(self, mapped: dict) -> str:
        metric = mapped.get("metrics", ["*"])[0]
        table = mapped["table"]
        if mapped["intent"] == "aggregation" and metric != "*":
            return f"SELECT SUM({metric}) AS total_{metric} FROM {table}"
        return f"SELECT * FROM {table} LIMIT 100"
