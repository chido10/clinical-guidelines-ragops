from pathlib import Path
import json

import pandas as pd


def inspect_extracted_docs():
    path = Path("data/processed/extracted_documents.json")
    if not path.exists():
        print(f"❌ {path} not found. Run: python -m src.ingestion")
        return

    with path.open(encoding="utf-8") as f:
        docs = json.load(f)

    print(f"\n=== Extracted documents summary ===")
    print(f"Number of documents: {len(docs)}")

    for doc in docs:
        num_pages = len(doc.get("pages", []))
        total_chars = sum(p.get("char_count", 0) for p in doc.get("pages", []))
        print(
            f"- doc_id={doc['doc_id']!r}, topic={doc['topic']!r}, "
            f"pages={num_pages}, total_chars={total_chars}"
        )

    # Show a short sample of the first page of the first doc
    if docs and docs[0].get("pages"):
        sample_text = docs[0]["pages"][0]["text"][:400].replace("\n", " ")
        print("\nSample from first doc, first page (first 400 chars):")
        print(sample_text)


def inspect_chunks():
    path = Path("data/processed/chunks.parquet")
    if not path.exists():
        print(f"❌ {path} not found. Run: python -m src.chunking")
        return

    df = pd.read_parquet(path)
    print(f"\n=== Chunks summary ===")
    print(f"Total chunks: {len(df)}")

    # Chunks per document
    chunks_per_doc = df.groupby("doc_id")["text"].count()
    print("\nChunks per doc_id:")
    print(chunks_per_doc)

    # Chunks per topic
    chunks_per_topic = df.groupby("topic")["text"].count()
    print("\nChunks per topic:")
    print(chunks_per_topic)

    print("\nSample rows:")
    print(df[["doc_id", "topic", "page_number", "chunk_index", "text"]].head())


def main():
    inspect_extracted_docs()
    inspect_chunks()


if __name__ == "__main__":
    main()
