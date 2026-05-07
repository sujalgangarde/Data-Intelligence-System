import json
from pathlib import Path
import faiss
import numpy as np


class FAISSStore:
    def __init__(self, dir_path: str):
        self.dir = Path(dir_path)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.index_path = self.dir / "index.faiss"
        self.meta_path = self.dir / "meta.json"

    def save(self, vectors, chunks: list[str]):
        vec = np.array(vectors).astype("float32")
        index = faiss.IndexFlatIP(vec.shape[1])
        index.add(vec)
        faiss.write_index(index, str(self.index_path))
        self.meta_path.write_text(json.dumps(chunks), encoding="utf-8")

    def search(self, vector, k: int = 4):
        index = faiss.read_index(str(self.index_path))
        chunks = json.loads(self.meta_path.read_text(encoding="utf-8"))
        scores, idxs = index.search(np.array([vector]).astype("float32"), k)
        return [{"chunk": chunks[i], "score": float(s)} for s, i in zip(scores[0], idxs[0]) if i >= 0]
