from pathlib import Path
import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


def load_vectorstore():
    load_dotenv()

    embedding_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
    if not embedding_model_name:
        raise RuntimeError("OPENAI_EMBEDDING_MODEL is not set in the environment.")

    print(f"Using embedding model: {embedding_model_name}")

    embeddings = OpenAIEmbeddings(model=embedding_model_name)

    index_path = Path("data/processed/faiss_index")
    if not index_path.exists():
        raise FileNotFoundError(
            f"{index_path} not found. Run: python -m src.vectorstore first."
        )

    print(f"Loading FAISS index from: {index_path}")
    vectorstore = FAISS.load_local(
        str(index_path),
        embeddings,
    )

    return vectorstore

def run_test_queries(vectorstore):
    queries = [
        "What is the recommended HbA1c target for most adults with type 2 diabetes?",
        "How should cardiovascular risk be assessed and managed?",
        "What are key infection prevention and control principles?",
        "What is the purpose of Good Clinical Practice (GCP)?",
    ]

    for q in queries:
        print("\n" + "=" * 80)
        print(f"Query: {q}")
        print("-" * 80)

        results = vectorstore.similarity_search(q, k=3)
        for i, doc in enumerate(results, start=1):
            meta = doc.metadata
            snippet = doc.page_content[:400].replace("\n", " ")
            print(
                f"[{i}] doc_id={meta.get('doc_id')}, "
                f"topic={meta.get('topic')}, "
                f"page={meta.get('page_number')}, "
                f"chunk_index={meta.get('chunk_index')}"
            )
            print(f"    {snippet}")
            print()


def main():
    vs = load_vectorstore()
    run_test_queries(vs)


if __name__ == "__main__":
    main()
