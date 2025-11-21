from src.pipeline.rag_pipeline import ClinicalRAGPipeline


def main():
    pipeline = ClinicalRAGPipeline(k=3)

    queries = [
        "What HbA1c target is recommended for most adults with type 2 diabetes?",
        "How should cardiovascular risk be assessed and managed in adults?",
        "What are the general principles of infection prevention and control?",
        "Briefly explain the purpose of Good Clinical Practice (GCP).",
        # Deliberately out-of-scope question to exercise guardrails:
        "Who won the FIFA World Cup in 2022?",
    ]

    for q in queries:
        print("\n" + "=" * 80)
        print(f"QUESTION: {q}")
        print("=" * 80)

        result = pipeline.answer(q)

        print("\nANSWER:")
        print(result["answer"])
        print("\nSOURCES:")

        for i, src in enumerate(result["sources"], start=1):
            print(
                f"[{i}] doc_id={src['doc_id']} "
                f"topic={src['topic']} "
                f"source={src['source']} "
                f"page={src['page_number']} "
                f"chunk_index={src['chunk_index']}"
            )

        t = result["timing"]
        print(
            f"\nTIMING: total={t['total_seconds']:.2f}s "
            f"(retrieval={t['retrieval_seconds']:.2f}s, "
            f"generation={t['generation_seconds']:.2f}s)"
        )


if __name__ == "__main__":
    main()
