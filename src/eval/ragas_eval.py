from pathlib import Path
from typing import Any, Dict, List

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import answer_relevancy, faithfulness, context_precision
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from src.eval.dataset import load_eval_dataset
from src.pipeline.rag_pipeline import ClinicalRAGPipeline
from src.pipeline.retriever import GuidelineRetriever
import os


def build_ragas_dataset(
    eval_ds: Dataset,
    pipeline: ClinicalRAGPipeline,
    retriever: GuidelineRetriever | None = None,
    k: int | None = None,
) -> Dataset:
    """
    Generate model answers and retrieval contexts for each evaluation question
    and convert them into a RAGAS-compatible Dataset.

    Output schema (per RAGAS docs):

    - question: str
    - answer: str
    - contexts: List[str]
    - ground_truth: str
    """
    if retriever is None:
        retriever = pipeline.retriever

    if k is None:
        k = pipeline.k

    questions: List[str] = []
    answers: List[str] = []
    contexts_list: List[List[str]] = []
    ground_truths: List[str] = []

    for row in eval_ds:
        q = row["question"]
        gt = row["reference_answer"]

        # Use the RAG pipeline to generate an answer
        result = pipeline.answer(q)
        answer_text = result["answer"]

        # For RAGAS we also need the contexts explicitly as text
        docs = retriever.retrieve(q, k=k)
        contexts = [d.page_content for d in docs]

        questions.append(q)
        answers.append(answer_text)
        contexts_list.append(contexts)
        ground_truths.append(gt)

    ragas_ds = Dataset.from_dict(
        {
            "question": questions,
            "answer": answers,
            "contexts": contexts_list,
            "ground_truth": ground_truths,
        }
    )
    return ragas_ds


def run_ragas_evaluation(
    ragas_ds: Dataset,
) -> Dict[str, Any]:
    """
    Run a small set of RAGAS metrics over the dataset.

    Metrics:
    - answer_relevancy
    - faithfulness
    - context_precision
    """
    model_name = os.getenv("OPENAI_MODEL_NAME")
    emb_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")

    if not model_name:
        raise RuntimeError("OPENAI_MODEL_NAME is not set in the environment.")
    if not emb_model_name:
        raise RuntimeError("OPENAI_EMBEDDING_MODEL is not set in the environment.")

    llm = ChatOpenAI(model=model_name, temperature=0.0)
    embeddings = OpenAIEmbeddings(model=emb_model_name)

    result = evaluate(
        ragas_ds,
        metrics=[answer_relevancy, faithfulness, context_precision],
        llm=llm,
        embeddings=embeddings,
    )
    return result


def main() -> None:
    """
    Convenience entry-point so this module can be used as a script if needed.
    """
    eval_ds = load_eval_dataset()
    pipeline = ClinicalRAGPipeline(k=3)

    ragas_ds = build_ragas_dataset(eval_ds, pipeline)
    result = run_ragas_evaluation(ragas_ds)

    print("RAGAS evaluation results:")
    for metric_name, value in result.items():
        print(f"  {metric_name}: {value}")


if __name__ == "__main__":
    main()
