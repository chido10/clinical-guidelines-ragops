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


### Phase 1 – Summary

By the end of Phase 1 I have:

- Downloaded a small but clinically meaningful set of guideline PDFs covering
  diabetes (NICE NG28), cardiovascular disease/lipids (NICE NG238), infection
  prevention and control (NHS NIPCM) and Good Clinical Practice (ICH E6(R2)).
- Implemented a basic ingestion step (`src/pipeline/ingestion.py`) that can
  convert PDFs into plain text files under `data/processed/<topic>/` for simple
  debugging and inspection.
- Built a structured extractor (`src/ingestion.py`) that captures page-level
  text and metadata into `data/processed/extracted_documents.json`.
- Implemented a chunking step (`src/chunking.py`) using
  `RecursiveCharacterTextSplitter` to create overlapping chunks and saved them
  to `data/processed/chunks.parquet` ready for vector indexing.
- Added an inspection script (`scripts/inspect_chunks.py`) to sanity-check both
  the extracted documents and the chunk distribution across topics and
  guidelines.
- Recorded the ingestion and chunking pipeline with screenshots of the download
  process, processed data tree, structured extraction, chunking run and sanity
  checks so the whole Phase 1 flow is transparent and reproducible.

![Clean git status – Phase 1 Step 1.5](docs/images/phase1-step1-5-phase1-clean-git-status.png)


## Phase 2 – Vector Store & Retrieval

### Step 2.1 – Build FAISS Vector Store from Chunks

With the chunks prepared in `data/processed/chunks.parquet`, I created a script to
build a FAISS vector store using OpenAI embeddings and save it under
`data/processed/faiss_index`.

Script: `src/vectorstore.py`:

```python
from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


def main() -> None:
    load_dotenv()

    chunks_path = Path("data/processed/chunks.parquet")
    if not chunks_path.exists():
        raise FileNotFoundError(
            f"{chunks_path} not found. Run: python -m src.chunking first."
        )

    df = pd.read_parquet(chunks_path)

    texts = df["text"].tolist()
    metadatas = df[
        ["doc_id", "topic", "source", "page_number", "chunk_index"]
    ].to_dict(orient="records")

    embedding_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
    if not embedding_model_name:
        raise RuntimeError("OPENAI_EMBEDDING_MODEL is not set in the environment.")

    print(f"Using embedding model: {embedding_model_name}")
    print(f"Number of chunks to index: {len(texts)}")

    embeddings = OpenAIEmbeddings(model=embedding_model_name)

    print("Building FAISS index...")
    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
    )

    index_path = Path("data/processed/faiss_index")
    index_path.mkdir(parents=True, exist_ok=True)

    vectorstore.save_local(str(index_path))

    print(f"✓ Built FAISS index with {len(texts)} chunks")
    print(f"✓ Saved FAISS index to {index_path}")


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m src.vectorstore
```

This reads all chunks from `data/processed/chunks.parquet`, embeds them using the
OpenAI embedding model specified in `OPENAI_EMBEDDING_MODEL`, and stores both the
FAISS index and accompanying metadata files under `data/processed/faiss_index`.

Screenshots captured for this step:

- `phase2-step2-1-build-faiss-index.png` – shows the console output from
  `python -m src.vectorstore` including the total number of chunks and confirmation
  of the saved index. When running python -m src.vectorstore.
  
  The Warning: model not found. Using cl100k_base encoding. This is just the tokenizer falling back to cl100k_base for text-embedding-3-small. FAISS index still built successfully (664 chunks). 

- `phase2-step2-1-faiss-index-tree.png` – shows the `tree data\processed\faiss_index /F`
  structure with the underlying FAISS files.

![Build FAISS index – Phase 2 Step 2.1](docs/images/phase2-step2-1-build-faiss-index.png)

![FAISS index files – Phase 2 Step 2.1](docs/images/phase2-step2-1-faiss-index-tree.png)


### Step 2.2 – Load FAISS Index and Run Test Retrieval Queries

To verify that the FAISS index works as expected, I added a small smoke-test
script that loads the index and runs a few fixed clinical queries against it,
printing the top results with metadata and text snippets.

Script: `scripts/test_retrieval.py`:

