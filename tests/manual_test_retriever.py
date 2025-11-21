from src.pipeline.retriever import GuidelineRetriever


def main():
    retriever = GuidelineRetriever()

    queries = [
        "What is the target HbA1c for adults with type 2 diabetes?",
        "How should cardiovascular risk be assessed and managed?",
        "What are hand hygiene guidelines?",
        "What is the purpose of Good Clinical Practice?",
    ]

    for q in queries:
        print("\n" + "=" * 80)
        print(f"Query: {q}")
        print("-" * 80)

        docs = retriever.retrieve(q, k=3)

        for i, doc in enumerate(docs, start=1):
            meta = doc.metadata
            snippet = doc.page_content[:300].replace("\n", " ")
            print(
                f"[{i}] source={meta.get('source')} "
                f"doc_id={meta.get('doc_id')} "
                f"topic={meta.get('topic')} "
                f"page={meta.get('page_number')} "
                f"chunk_index={meta.get('chunk_index')}"
            )
            print(f"    {snippet}")
            print()


if __name__ == "__main__":
    main()
