class TextChunker:
    def split(self, text: str, chunk_size: int = 500, overlap: int = 100):
        chunks = []
        i = 0
        while i < len(text):
            chunks.append(text[i:i+chunk_size])
            i += max(1, chunk_size - overlap)
        return chunks