```python
from pathlib import Path
import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


def load_vectorstore():
    load_dotenv()

    embedding_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
    if not embedding_model_name:
        raise RuntimeError("OPENAI_EMBEDDING_MODEL is not set in the environment.")

    print(f"Using embedding model: {embedding_model_name}")

    embeddings = OpenAIEmbeddings(model=embedding_model_name)

    index_path = Path("data/processed/faiss_index")
    if not index_path.exists():
        raise FileNotFoundError(
            f"{index_path} not found. Run: python -m src.vectorstore first."
        )

    print(f"Loading FAISS index from: {index_path}")
    vectorstore = FAISS.load_local(
        str(index_path),
        embeddings,
    )

    return vectorstore


def run_test_queries(vectorstore):
    queries = [
        "What is the recommended HbA1c target for most adults with type 2 diabetes?",
        "How should cardiovascular risk be assessed and managed?",
        "What are key infection prevention and control principles?",
        "What is the purpose of Good Clinical Practice (GCP)?",
    ]

    for q in queries:
        print("\n" + "=" * 80)
        print(f"Query: {q}")
        print("-" * 80)

        results = vectorstore.similarity_search(q, k=3)
        for i, doc in enumerate(results, start=1):
            meta = doc.metadata
            snippet = doc.page_content[:400].replace("\n", " ")
            print(
                f"[{i}] doc_id={meta.get('doc_id')}, "
                f"topic={meta.get('topic')}, "
                f"page={meta.get('page_number')}, "
                f"chunk_index={meta.get('chunk_index')}"
            )
            print(f"    {snippet}")
            print()


def main():
    vs = load_vectorstore()
    run_test_queries(vs)


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m scripts.test_retrieval
```

This confirms that:

- Diabetes-style questions retrieve chunks from the diabetes guideline (NICE NG28).
- Cardiovascular questions retrieve chunks from the CVD/lipid guideline (NICE NG238).
- Infection prevention questions hit the NIPCM guideline.
- GCP questions hit the ICH E6(R2) guideline.

![Test retrieval against FAISS index – Phase 2 Step 2.2](docs/images/phase2-step2-2-test-retrieval.png)


### Step 2.3 – GuidelineRetriever Helper Class

To make retrieval reusable across the project, I wrapped FAISS loading and
similarity search in a `GuidelineRetriever` class under `src/pipeline/retriever.py`.

This class:

- Loads the FAISS index from `data/processed/faiss_index`.
- Constructs an `OpenAIEmbeddings` instance from `OPENAI_EMBEDDING_MODEL`.
- Exposes simple methods to retrieve top-k chunks or (chunk, score) pairs.

```python
from pathlib import Path
from typing import List, Tuple

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
import os


load_dotenv()


class GuidelineRetriever:
    """Retrieves relevant chunks from the FAISS clinical guideline index."""

    def __init__(self, index_path: str = "data/processed/faiss_index"):
        self.index_path = Path(index_path)

        if not self.index_path.exists():
            raise FileNotFoundError(
                f"{self.index_path} not found. "
                "Make sure you've built the FAISS index first "
                "with: python -m src.vectorstore"
            )

        embedding_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
        if not embedding_model_name:
            raise RuntimeError(
                "OPENAI_EMBEDDING_MODEL is not set. "
                "Check your .env and environment loading."
            )

        print(f"Using embedding model for retrieval: {embedding_model_name}")
        self.embeddings = OpenAIEmbeddings(model=embedding_model_name)

        print(f"Loading FAISS index from: {self.index_path}")
        self.vectorstore = FAISS.load_local(
            str(self.index_path),
            self.embeddings,
        )

    def retrieve(self, query: str, k: int = 3) -> List[Document]:
        """Return top-k matching documents for a query."""
        return self.vectorstore.similarity_search(query, k=k)

    def retrieve_with_scores(self, query: str, k: int = 3) -> List[Tuple[Document, float]]:
        """Return (document, score) pairs for a query."""
        return self.vectorstore.similarity_search_with_score(query, k=k)
```

I also added a small manual test script at `tests/manual_test_retriever.py`:

```python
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
```

Command I ran to test it:

```bash
python -m tests.manual_test_retriever
```

![Manual retriever test – Phase 2 Step 2.3](docs/images/phase2-step2-3-manual-test-retriever.png)

![Manual retriever test – Phase 2 Step 2.3](docs/images/phase2-step2-3-manual-test-retriever_a.png)


## Phase 3 – RAG Pipeline

### Step 3.1 – ClinicalRAGPipeline (Retriever + LLM)

With the FAISS index and retriever working, I created a `ClinicalRAGPipeline`
class that wires the retriever together with an OpenAI chat model to generate
grounded answers from the guideline chunks.

The pipeline:

