import sys
from pathlib import Path
import textwrap

import streamlit as st

# Ensure the project root (which contains `src/`) is on sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.pipeline.rag_pipeline import ClinicalRAGPipeline


@st.cache_resource
def get_pipeline() -> ClinicalRAGPipeline:
    # Reuse a single pipeline instance across interactions
    return ClinicalRAGPipeline(k=3)


def format_sources(sources):
    if not sources:
        return "No sources (likely out of scope)."

    lines = []
    for i, src in enumerate(sources, start=1):
        doc_id = src.get("doc_id")
        topic = src.get("topic")
        source = src.get("source")
        page = src.get("page_number")
        chunk = src.get("chunk_index")
        lines.append(
            f"[{i}] doc_id={doc_id}, topic={topic}, source={source}, "
            f"page={page}, chunk_index={chunk}"
        )
    return "\n".join(lines)


def main():
    st.set_page_config(
        page_title="Clinical Guidelines RAG Assistant",
        layout="wide",
    )

    st.title("🩺 Clinical Guidelines RAG Assistant")
    st.write(
        "Ask questions about the loaded guidelines: "
        "NICE type 2 diabetes (NG28), cardiovascular risk and lipids (NG238), "
        "the NHS infection prevention and control manual, and ICH E6(R2) GCP."
    )

    pipeline = get_pipeline()

    with st.sidebar:
        st.header("Settings")
        k = st.slider(
            "Number of context chunks (k)",
            min_value=1,
            max_value=8,
            value=3,
        )
        # Update pipeline k if user changes it
        pipeline.k = k

        st.markdown(
            "Answers are generated using the same OpenAI model and embeddings "
            "configured in the `.env` file."
        )

    question = st.text_area(
        "Your clinical question",
        value="What HbA1c target is recommended for most adults with type 2 diabetes?",
        height=100,
    )

    if st.button("Run RAG query", type="primary"):
        if not question.strip():
            st.warning("Please enter a question first.")
            return

        with st.spinner("Running ClinicalRAGPipeline..."):
            result = pipeline.answer(question)

        st.subheader("Answer")
        st.write(result["answer"])

        st.subheader("Sources")
        st.code(format_sources(result["sources"]), language="text")

        timing = result.get("timing", {})
        if timing:
            st.subheader("Timing")
            st.write(
                f"Total: {timing.get('total_seconds', 0):.2f}s  |  "
                f"Retrieval: {timing.get('retrieval_seconds', 0):.2f}s  |  "
                f"Generation: {timing.get('generation_seconds', 0):.2f}s"
            )

        st.info(
            "This tool is for exploring how RAG works with official guidelines. "
            "It does not replace local policies or professional clinical judgment."
        )


if __name__ == "__main__":
    main()
