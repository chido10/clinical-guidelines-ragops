"""
CLI entry-point for asking clinical questions against the FAISS vectorstore
with Langfuse observability enabled.
"""

import time
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langfuse import Langfuse

# Load environment variables (OPENAI_API_KEY, LANGFUSE_* etc.)
load_dotenv()

# Paths & models
BASE_DIR = Path(__file__).resolve().parents[1]
INDEX_PATH = BASE_DIR / "data" / "processed" / "faiss_index"

EMBEDDING_MODEL = "text-embedding-3-small"
# You can override this via OPENAI_MODEL in your .env if you want
DEFAULT_CHAT_MODEL = "gpt-4.1-mini"

PROMPT_TEMPLATE = """You are a clinical guidelines assistant for frontline NHS staff.
You must answer using only the information from the provided context.
If the answer is not contained in the context, say that the guideline extract
does not provide a clear answer and suggest checking the full guideline.

Question:
{question}

Context:
{context}

Answer in clear, concise clinical language suitable for a busy clinician.
"""


def load_vectorstore():
    """Load the FAISS index from disk using the configured embedding model."""
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    vectorstore = FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
    )
    return vectorstore


def build_llm():
    """Build the ChatOpenAI LLM, reading model from env if set."""
    import os

    chat_model = os.getenv("OPENAI_MODEL", DEFAULT_CHAT_MODEL)
    return ChatOpenAI(
        model=chat_model,
        temperature=0,
    )


def make_context_text(docs: List):
    """Join retrieved documents into a single text block for the prompt."""
    parts = []
    for d in docs:
        meta = getattr(d, "metadata", {}) or {}
        prefix = f"[{meta.get('source', meta.get('doc_id', 'unknown'))} | page {meta.get('page', '?')}]"
        parts.append(prefix + "\n" + getattr(d, "page_content", ""))
    return "\n\n---\n\n".join(parts)


def answer_question(question: str, retriever, llm: ChatOpenAI, langfuse: Langfuse):
    """Run the full RAG pipeline and log the result to Langfuse."""
    start_total = time.perf_counter()

    # 1) Retrieval
    start_retrieval = time.perf_counter()
    docs = retriever.invoke(question)
    retrieval_time = time.perf_counter() - start_retrieval

    context_text = make_context_text(docs)

    # 2) LLM generation
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    messages = prompt.invoke(
        {"question": question, "context": context_text}
    ).to_messages()

    start_gen = time.perf_counter()
    response = llm.invoke(messages)
    generation_time = time.perf_counter() - start_gen

    total_time = time.perf_counter() - start_total
    answer = response.content

    # 3) Langfuse logging: one "generation" observation with input + output
    with langfuse.start_as_current_observation(
        as_type="generation",
        name="clinical-rag-cli",
        input={
            "question": question,
            "context_preview": context_text[:4000],
            "num_retrieved_docs": len(docs),
        },
        output={
            "answer": answer,
            "timings": {
                "retrieval": retrieval_time,
                "generation": generation_time,
                "total": total_time,
            },
        },
    ):
        # We don't need to do anything inside the context body –
        # the observation is created on enter with the given input/output.
        pass

    timings = {
        "retrieval": retrieval_time,
        "generation": generation_time,
        "total": total_time,
    }
    return answer, docs, timings


def main():
    print("Using embedding model for retrieval:", EMBEDDING_MODEL)
    print("Loading FAISS index from:", INDEX_PATH)

    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    llm = build_llm()
    langfuse = Langfuse()

    # For now, we run a single test question (same as earlier examples)
    test_question = "What HbA1c target is recommended for most adults with type 2 diabetes?"

    print("\n" + "=" * 80)
    print("QUESTION:", test_question)
    print("=" * 80)

    answer, docs, timings = answer_question(test_question, retriever, llm, langfuse)

    print("\nANSWER:\n" + answer + "\n")
    print("SOURCES:")
    for idx, d in enumerate(docs, start=1):
        meta = getattr(d, "metadata", {}) or {}
        print(
            f"  [{idx}] doc_id={meta.get('doc_id', meta.get('source', 'unknown'))} "
            f"topic={meta.get('topic', 'unknown')} page={meta.get('page', '?')}"
        )

    print(
        f"\nTIMING: total={timings['total']:.2f}s "
        f"(retrieval={timings['retrieval']:.2f}s, generation={timings['generation']:.2f}s)"
    )


if __name__ == "__main__":
    main()
