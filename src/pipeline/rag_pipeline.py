from __future__ import annotations

import os
import time
from typing import Any, Dict, List

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.pipeline.retriever import GuidelineRetriever


load_dotenv()


class ClinicalRAGPipeline:
    """
    Simple clinical RAG pipeline for guidelines.

    - Uses GuidelineRetriever (FAISS + OpenAI embeddings) to get top-k chunks.
    - Uses an OpenAI chat model to generate an answer grounded in those chunks.
    - Applies basic guardrails:
      * Rejects clearly out-of-scope questions (non-clinical / non-guideline).
      * Always reminds that answers do not replace clinical judgment.
    - Returns answer text, source metadata and basic latency info.
    """

    def __init__(self, k: int = 3):
        self.k = k

        model_name = os.getenv("OPENAI_MODEL_NAME")
        if not model_name:
            raise RuntimeError(
                "OPENAI_MODEL_NAME is not set. Check your .env configuration."
            )

        # Deterministic+grounded answers → temperature 0
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.0,
        )

        # Reuse the FAISS-backed retriever
        self.retriever = GuidelineRetriever()

        # Very simple scope keywords – enough to catch obviously out-of-scope queries.
        self.scope_keywords = [
            "diabetes",
            "type 2",
            "type2",
            "hbA1c",
            "hba1c",
            "cardiovascular",
            "cvd",
            "lipid",
            "cholesterol",
            "statin",
            "infection",
            "infection prevention",
            "infection control",
            "ipc",
            "hand hygiene",
            "clinical trial",
            "trial",
            "good clinical practice",
            "gcp",
            "protocol",
        ]

    def _in_scope(self, question: str) -> bool:
        """
        Very simple scope check: if none of the clinical keywords are present,
        treat the question as out of scope for these guidelines.
        """
        q_lower = question.lower()
        return any(kw in q_lower for kw in self.scope_keywords)

    def _build_prompt(self, question: str, contexts: List[str]) -> List[Dict[str, str]]:
        """
        Build a chat-style prompt with a system message and user message.
        """
        context_block = "\n\n---\n\n".join(contexts)

        system_msg = (
            "You are a clinical assistant helping clinicians understand official "
            "guidelines (NICE, NHS, ICH GCP). "
            "Answer the user's question using ONLY the information in the provided "
            "CONTEXT. Do not invent new recommendations.\n\n"
            "If the answer is not clearly supported by the context, say "
            "\"I don't know based on these guidelines\".\n\n"
            "Always include a brief disclaimer that your answer does not replace "
            "professional clinical judgment or local policies."
        )

        user_msg = (
            f"QUESTION:\n{question}\n\n"
            f"CONTEXT:\n{context_block}\n\n"
            "INSTRUCTIONS:\n"
            "- Give a concise, clinically safe answer.\n"
            "- Refer to the guideline content in natural language (e.g. "
            "\"The NICE type 2 diabetes guideline recommends...\"), "
            "but do not fabricate section numbers.\n"
            "- If the context is weak or ambiguous, say you are unsure based on "
            "these guidelines.\n"
        )

        return [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ]

    def answer(self, question: str) -> Dict[str, Any]:
        """
        Run a full RAG call:
        - Guardrail: reject clearly out-of-scope questions.
        - Retrieve top-k chunks.
        - Build a grounded prompt.
        - Call the LLM.
        - Return answer + sources + simple timing metrics.
        """
        # Basic scope guardrail
        if not self._in_scope(question):
            msg = (
                "This assistant is limited to questions about the loaded clinical "
                "guidelines: NICE type 2 diabetes (NG28), cardiovascular risk and "
                "lipids (NG238), the NHS infection prevention and control manual, "
                "and ICH E6(R2) Good Clinical Practice.\n\n"
                "Your question appears to be outside this scope, so I cannot answer "
                "it safely based on these documents."
            )
            return {
                "question": question,
                "answer": msg,
                "sources": [],
                "timing": {
                    "total_seconds": 0.0,
                    "retrieval_seconds": 0.0,
                    "generation_seconds": 0.0,
                },
            }

        start_time = time.perf_counter()

        # Retrieve relevant chunks
        docs = self.retriever.retrieve(question, k=self.k)

        retrieval_done = time.perf_counter()

        contexts = [d.page_content for d in docs]
        messages = self._build_prompt(question, contexts)

        # Call the LLM
        response = self.llm.invoke(messages)

        end_time = time.perf_counter()

        answer_text = response.content if hasattr(response, "content") else str(response)

        # Add a simple disclaimer if the model somehow omitted it
        disclaimer = (
            "\n\nNote: This answer is based on the loaded guidelines and does not "
            "replace clinical judgment or local policies."
        )
        if disclaimer.strip() not in answer_text:
            answer_text = answer_text.strip() + disclaimer

        sources = []
        for d in docs:
            meta = d.metadata or {}
            sources.append(
                {
                    "doc_id": meta.get("doc_id"),
                    "topic": meta.get("topic"),
                    "source": meta.get("source"),
                    "page_number": meta.get("page_number"),
                    "chunk_index": meta.get("chunk_index"),
                }
            )

        return {
            "question": question,
            "answer": answer_text,
            "sources": sources,
            "timing": {
                "total_seconds": end_time - start_time,
                "retrieval_seconds": retrieval_done - start_time,
                "generation_seconds": end_time - retrieval_done,
            },
        }
