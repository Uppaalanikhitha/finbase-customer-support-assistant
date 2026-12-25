import hashlib
import json

from app.services.document_loader import DATA_DIR, CATEGORIES, load_pdf
from app.services.preprocessing import preprocess_documents
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embeddings, MODEL_NAME
from app.services.vector_store import (
    VECTOR_STORE_DIR,
    store_embeddings,
    get_collection,
    generate_chunk_id
)

HASH_FILE = VECTOR_STORE_DIR / "document_hashes.json"


def calculate_file_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def load_hashes():
    if HASH_FILE.exists():
        return json.loads(HASH_FILE.read_text(encoding="utf-8"))

    return {}


def save_hashes(hashes):
    temp_file = HASH_FILE.with_suffix(".tmp")
    temp_file.write_text(
        json.dumps(hashes, indent=4),
        encoding="utf-8"
    )
    temp_file.replace(HASH_FILE)


def index_documents():
    hashes = load_hashes()
    collection = get_collection()

    for filename in CATEGORIES:

        file_path = DATA_DIR / filename

        if not file_path.exists():
            print(f"Missing file: {filename}")
            continue

        current_hash = calculate_file_hash(file_path)

        old_records = collection.get(
            where={"source": filename},
            include=[]
        )

        old_ids = set(old_records["ids"])

        saved = hashes.get(filename, {})

        if (
            saved.get("hash") == current_hash
            and saved.get("model") == MODEL_NAME
            and saved.get("chunk_count") == len(old_ids)
            and old_ids
        ):
            print(f"Skipping unchanged document: {filename}")
            continue

        print(f"Indexing: {filename}")

        records = load_pdf(file_path)
        cleaned_records = preprocess_documents(records)
        chunks = create_chunks(cleaned_records)

        if not chunks:
            raise ValueError(f"No chunks found in {filename}")

        embeddings = generate_embeddings(chunks)

        new_ids = {
            generate_chunk_id(chunk)
            for chunk in chunks
        }

        store_embeddings(chunks, embeddings)

        outdated_ids = old_ids - new_ids

        if outdated_ids:
            collection.delete(ids=list(outdated_ids))

        hashes[filename] = {
            "hash": current_hash,
            "model": MODEL_NAME,
            "chunk_count": len(chunks)
        }

        save_hashes(hashes)

        print(f"Indexed {len(chunks)} chunks from {filename}")

    print("Total stored records:", collection.count())


if __name__ == "__main__":
    index_documents()