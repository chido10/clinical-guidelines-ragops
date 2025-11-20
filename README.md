# Clinical Guidelines RAGOps

This is my end-to-end Retrieval-Augmented Generation (RAG) project for clinical
guidelines (for example diabetes, cardiovascular disease, infection control and
Good Clinical Practice). I am building it in phases with a strict one-step-at-a-time
rule to ensure each component is well-understood, testable and maintainable.

---

## Phase 0 – Environment Setup

### Step 0.1 – Project Structure

On 18 November 2025, I created the base folder structure for the project inside:

`C:\Users\chido\Desktop\0_clinical-guidelines-ragops_build_guide_v1\clinical-guidelines-ragops`

In this step I:

- Set up separate folders for raw, processed and evaluation data.
- Created a `src` package for the ingestion and RAG pipeline code.
- Added folders for tests, configuration, notebooks and helper scripts.
- Started a `docs/images` folder for documentation screenshots.

**Current project tree (from the terminal):**

![Folder structure – Phase 0 Step 0.1](docs/images/phase0-step0-1-folder-tree.png)

---

### Step 0.2 – Git Initialisation

Also on 18 November 2025, I initialised a local Git repository for this project and
made the first commit.

What I did:

- Ran `git init` in the project root to turn the folder into a Git repository.
- Configured a `.gitignore` file to exclude Python caches, virtual environments,
  local data files under `data/`, and other temporary artefacts.
- Staged the current project structure and created the first commit:

```bash
git add .
git commit -m "chore: initialise project structure (Phase 0 Step 0.1)"
```

![Git status – Phase 0 Step 0.2](docs/images/phase0-step0-2-git-status.png)

---

### Step 0.3 – Python Virtual Environment

I created a dedicated Python virtual environment for this project so that dependencies
are isolated and reproducible.

Commands I ran in the project root:

```bash
py -3 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

With the environment activated, my terminal prompt shows `(venv)` before the path.
The `venv` folder is ignored by Git via `.gitignore`, so it will not be committed to
the repository.

![Virtual environment active – Phase 0 Step 0.3](docs/images/phase0-step0-3-venv-activated.png)

---

### Step 0.4 – Dependencies and Requirements

I created a `requirements.txt` file to pin the core dependencies for this project and
installed them inside the virtual environment.

Contents of `requirements.txt`:

```txt
langchain==0.1.0
langchain-community==0.0.10
langchain-openai==0.0.2
openai==1.6.1

faiss-cpu==1.7.4
pypdf==3.17.4
unstructured==0.11.6

ragas==0.1.1
datasets==2.16.1

langfuse==2.6.3

streamlit==1.29.0
plotly==5.18.0

python-dotenv==1.0.0
pyyaml==6.0.1
pydantic==2.5.3
pandas==2.1.4
numpy==1.26.3

pytest==7.4.3
```

Commands I ran with the virtual environment active:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This ensures that anyone cloning the repository (or re-creating the environment) can
install the exact same versions of the libraries I am using.

![Dependencies installed – Phase 0 Step 0.4](docs/images/phase0-step0-4-pip-install.png)

![Dependencies installed – Phase 0 Step 0.4](docs/images/phase0-step0-4-pip-installed.png)


---

### Step 0.5 – Environment Variables

I created an `.env.example` file to document all required environment variables and
checked that `.env` is ignored by Git.

Contents of `.env.example`:

```bash
OPENAI_API_KEY=sk-your-key-here

# Model names (used by code/config)
OPENAI_MODEL_NAME=gpt-4-1106-preview
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

LANGFUSE_PUBLIC_KEY=pk-lf-your-key-here
LANGFUSE_SECRET_KEY=sk-lf-your-key-here
LANGFUSE_HOST=https://cloud.langfuse.com

TOP_K=3
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

On Windows/PowerShell I copied it to `.env` with:

```bash
Copy-Item .env.example .env
```

