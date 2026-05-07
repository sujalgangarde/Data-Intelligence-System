class SchemaMapper:
    def map_entities(self, parsed: dict, table_name: str) -> dict:
        return {"table": table_name, **parsed}
