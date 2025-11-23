from src.eval.dataset import load_eval_dataset
from src.eval.ragas_eval import build_ragas_dataset, run_ragas_evaluation
from src.pipeline.rag_pipeline import ClinicalRAGPipeline


def main():
    print("Loading evaluation dataset...")
    eval_ds = load_eval_dataset()
    print(eval_ds)

    print("\nInitialising ClinicalRAGPipeline...")
    pipeline = ClinicalRAGPipeline(k=3)

    print("\nBuilding RAGAS dataset (questions, answers, contexts, ground_truth)...")
    ragas_ds = build_ragas_dataset(eval_ds, pipeline)
    print(ragas_ds)

    print("\nRunning RAGAS evaluation (answer_relevance, faithfulness, context_precision)...")
    result = run_ragas_evaluation(ragas_ds)

    print("\nRAGAS evaluation results:")
    for metric_name, value in result.items():
        print(f"  {metric_name}: {value}")


if __name__ == "__main__":
    main()