- Uses `GuidelineRetriever` to fetch top-k relevant chunks.
- Builds a chat-style prompt with a system message that enforces grounding.
- Calls the OpenAI chat model specified by `OPENAI_MODEL_NAME`.
- Returns the answer text, source metadata and simple timing metrics.

`src/pipeline/rag_pipeline.py`:

```python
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
            "\"I don't know based on these guidelines\"."
        )

        user_msg = (
            f"QUESTION:\n{question}\n\n"
            f"CONTEXT:\n{context_block}\n\n"
            "INSTRUCTIONS:\n"
            "- Give a concise, clinically safe answer.\n"
            "- Refer to the guideline content in natural language (e.g. "
            "\"The NICE type 2 diabetes guideline recommends...\"), "
            "but do not fabricate section numbers.\n"
        )

        return [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ]

    def answer(self, question: str) -> Dict[str, Any]:
        """
        Run a full RAG call:
        - Retrieve top-k chunks.
        - Build a grounded prompt.
        - Call the LLM.
        - Return answer + sources + simple timing metrics.
        """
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
```

For quick manual testing, I added `scripts/run_rag_cli.py`:

```python
from src.pipeline.rag_pipeline import ClinicalRAGPipeline


def main():
    pipeline = ClinicalRAGPipeline(k=3)

    queries = [
        "What HbA1c target is recommended for most adults with type 2 diabetes?",
        "How should cardiovascular risk be assessed and managed in adults?",
        "What are the general principles of infection prevention and control?",
        "Briefly explain the purpose of Good Clinical Practice (GCP).",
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
```

Command I ran:

```bash
python -m scripts.run_rag_cli
```

This gives me a simple end-to-end RAG experience in the terminal: question →
retrieval → grounded answer → sources → timing.

The Warning: model not found. Using cl100k_base encoding. line comes from the tokenizer library when using text-embedding-3-small. It falls back to cl100k_base which is correct for this model family. The embeddings, FAISS index, retrieval and RAG answers all work as expected

![RAG CLI run – Phase 3 Step 3.1](docs/images/phase3-step3-1-rag-cli-run.png)

![RAG CLI run – Phase 3 Step 3.1](docs/images/phase3-step3-1-rag-cli-run_a.png)



### Step 3.2 – Basic Guardrails (Scope Check + Disclaimer)

To avoid accidentally answering non-clinical questions or going beyond the scope
of the loaded guidelines, I added simple guardrails to the `ClinicalRAGPipeline`:

- A keyword-based scope check that rejects clearly out-of-scope questions
  (for example, football scores, general trivia).
- A requirement that every answer includes a short disclaimer stating that it
  does not replace clinical judgment or local policies.

Updated `src/pipeline/rag_pipeline.py` (key parts):

```python
class ClinicalRAGPipeline:
    """
    Simple clinical RAG pipeline for guidelines.

    - Uses GuidelineRetriever (FAISS + OpenAI embeddings) to get top-k chunks.
    - Uses an OpenAI chat model to generate an answer grounded in those chunks.
    - Applies basic guardrails:
      * Rejects clearly out-of-scope questions (non-clinical / non-guideline).
      * Always reminds that answers do not replace clinical judgment.
    """

    def __init__(self, k: int = 3):
        ...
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
        q_lower = question.lower()
        return any(kw in q_lower for kw in self.scope_keywords)

    def answer(self, question: str) -> Dict[str, Any]:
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

        ...
        response = self.llm.invoke(messages)
        ...
        answer_text = response.content if hasattr(response, "content") else str(response)

        # Add a simple disclaimer if the model somehow omitted it
        disclaimer = (
            "\n\nNote: This answer is based on the loaded guidelines and does not "
            "replace clinical judgment or local policies."
        )
        if disclaimer.strip() not in answer_text:
            answer_text = answer_text.strip() + disclaimer
        ...
```

I also updated `scripts/run_rag_cli.py` to include an out-of-scope question to
exercise the guardrail:

```python
queries = [
    "What HbA1c target is recommended for most adults with type 2 diabetes?",
    "How should cardiovascular risk be assessed and managed in adults?",
    "What are the general principles of infection prevention and control?",
    "Briefly explain the purpose of Good Clinical Practice (GCP).",
    # Deliberately out-of-scope question to exercise guardrails:
    "Who won the FIFA World Cup in 2022?",
]
```

Command I ran:

```bash
python -m scripts.run_rag_cli
```

For the football query, the pipeline now returns a clear “out of scope”
message, no sources and zero timing, demonstrating that it will not attempt to
hallucinate answers for non-guideline questions.