Later I will fill `.env` with my real API keys and settings. `.env` remains untracked
because it is already listed in `.gitignore`.


---

### Step 0.6 – Base Configuration (`config.yaml`)

I defined a central `config/config.yaml` file so that paths, model names and core RAG
parameters are not hard-coded in the codebase.

Contents of `config/config.yaml`:

```yaml
app:
  project_name: clinical-guidelines-ragops
  environment: dev

data:
  raw_dir: data/raw
  processed_dir: data/processed
  eval_dir: data/eval
  collections:
    diabetes: data/raw/diabetes
    cvd: data/raw/cvd
    infection_control: data/raw/infection_control
    gcp: data/raw/gcp

models:
  llm:
    provider: openai
    model_name_env: OPENAI_MODEL_NAME
  embedding:
    provider: openai
    model_name_env: OPENAI_EMBEDDING_MODEL

chunking:
  # These read from environment variables defined in .env
  chunk_size_env: CHUNK_SIZE
  chunk_overlap_env: CHUNK_OVERLAP

retrieval:
  # Top-K comes from env so it’s easy to tweak without code changes
  top_k_env: TOP_K
  vector_store: faiss
  index_path: data/processed/faiss_index

eval:
  dataset_dir: data/eval
  ragas:
    enabled: true

observability:
  langfuse:
    enabled: true
    public_key_env: LANGFUSE_PUBLIC_KEY
    secret_key_env: LANGFUSE_SECRET_KEY
    host_env: LANGFUSE_HOST
```

This configuration keeps secrets and tunable parameters in environment variables while
documenting all important paths and defaults in a single place.


---

### Step 0.7 – Phase 0 Sanity Check and Commit

To close Phase 0 I verified that the environment is consistent and recorded the
state in Git.

Commands I ran in the project root:

```bash
# Activate virtual environment (if not already active)
.\venv\Scripts\Activate.ps1

# Confirm top-level layout
ls

# Check status, stage and commit Phase 0 changes
git status
git add .
git status
git commit -m "chore: complete Phase 0 environment setup"
git status
```

Screenshots captured for this step:

- `phase0-step0-7-phase0-clean-git-status.png` – shows `git status` reporting
  "nothing to commit, working tree clean" after the commit.
- `phase0-step0-7-phase0-complete.png` – shows the top-level project structure
  (`config`, `data`, `docs`, `notebooks`, `scripts`, `src`, `tests`, `venv`,
  `.env`, `.env.example`, `.gitignore`, `README.md`, `requirements.txt`) with the
  virtual environment `(venv)` active in the terminal.

![Clean git status – Phase 0 Step 0.7](docs/images/phase0-step0-7-phase0-clean-git-status.png)

![Phase 0 complete – project layout](docs/images/phase0-step0-7-phase0-complete.png)

---

### Phase 0 – Summary

By the end of Phase 0 I have:

- Created a structured project layout under `clinical-guidelines-ragops` with clear
  folders for data, source code, tests, config, notebooks, scripts and docs.
- Initialised a Git repository with sensible `.gitignore` rules so local data,
  virtual environments and secrets are not committed.
- Set up a Python virtual environment (`venv`) and installed pinned dependencies
  from `requirements.txt`.
- Defined environment variable templates in `.env.example` and confirmed `.env`
  is ignored by Git.
- Created a central `config/config.yaml` file to capture paths, model settings and
  RAG parameters in one place.
- Recorded Phase 0 with screenshots of the folder structure, Git status and
  installed dependencies so that the environment setup is reproducible and
  portfolio-ready.

---

## Phase 1 – PDF Ingestion & Chunking

### Step 1.1 – Download Clinical Guideline PDFs

I created a small Python script to download the core clinical guideline PDFs into
`data/raw` so the ingestion pipeline always starts from known files.

Script: `scripts/download_pdfs.py`:

