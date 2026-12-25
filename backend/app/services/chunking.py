from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(records):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    all_chunks = []

    for record in records:

        chunks = splitter.split_text(record["text"])

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "text": chunk,
                "metadata": {
                    **record["metadata"],
                    "chunk_index": index + 1
                }
            })

    return all_chunks