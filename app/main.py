from fastapi import FastAPI
from app.ingestion import load_documents
from app.embeddings import get_embedding
from app.vector_store import FAISSVectorStore
from app.retriever import Retriever

app = FastAPI()

# Load docs
documents = load_documents()

# Generate embeddings
embeddings = [get_embedding(doc["content"]) for doc in documents]

# Initialize vector store
dim = len(embeddings[0])
vector_store = FAISSVectorStore(dim)

vector_store.add(
    embeddings,
    [doc["content"] for doc in documents],
    [doc["source"] for doc in documents]
)

retriever = Retriever(vector_store)


@app.get("/search")
def search(query: str):
    return retriever.retrieve(query)