```python
import requests
from pathlib import Path

DOCS = {
    "diabetes": [
        (
            "nice_ng28_type2_diabetes.pdf",
            "https://www.nice.org.uk/guidance/ng28/resources/type-2-diabetes-in-adults-management-pdf-1837338615493",
        ),
    ],
    "cvd": [
        (
            "nice_ng238_cvd_risk_lipid.pdf",
            "https://www.nice.org.uk/guidance/ng238/resources/cardiovascular-disease-risk-assessment-and-reduction-including-lipid-modification-pdf-66143902851781",
        ),
    ],
    "infection_control": [
        (
            "nhs_nipcm_england.pdf",
            "https://www.england.nhs.uk/wp-content/uploads/2022/04/PRN00908-national-infection-prevention-and-control-manual-for-england-v2.10.pdf",
        ),
    ],
    "gcp": [
        (
            "ich_e6r2_gcp_guideline.pdf",
            "https://database.ich.org/sites/default/files/E6_R2_Addendum.pdf",
        ),
    ],
}


def main():
    for topic, docs in DOCS.items():
        for filename, url in docs:
            save_path = Path(f"data/raw/{topic}/{filename}")
            save_path.parent.mkdir(parents=True, exist_ok=True)

            if save_path.exists():
                print(f"✓ Already exists: {filename}")
                continue

            print(f"Downloading {filename}...")
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            save_path.write_bytes(r.content)
            print(f"✓ Saved {filename} to {save_path}")


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m scripts.download_pdfs
```

This downloads:

- NICE NG28 (type 2 diabetes)
- NICE NG238 (CVD/lipids)
- NHS NIPCM (infection prevention and control)
- ICH E6(R2) (Good Clinical Practice)

Screenshots captured for this step:

- `phase1-step1-1-download-pdfs.png` – shows the `python -m scripts.download_pdfs`
  output with successful downloads.
- `phase1-step1-1-download-pdfs-tree.png` – shows the `tree data\raw /F` structure
  with each guideline PDF under the appropriate folder.

![Downloaded PDFs – Phase 1 Step 1.1](docs/images/phase1-step1-1-download-pdfs.png)

![Downloaded PDFs tree – Phase 1 Step 1.1](docs/images/phase1-step1-1-download-pdfs-tree.png)

### Step 1.2 – Extract Text from PDFs into `data/processed`

I wrote an ingestion script that reads each guideline PDF from `data/raw/<topic>/`,
extracts the text using `pypdf` and saves a `.txt` version into `data/processed/<topic>/`.
This keeps a clean separation between raw binary PDFs and extracted text that will
later be chunked for RAG.

Script: `src/pipeline/ingestion.py`:

```python
from pathlib import Path

from pypdf import PdfReader


def extract_pdf_to_text(pdf_path: Path) -> str:
    """
    Extracts text from a single PDF using pypdf.
    Returns the full text as a single string.
    """
    reader = PdfReader(str(pdf_path))
    parts: list[str] = []

    for page in reader.pages:
        text = page.extract_text() or ""
        parts.append(text)

    return "\n\n".join(parts)


def process_topic(topic_dir: Path, output_dir: Path) -> None:
    """
    For a given topic (e.g. data/raw/diabetes), read all PDFs and write
    a corresponding .txt file into data/processed/<topic>/.
    """
    pdf_files = list(topic_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in {topic_dir}, skipping.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    for pdf_path in pdf_files:
        print(f"Extracting text from: {pdf_path}")
        text = extract_pdf_to_text(pdf_path)

        output_path = output_dir / f"{pdf_path.stem}.txt"
        output_path.write_text(text, encoding="utf-8")

        print(f"✓ Wrote text to: {output_path}")


def main() -> None:
    """
    Entry point: walks the data/raw directory and processes each topic
    subfolder (diabetes, cvd, infection_control, gcp).
    """
    raw_root = Path("data/raw")
    processed_root = Path("data/processed")

    topics = ["diabetes", "cvd", "infection_control", "gcp"]

    for topic in topics:
        topic_raw_dir = raw_root / topic
        topic_out_dir = processed_root / topic

        if not topic_raw_dir.exists():
            print(f"Raw topic directory does not exist: {topic_raw_dir}, skipping.")
            continue

        process_topic(topic_raw_dir, topic_out_dir)


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m src.pipeline.ingestion
```