![Guardrails CLI run – Phase 3 Step 3.2](docs/images/phase3-step3-2-guardrails-cli.png)

![Guardrails CLI run – Phase 3 Step 3.2](docs/images/phase3-step3-2-guardrails-cli_a.png)

### Phase 3 – Summary

By the end of Phase 3 I have:

- Wrapped the FAISS-based retrieval into a reusable `GuidelineRetriever` helper
  (`src/pipeline/retriever.py`) and manually tested it using
  `tests/manual_test_retriever.py`.
- Built an end-to-end `ClinicalRAGPipeline` in `src/pipeline/rag_pipeline.py`
  that:
  - Uses the FAISS index and OpenAI embeddings to retrieve relevant chunks.
  - Constructs a grounded chat-style prompt combining the question and the
    retrieved context.
  - Calls an OpenAI chat model (via `ChatOpenAI`) to generate concise,
    clinically oriented answers.
  - Returns answer text, source metadata (doc_id, topic, source, page, chunk
    index) and simple timing metrics for observability.
- Added a CLI script `scripts/run_rag_cli.py` to exercise the full pipeline from
  the terminal with a small set of representative clinical questions (diabetes,
  CVD, infection prevention and control, and GCP).
- Implemented basic guardrails in the RAG pipeline:
  - A simple keyword-based in-scope check to avoid answering obviously
    non-clinical questions.
  - A consistent disclaimer to remind users that responses do not replace
    clinical judgment or local organisational policies.
- Documented the pipeline and guardrails in the README with screenshots showing
 :
  - End-to-end RAG answers with sources and timing.
  - Guardrail behaviour for a deliberately out-of-scope query.

![Clean git status – Phase 3 Step 3.3](docs/images/phase3-step3-3-phase3-clean-git-status.png)


## Phase 4 – RAG Evaluation

### Step 4.1 – Install RAGAS and Evaluation Dependencies

For Phase 4 I am going to evaluate the quality of my RAG pipeline using RAGAS
metrics (for example, context precision and faithfulness). To prepare for this, I
added the core evaluation libraries to `requirements.txt` and installed them in
my virtual environment.

Packages added to `requirements.txt`:

```text
ragas
datasets
evaluate
```

I then ran:

```bash
pip install -r requirements.txt
```

This installed RAGAS and the supporting libraries so that I can later build an
evaluation dataset (questions, answers and contexts) and run RAGAS metrics over
the outputs of my `ClinicalRAGPipeline`.

![RAGAS + eval dependencies install – Phase 4 Step 4.1](docs/images/phase4-step4-1-ragas-install.png)


### Step 4.2 – Create Evaluation Dataset and Loader

To prepare for RAGAS-based evaluation, I created a small seed evaluation dataset
and a loader that turns it into a Hugging Face Dataset.

The dataset is stored as JSONL at:

- `data/eval/clinical_rag_eval_seed.jsonl`

Each line is a JSON object with:

- `id` – a stable identifier for the question.
- `question` – the user question to evaluate.
- `reference_answer` – a short reference answer based on the guideline.
- `topic` – high-level area (for example, diabetes, cvd, infection_control, gcp).
- `doc_id` – the source guideline identifier (for example, nice_ng28, ich_e6r2).

I added an `eval` package under `src` with a dataset loader:

`src/eval/dataset.py`:

```python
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
```

For a quick sanity check I added `scripts/inspect_eval_dataset.py`:

```python
from src.eval.dataset import load_eval_dataset


def main():
    ds = load_eval_dataset()

    print("Loaded evaluation dataset:")
    print(ds)

    print("\nFirst 3 rows:")
    n = min(3, len(ds))
    for i in range(n):
        row = ds[i]
        print(f"\nRow {i}:")
        print(row)


if __name__ == "__main__":
    main()
```

Command I ran:

```bash
python -m scripts.inspect_eval_dataset
```

This confirms that the evaluation examples load correctly into a Dataset object
and are ready to be used in later steps when wiring up RAGAS metrics.

![Eval dataset inspect – Phase 4 Step 4.2](docs/images/phase4-step4-2-eval-dataset-inspect.png)



### Step 4.3 – Connect ClinicalRAGPipeline to RAGAS and Run First Evaluation

With a seed evaluation dataset in place, I wired my `ClinicalRAGPipeline` into
RAGAS so that I can score the quality of generated answers against reference
answers and retrieved contexts.

I added `src/eval/ragas_eval.py` with two main helpers:

