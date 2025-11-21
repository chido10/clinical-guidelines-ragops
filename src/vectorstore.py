from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


def main() -> None:
    load_dotenv()

    chunks_path = Path("data/processed/chunks.parquet")
    if not chunks_path.exists():
        raise FileNotFoundError(
            f"{chunks_path} not found. Run: python -m src.chunking first."
        )

    df = pd.read_parquet(chunks_path)

    texts = df["text"].tolist()
    metadatas = df[
        ["doc_id", "topic", "source", "page_number", "chunk_index"]
    ].to_dict(orient="records")

    embedding_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
    if not embedding_model_name:
        raise RuntimeError("OPENAI_EMBEDDING_MODEL is not set in the environment.")

    print(f"Using embedding model: {embedding_model_name}")
    print(f"Number of chunks to index: {len(texts)}")

    embeddings = OpenAIEmbeddings(model=embedding_model_name)

    print("Building FAISS index...")
    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
    )

    index_path = Path("data/processed/faiss_index")
    index_path.mkdir(parents=True, exist_ok=True)

    vectorstore.save_local(str(index_path))

    print(f"✓ Built FAISS index with {len(texts)} chunks")
    print(f"✓ Saved FAISS index to {index_path}")


if __name__ == "__main__":
    main()
