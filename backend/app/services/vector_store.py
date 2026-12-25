import chromadb
import hashlib
from pathlib import Path

VECTOR_STORE_DIR = Path(__file__).resolve().parents[2] / "vector_store"

client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))

collection = client.get_or_create_collection(
    name="finbase_knowledge_base",
    embedding_function=None,
    metadata={"hnsw:space": "cosine"}
)


def generate_chunk_id(chunk):
    metadata = chunk["metadata"]

    unique_text = (
        f"{metadata['source']}_"
        f"{metadata['page']}_"
        f"{metadata['chunk_index']}"
    )

    return hashlib.sha256(unique_text.encode()).hexdigest()


def store_embeddings(chunks, embeddings):

    if len(chunks) != len(embeddings):
        raise ValueError("Chunk and embedding counts do not match")

    ids = [generate_chunk_id(chunk) for chunk in chunks]

    documents = [chunk["text"] for chunk in chunks]

    metadatas = [chunk["metadata"] for chunk in chunks]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection.count()


def get_collection():
    return collection