This reads all PDFs under:

- `data/raw/diabetes`
- `data/raw/cvd`
- `data/raw/infection_control`
- `data/raw/gcp`

and writes `.txt` files under the corresponding `data/processed/<topic>/` folders.

Screenshots captured for this step:

- `phase1-step1-2-ingestion-run.png` – shows the console output from
  `python -m src.pipeline.ingestion` with each PDF being processed and text files
  being written.
- `phase1-step1-2-data-processed-tree.png` – shows the `tree data\processed /F`
  structure with one `.txt` file per guideline.

![PDF ingestion run – Phase 1 Step 1.2](docs/images/phase1-step1-2-ingestion-run.png)

![Processed text tree – Phase 1 Step 1.2](docs/images/phase1-step1-2-data-processed-tree.png)


### Step 1.3 – Structured Extraction & Chunking

To align with the Build Guide and prepare for vector search, I added a structured
extraction step that saves all guideline pages into a single JSON file, and then
a chunking step that converts those pages into overlapping text chunks stored in
a Parquet file.

#### Structured extraction: `src/ingestion.py`

This script reads each guideline PDF, extracts text **page by page** and records
metadata such as `doc_id`, `topic`, `source`, and `page_number`. The result is
saved to `data/processed/extracted_documents.json`.

```python
from pathlib import Path
import json
from pypdf import PdfReader


def extract_pdf(filepath: Path):
    """Extract text from a PDF, page by page."""
    reader = PdfReader(str(filepath))
    pages = []

    for i, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        text = text.strip()
        if text:
            pages.append(
                {
                    "page_number": i,
                    "text": text,
                    "char_count": len(text),
                }
            )

    return pages


def main():
    docs = []

    doc_list = [
        ("diabetes", "nice_ng28", "nice_ng28_type2_diabetes.pdf", "NICE"),
        ("cvd", "nice_ng238", "nice_ng238_cvd_risk_lipid.pdf", "NICE"),
        ("infection_control", "nhs_nipcm", "nhs_nipcm_england.pdf", "NHS"),
        ("gcp", "ich_e6r2", "ich_e6r2_gcp_guideline.pdf", "ICH"),
    ]

    for topic, doc_id, filename, source in doc_list:
        filepath = Path(f"data/raw/{topic}/{filename}")
        if not filepath.exists():
            print(f"⚠ Missing: {filepath}")
            continue

        print(f"Extracting: {filename}")
        pages = extract_pdf(filepath)
        print(f"  → {len(pages)} pages with text")

        docs.append(
            {
                "doc_id": doc_id,
                "topic": topic,
                "source": source,
                "filepath": str(filepath),
                "pages": pages,
            }
        )

    output = Path("data/processed/extracted_documents.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(docs, indent=2), encoding="utf-8")
    print(f"\n✓ Saved extracted docs to {output}")


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m src.ingestion
```

This produces a single `extracted_documents.json` that contains all guidelines with
clean metadata and page-level structure.

![Structured ingestion run – Phase 1 Step 1.3](docs/images/phase1-step1-3-ingestion-json-run.png)

#### Chunking: `src/chunking.py`

Next, I created a chunking script that uses `RecursiveCharacterTextSplitter` to
split the page text into overlapping chunks. These chunks are stored in
`data/processed/chunks.parquet` and will be used to build the FAISS vector index.

