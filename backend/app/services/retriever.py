import re
from app.services.embeddings import generate_query_embedding
from app.services.vector_store import get_collection

TOP_K = 4
MIN_SIMILARITY = 0.35

STOP_WORDS = {
    "what", "is", "the", "a", "an", "are", "of",
    "for", "to", "in", "my", "i", "can", "how",
    "does", "do", "and", "it", "me"
}


def tokenize(text):

    text = text.lower()

    text = re.sub(r"\bfd\b", "fixed deposit", text)
    text = re.sub(r"\bdeposits\b", "deposit", text)

    return [
        word for word in re.findall(r"\b\w+\b", text)
        if word not in STOP_WORDS
    ]


def keyword_score(query, text):
    query_words = set(tokenize(query))
    document_words = set(tokenize(text))

    if not query_words:
        return 0.0

    important_words = {
        "minimum", "maximum", "before", "after",
        "failed", "refund", "foreclosure", "cashback"
    }

    weights = {
        word: 3.0 if word in important_words else 1.0
        for word in query_words
    }

    matched_weight = sum(
        weights[word]
        for word in query_words
        if word in document_words
    )

    return matched_weight / sum(weights.values())


def retrieve_chunks(query, top_k=TOP_K, category=None):

    query = " ".join(query.split())

    if not query or top_k <= 0:
        return []

    collection = get_collection()

    if collection.count() == 0:
        return []

    query_embedding = generate_query_embedding(query)

    search_params = {
        "query_embeddings": [query_embedding],
        "n_results": collection.count(),
        "include": ["documents", "metadatas", "distances"]
    }

    if category:
        search_params["where"] = {"category": category}

    results = collection.query(**search_params)

    candidates = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        similarity = 1 - distance

        lexical_score = keyword_score(query, text)

        if similarity < MIN_SIMILARITY:
            continue

        hybrid_score = (
            0.6 * similarity +
            0.4 * lexical_score
        )

        candidates.append({
            "text": text,
            "metadata": metadata,
            "similarity": round(similarity, 4),
            "keyword_score": round(lexical_score, 4),
            "hybrid_score": round(hybrid_score, 4)
        })

    candidates.sort(
        key=lambda item: item["hybrid_score"],
        reverse=True
    )

    retrieved_chunks = []
    seen_texts = set()

    for candidate in candidates:

        normalized_text = " ".join(
            candidate["text"].lower().split()
        )

        if normalized_text in seen_texts:
            continue

        seen_texts.add(normalized_text)
        retrieved_chunks.append(candidate)

        if len(retrieved_chunks) >= top_k:
            break

    return retrieved_chunks