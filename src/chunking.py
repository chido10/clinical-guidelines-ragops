from pathlib import Path
import json
import pandas as pd
from langchain.text_splitter import RecursiveCharacterTextSplitter


def main():
    input_path = Path("data/processed/extracted_documents.json")
    if not input_path.exists():
        raise FileNotFoundError(f"{input_path} not found. Run ingestion first.")

    with input_path.open(encoding="utf-8") as f:
        docs = json.load(f)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []
    for doc in docs:
        for page in doc["pages"]:
            page_chunks = splitter.split_text(page["text"])
            for i, chunk_text in enumerate(page_chunks):
                chunks.append(
                    {
                        "doc_id": doc["doc_id"],
                        "topic": doc["topic"],
                        "source": doc["source"],
                        "page_number": page["page_number"],
                        "chunk_index": i,
                        "text": chunk_text,
                    }
                )

    df = pd.DataFrame(chunks)
    output = Path("data/processed/chunks.parquet")
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output, index=False)

    print(f"✓ Created {len(df)} chunks")
    print(f"✓ Saved to {output}")


if __name__ == "__main__":
    main()