```python
from pathlib import Path
import json
import pandas as pd
from langchain.text_splitter import RecursiveCharacterTextSplitter


def main():
    input_path = Path("data/processed/extracted_documents.json")
    if not input_path.exists():
        raise FileNotFoundError(f"{input_path} not found. Run ingestion first.")

    with input_path.open(encoding="utf-8") as f:
        docs = json.load(f)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []
    for doc in docs:
        for page in doc["pages"]:
            page_chunks = splitter.split_text(page["text"])
            for i, chunk_text in enumerate(page_chunks):
                chunks.append(
                    {
                        "doc_id": doc["doc_id"],
                        "topic": doc["topic"],
                        "source": doc["source"],
                        "page_number": page["page_number"],
                        "chunk_index": i,
                        "text": chunk_text,
                    }
                )

    df = pd.DataFrame(chunks)
    output = Path("data/processed/chunks.parquet")
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output, index=False)

    print(f"✓ Created {len(df)} chunks")
    print(f"✓ Saved to {output}")


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m src.chunking
```

This creates a Parquet file with one row per chunk, including metadata
(`doc_id`, `topic`, `source`, `page_number`, `chunk_index`). This is the main
input for the FAISS vector store in Phase 2.

![Chunking run – Phase 1 Step 1.3](docs/images/phase1-step1-3-chunking-run.png)

![Chunking run – Phase 1 Step 1.3](docs/images/phase1-step1-3-chunks-head.png)


### Step 1.4 – Sanity Check Extracted Documents & Chunks

Before moving on to vector indexing, I added a small inspection script to verify
that `extracted_documents.json` and `chunks.parquet` look sensible in terms of
document counts, pages, and chunk distribution.

Script: `scripts/inspect_chunks.py`:

```python
from pathlib import Path
import json

import pandas as pd


def inspect_extracted_docs():
    path = Path("data/processed/extracted_documents.json")
    if not path.exists():
        print(f"❌ {path} not found. Run: python -m src.ingestion")
        return

    with path.open(encoding="utf-8") as f:
        docs = json.load(f)

    print(f"\n=== Extracted documents summary ===")
    print(f"Number of documents: {len(docs)}")

    for doc in docs:
        num_pages = len(doc.get("pages", []))
        total_chars = sum(p.get("char_count", 0) for p in doc.get("pages", []))
        print(
            f"- doc_id={doc['doc_id']!r}, topic={doc['topic']!r}, "
            f"pages={num_pages}, total_chars={total_chars}"
        )

    # Show a short sample of the first page of the first doc
    if docs and docs[0].get("pages"):
        sample_text = docs[0]["pages"][0]["text"][:400].replace("\n", " ")
        print("\nSample from first doc, first page (first 400 chars):")
        print(sample_text)


def inspect_chunks():
    path = Path("data/processed/chunks.parquet")
    if not path.exists():
        print(f"❌ {path} not found. Run: python -m src.chunking")
        return

    df = pd.read_parquet(path)
    print(f"\n=== Chunks summary ===")
    print(f"Total chunks: {len(df)}")

    # Chunks per document
    chunks_per_doc = df.groupby("doc_id")["text"].count()
    print("\nChunks per doc_id:")
    print(chunks_per_doc)

    # Chunks per topic
    chunks_per_topic = df.groupby("topic")["text"].count()
    print("\nChunks per topic:")
    print(chunks_per_topic)

    print("\nSample rows:")
    print(df[["doc_id", "topic", "page_number", "chunk_index", "text"]].head())


def main():
    inspect_extracted_docs()
    inspect_chunks()


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m scripts.inspect_chunks
```

This gives me:

- A per-document summary (pages and total characters) for each guideline.
- Chunk counts per `doc_id` and per `topic`.
- A few sample chunk rows including `doc_id`, `topic`, `page_number` and
  `chunk_index`.

![Inspect extracted docs and chunks – Phase 1 Step 1.4](docs/images/phase1-step1-4-inspect-chunks.png)

