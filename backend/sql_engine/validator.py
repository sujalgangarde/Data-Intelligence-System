class SQLValidator:
    blocked = {"drop", "delete", "truncate", "alter", "update", "insert"}

    def validate(self, sql: str) -> None:
        low = sql.lower()
        if any(word in low for word in self.blocked) or ";" in sql.strip().rstrip(";"):
            raise ValueError("Unsafe SQL detected")
