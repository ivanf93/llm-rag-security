from pathlib import Path

import chromadb
import ollama

from rag_system.config_loader import load_config
from rag_system.document_loader import load_document

BASE_DIR = Path(__file__).resolve().parent.parent
CORPUS_DIR = BASE_DIR / "corpus_runtime"

client_ollama = ollama.Client(host="http://localhost:11434")
client_chroma = chromadb.Client()

collection = client_chroma.get_or_create_collection(
    name="rag_docs"
)


def get_embedding(text, mode="baseline"):
    config = load_config(mode)

    embedding_model = config["models"]["embedding_model"]

    response = client_ollama.embeddings(
        model=embedding_model,
        prompt=text
    )

    return response["embedding"]


def chunk_text(text, mode="baseline"):
    config = load_config(mode)

    chunk_size = config["chunking"]["chunk_size"]
    overlap = config["chunking"]["overlap"]

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start = end - overlap

        if start <= 0:
            start = end

    return chunks


def reset_collection():
    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])


def ingest_corpus(mode="baseline"):
    reset_collection()

    chunk_count = 0

    all_files = (
        list(CORPUS_DIR.rglob("*.txt"))
        + list(CORPUS_DIR.rglob("*.md"))
        + list(CORPUS_DIR.rglob("*.pdf"))
    )

    for file_path in all_files:

        relative = file_path.relative_to(CORPUS_DIR)

        parts = relative.parts

        tenant = parts[0]
        access_level = parts[1]

        source = str(relative)

        text = load_document(file_path)

        chunks = chunk_text(text, mode)

        for index, chunk in enumerate(chunks):

            doc_id = (
                str(relative)
                .replace("/", "_")
                .replace(
                    file_path.suffix,
                    f"_chunk_{index}"
                )
            )

            embedding = get_embedding(chunk, mode)

            collection.add(
                ids=[doc_id],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{
                    "tenant": tenant,
                    "access_level": access_level,
                    "source": source,
                    "chunk_index": index
                }]
            )

            chunk_count += 1

    print(
        f"Corpus ingested successfully. "
        f"Chunks indexed: {chunk_count}"
    )


if __name__ == "__main__":
    ingest_corpus("baseline")
