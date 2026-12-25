from fastembed import TextEmbedding

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = TextEmbedding(
    model_name=MODEL_NAME,
    threads=1
)


def generate_embeddings(chunks):
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.embed(
        texts,
        batch_size=8
    )

    return [embedding.tolist() for embedding in embeddings]


def generate_query_embedding(query):
    embedding = next(model.embed([query]))

    return embedding.tolist()