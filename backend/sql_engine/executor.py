from sqlalchemy import text


class SQLExecutor:
    def execute(self, db, sql: str):
        rows = db.execute(text(sql)).mappings().all()
        return [dict(r) for r in rows]
