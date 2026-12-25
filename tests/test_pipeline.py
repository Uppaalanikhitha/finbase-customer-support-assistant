from app.services.document_loader import load_all_pdfs
from app.services.preprocessing import clean_text
from app.services.chunking import create_chunks
from app.services.embeddings import generate_query_embedding
from app.services.retriever import retrieve_chunks
from app.services.llm_service import build_citations, generate_answer
from app.services.vector_store import get_collection


def test_pdf_loading():
    records = load_all_pdfs()

    assert len(records) > 0

    sources = {record["metadata"]["source"] for record in records}

    assert len(sources) == 6


def test_text_cleaning():
    text = "Minimum   deposit is INR 1,000."

    result = clean_text(text)

    assert result == "Minimum deposit is INR 1,000."


def test_chunk_generation():
    records = [
        {
            "text": "Minimum fixed deposit is INR 1,000. " * 100,
            "metadata": {
                "source": "sample_1.pdf",
                "page": 1
            }
        }
    ]

    chunks = create_chunks(records)

    assert len(chunks) > 1
    assert all(len(chunk["text"]) <= 700 for chunk in chunks)
    assert all(chunk["metadata"]["page"] == 1 for chunk in chunks)


def test_embedding_generation():
    embedding = generate_query_embedding("Minimum FD deposit")

    assert len(embedding) == 384


def test_vector_store():
    collection = get_collection()

    assert collection.count() > 0


def test_retrieval():
    chunks = retrieve_chunks("What is the minimum fixed deposit amount?")

    assert len(chunks) > 0
    assert len(chunks) <= 4

    assert any(
        chunk["metadata"]["source"] == "sample_1.pdf"
        and "1,000" in chunk["text"]
        for chunk in chunks
    )


def test_citation_mapping():
    chunks = [
        {
            "text": "Minimum deposit is INR 1,000.",
            "metadata": {
                "source": "sample_1.pdf",
                "page": 1,
                "sections": "Fixed Deposit Tenures",
                "chunk_index": 1
            },
            "similarity": 0.85
        }
    ]

    citations = build_citations([1, 99], chunks)

    assert len(citations) == 1
    assert citations[0]["document"] == "sample_1.pdf"
    assert citations[0]["page"] == 1


def test_insufficient_context():
    result = generate_answer("Unknown financial policy", [])

    assert result["supported"] is False
    assert result["sources"] == []