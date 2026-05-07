from pathlib import Path
import pdfplumber


class DocumentLoader:
    def load(self, path: str) -> str:
        p = Path(path)
        if p.suffix.lower() == ".txt":
            return p.read_text(encoding="utf-8")
        if p.suffix.lower() == ".pdf":
            with pdfplumber.open(path) as pdf:
                return "\n".join((pg.extract_text() or "") for pg in pdf.pages)
        raise ValueError("Unsupported document type")
