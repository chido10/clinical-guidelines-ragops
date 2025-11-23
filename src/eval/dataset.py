from pathlib import Path
import json
from typing import List, Dict

from datasets import Dataset


def load_eval_dataset(path: str = "data/eval/clinical_rag_eval_seed.jsonl") -> Dataset:
    """
    Load the clinical RAG evaluation dataset from a JSONL file into a
    Hugging Face Dataset.

    Each line in the JSONL file is a dict with keys:
    - id
    - question
    - reference_answer
    - topic
    - doc_id
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(
            f"{p} not found. Make sure you've created the eval file for Phase 4 Step 4.2."
        )

    records: List[Dict] = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            records.append(json.loads(line))

    if not records:
        raise ValueError(f"{p} is empty – add at least one evaluation example.")

    return Dataset.from_list(records)
