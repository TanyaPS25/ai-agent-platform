import os
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

BACKEND_DIR = Path(__file__).resolve().parent
KNOWLEDGE_STORE_DIR = BACKEND_DIR / "knowledge_store"
KNOWLEDGE_STORE_DIR.mkdir(parents=True, exist_ok=True)

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Create ChromaDB client
chroma_client = chromadb.PersistentClient(path=str(KNOWLEDGE_STORE_DIR))

def get_collection(client_id: int):
    """Get or create a collection for a specific client."""
    return chroma_client.get_or_create_collection(
        name=f"client_{client_id}"
    )

def add_document(client_id: int, doc_id: str, text: str):
    """Add a document to the client's knowledge base."""
    collection = get_collection(client_id)
    embedding = model.encode(text).tolist()
    collection.add(
        ids=[doc_id],
        embeddings=[embedding],
        documents=[text]
    )
    return True

def search_knowledge(client_id: int, query: str, n_results: int = 3):
    """Search the client's knowledge base."""
    collection = get_collection(client_id)
    query_embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    if results and results['documents']:
        return "\n\n".join(results['documents'][0])
    return "No relevant information found."