- `build_ragas_dataset(...)` – runs the pipeline over each evaluation question,
  collects the model answer and the retrieved contexts, and builds a
  RAGAS-compatible Dataset with the columns:
  - `question`
  - `answer`
  - `contexts`
  - `ground_truth`
- `run_ragas_evaluation(...)` – calls `ragas.evaluate` with a small set of core
  metrics (answer relevance, faithfulness, context precision) using the same
  OpenAI chat model and embeddings as the main RAG pipeline.

`src/eval/ragas_eval.py` (key structure):

```python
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
    ...
    for row in eval_ds:
        q = row["question"]
        gt = row["reference_answer"]

        result = pipeline.answer(q)
        answer_text = result["answer"]

        docs = retriever.retrieve(q, k=k)
        contexts = [d.page_content for d in docs]

        ...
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
):
    model_name = os.getenv("OPENAI_MODEL_NAME")
    emb_model_name = os.getenv("OPENAI_EMBEDDING_MODEL")
    llm = ChatOpenAI(model=model_name, temperature=0.0)
    embeddings = OpenAIEmbeddings(model=emb_model_name)

    result = evaluate(
        ragas_ds,
        metrics=[answer_relevancy, faithfulness, context_precision],
        llm=llm,
        embeddings=embeddings,
    )
    return result
```

For convenience I also added a CLI wrapper:

`scripts/run_ragas_eval.py`:

```python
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
```

Command I ran:

```bash
python -m scripts.run_ragas_eval
```

This produces a small metrics summary (answer_relevance, faithfulness and
context_precision) over the seed evaluation set, giving me an initial baseline
for the quality and grounding of my clinical RAG pipeline.

![RAGAS evaluation CLI run – Phase 4 Step 4.3](docs/images/phase4-step4-3-ragas-eval-cli.png)


### Phase 4 – Summary

By the end of Phase 4 I have:

- Installed RAGAS and its core dependencies (`ragas`, `datasets`, `evaluate`) and
  documented them in `requirements.txt`.
- Created a seed evaluation dataset at
  `data/eval/clinical_rag_eval_seed.jsonl` with 8 questions and reference
  answers covering:
  - Type 2 diabetes (NICE NG28)
  - Cardiovascular risk and lipids (NICE NG238)
  - Infection prevention and control (NHS NIPCM)
  - Good Clinical Practice (ICH E6[R2])
- Added a small `src/eval` package with:
  - `load_eval_dataset()` to load the JSONL file into a Hugging Face Dataset.
  - `build_ragas_dataset()` to run my `ClinicalRAGPipeline` over each question
    and build a RAGAS-compatible dataset with `question`, `answer`,
    `contexts` and `ground_truth`.
  - `run_ragas_evaluation()` to compute RAGAS metrics using the same OpenAI
    model and embeddings as the main RAG pipeline.
- Added CLI helpers:
  - `scripts/inspect_eval_dataset.py` for a quick sanity check of the eval
    dataset.
  - `scripts/run_ragas_eval.py` to run end-to-end evaluation from the terminal.

For the seed run, I computed three core RAGAS metrics:

- **answer_relevancy** – how well the model’s answer actually addresses the
  question being asked (high score = answer is on-topic and focused).
- **faithfulness** – how well the answer is supported by the retrieved
  contexts, i.e. how much it avoids hallucinating beyond what is in the
  evidence.
- **context_precision** – how much of the retrieved context is genuinely useful
  for answering the question (high score = less irrelevant “noise” in the
  retrieved chunks).

Running:

```bash
python -m scripts.run_ragas_eval
```

produces a small metrics summary (answer_relevancy, faithfulness and
context_precision) over the 8 seeded questions, giving me an initial baseline
for the quality and grounding of my clinical RAG pipeline.

![Clean git status – Phase 4 Step 4.4](docs/images/phase4-step4-4-phase4-clean-git-status.png)


## Phase 5 – UI Layer (Streamlit App)

### Step 5.1 – Basic Streamlit UI for ClinicalRAGPipeline

To make the clinical RAG pipeline easier to demo, I added a simple Streamlit web
UI that wraps `ClinicalRAGPipeline` and exposes it as an interactive assistant.

I installed Streamlit via `requirements.txt`:

```text
streamlit
```

and then:

```bash
pip install -r requirements.txt
```

I created an `app` folder at the project root and added
`app/clinical_assistant_app.py`. Because the app file lives in `app/` and my
Python package lives in `src/`, I made sure the project root is added to
`sys.path` inside the Streamlit app so that:

