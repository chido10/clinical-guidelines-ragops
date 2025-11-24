import time
from typing import Any, Dict, List, Tuple

from langfuse.decorators import observe

from src.pipeline.rag_pipeline import ClinicalRAGPipeline


class MonitoredRAGPipeline(ClinicalRAGPipeline):
    """
    Clinical RAG pipeline with Langfuse tracing and basic timing metrics.

    This class reuses the core behaviour from ClinicalRAGPipeline but wraps
    the main question-answering method with the Langfuse @observe decorator
    so each call is logged as a generation in Langfuse.
    """

    @observe(name="clinical-rag-query", as_type="generation")
    def answer_question(
        self,
        question: str,
        max_tokens: int | None = None,
    ):
        """
        Answer a clinical question with monitoring.

        Returns the same tuple as the base class:
          (answer: str, contexts: list[Document], metadata: dict)
        """
        start = time.perf_counter()

        # Call the core RAG pipeline from the parent class
        answer, contexts, metadata = super().answer_question(
            question=question,
            max_tokens=max_tokens,
        )

        total = time.perf_counter() - start

        # Attach timing info to metadata so we can see it in Langfuse
        if metadata is None:
            metadata = {}

        timing = dict(metadata.get("timing", {}))
        timing["total_seconds"] = total
        metadata["timing"] = timing

        return answer, contexts, metadata
