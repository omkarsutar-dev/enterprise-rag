from pathlib import Path
from app.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text):
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def load_documents(data_path="data/sample_docs"):
    documents = []

    for file in Path(data_path).glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            text = f.read()
            chunks = chunk_text(text)

            for chunk in chunks:
                documents.append({
                    "content": chunk,
                    "source": file.name
                })

    return documents