```python
from src.pipeline.rag_pipeline import ClinicalRAGPipeline
```

works correctly when Streamlit runs the script.

The app:

- Instantiates a single `ClinicalRAGPipeline` (cached via `st.cache_resource`).
- Lets me type a clinical question into a text area.
- Exposes a slider to control how many context chunks (`k`) are used.
- Displays the model’s answer, the retrieved sources and basic timing metrics.
- Shows a reminder that the tool does not replace clinical judgment or local
  policies.

Command I run to launch the app:

```bash
streamlit run app/clinical_assistant_app.py
```

This opens a local browser UI where I can ask questions about the loaded
guidelines (NICE NG28, NICE NG238, NHS NIPCM and ICH E6[R2]) and see how the
RAG pipeline retrieves context and generates grounded answers.

![Streamlit basic UI – Phase 5 Step 5.1](docs/images/phase5-step5-1-streamlit-basic-run.png)

![Streamlit basic UI – Phase 5 Step 5.1](docs/images/phase5-step5-1-streamlit-basic-ui.png)

### Step 5.2 – Phase 5 Checkpoint and Commit

After getting the Streamlit UI working end-to-end, I created a clean checkpoint
for Phase 5 by committing all related changes.

Files included in this commit:

- `requirements.txt` – added `streamlit` as a dependency.
- `app/clinical_assistant_app.py` – the basic Streamlit UI that wraps
  `ClinicalRAGPipeline`.
- `README.md` – documentation for Phase 5 Step 5.1.
- `docs/images/phase5-step5-1-streamlit-install.png` – screenshot of the
  Streamlit install.
- `docs/images/phase5-step5-1-streamlit-basic-ui.png` – screenshot of the
  running UI.

Git commands I ran:

```bash
git add .
git commit -m "feat: add basic Streamlit UI for clinical RAG assistant"
git status
```

This leaves the repository in a clean state with all Phase 5 UI work committed.

![Clean git status – Phase 5 Step 5.2](docs/images/phase5-step5-2-phase5-clean-git-status.png)


## Phase 6 – Observability & Monitoring

### 6.1 – Langfuse monitoring for the CLI RAG pipeline

In this step I added basic observability to the CLI RAG pipeline using the
Langfuse Python SDK.

#### 6.1.1 – Langfuse SDK alignment

My initial attempt used imports that did not match the installed SDK version
(e.g. `get_client`, `langfuse.decorators`). This caused import errors. The fix
was to:

- Upgrade Langfuse to a version that supports the modern SDK surface, and
- Use the documented `Langfuse` class and `start_as_current_observation(...)`
  rather than older helpers.

![Phase 6.1 – Langfuse Updated](docs/images/langfuse_installed.png)

#### 6.1.2 – Monitored CLI script

I created a dedicated monitored CLI entry-point:

```text
scripts/run_monitored_rag_cli.py
```

This script:

- Loads the existing FAISS index at `data/processed/faiss_index`.
- Uses `text-embedding-3-small` for retrieval.
- Uses an OpenAI chat model (default `gpt-4.1-mini`, overridable via
  `OPENAI_MODEL` in `.env`).
- Runs a test clinical question (HbA1c target for adults with type 2 diabetes).
- Logs each question/answer pair to Langfuse using:

```python
from langfuse import Langfuse

langfuse = Langfuse()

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
    pass
```

To load the FAISS vectorstore, the script reuses the same pattern as the other
working utilities in this project:

```python
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

def load_vectorstore():
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    vectorstore = FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
    )
    return vectorstore
```

This avoids passing any extra keyword arguments that are not supported by the
installed `langchain_community` version.

I run the monitored CLI from the project root like this:

```bash
python -m scripts.run_monitored_rag_cli
```

On a successful run I see:

- The test question printed.
- A clinically sensible answer grounded in the NICE guideline.
- Source snippets with doc IDs and pages.
- A timing line like:

```text
TIMING: total=4.20s (retrieval=0.70s, generation=3.50s)
```

#### 6.1.3 – Screenshots

For documentation and portfolio evidence I captured:

- **CLI output**

  ![Phase 6.1 – Monitored CLI output](docs/images/phase6-step6-1-monitored-cli-output.png)

- **Langfuse generation observation**

  ![Phase 6.1 – Langfuse generation](docs/images/phase6-step6-1-langfuse-generation_1.png)

  ![Phase 6.1 – Langfuse generation](docs/images/phase6-step6-1-langfuse-generation_2.png)
