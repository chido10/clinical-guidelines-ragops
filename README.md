# Clinical Guidelines RAGOps

End-to-end clinical Retrieval-Augmented Generation (RAG) system over real NICE and GCP guidelines, with FAISS retrieval, RAGAS evaluation, Langfuse monitoring, a Streamlit UI, and Docker deployment.

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Quickstart](#quickstart)
- [Architecture](#architecture)
- [Build Log (Phases)](#build-log-phases)
  - [Phase 0 – Environment Setup](#phase-0--environment-setup)
  - [Phase 1 – PDF Ingestion & Chunking](#phase-1--pdf-ingestion--chunking)
  - [Phase 2 – Vector Store & Retrieval](#phase-2--vector-store--retrieval)
  - [Phase 3 – RAG Pipeline](#phase-3--rag-pipeline)
  - [Phase 4 – RAG Evaluation](#phase-4--rag-evaluation)
  - [Phase 5 – UI Layer (Streamlit App)](#phase-5--ui-layer-streamlit-app)
  - [Phase 6 – Observability & Monitoring](#phase-6--observability--monitoring)
- [How to Run This Project Locally](#how-to-run-this-project-locally)
- [System Architecture & Components](#system-architecture--components)
- [Evaluation](#evaluation)
- [Monitoring (Langfuse)](#monitoring-langfuse)
- [Docker](#docker)
- [Limitations & Future Work](#limitations--future-work)
- [Deployment & Production](#deployment--production)

## Overview

This project is an end-to-end RAGOps build around real clinical documents:

- NICE type 2 diabetes guideline (NG28)
- NICE cardiovascular disease (CVD risk assessment)
- National infection prevention and control manual
- ICH E6(R2) Good Clinical Practice (GCP)

Starting from raw PDFs, the system:

1. Ingests and chunks the documents into a structured dataset
2. Builds a FAISS vector store using OpenAI embeddings
3. Implements a reusable RAG pipeline for clinical Q&A
4. Evaluates answer quality with RAGAS
5. Adds observability with Langfuse
6. Exposes the system via a Streamlit UI
7. Packages the UI in a Docker image

The repo is deliberately structured and documented phase-by-phase so another engineer (or interviewer) can follow the build.

## Key Features

- **Real clinical data, not toy text**  
  Uses genuine NICE guidelines, infection control manuals, and GCP guidance as the knowledge base

- **Clean ingestion and chunking pipeline**  
  Downloads PDFs, parses them, and writes chunked text with metadata to `data/processed`

- **FAISS-based retrieval**  
  Builds and persists a FAISS vector index with OpenAI embeddings for fast, approximate nearest-neighbor search

- **Reusable RAG pipeline**  
  A `ClinicalRAGPipeline` abstraction wires together retrieval, prompt construction, and generation. Powers both CLI and Streamlit UI

- **Quantitative evaluation with RAGAS**  
  Uses RAGAS metrics (answer relevancy, faithfulness, context precision) on a curated clinical question set for objective evaluation

- **Monitoring with Langfuse**  
  Logs RAG traces (question, retrieved context, answer, timings) to Langfuse for production-like observability

- **Streamlit clinical assistant UI**  
  Browser-based interface where users pick a topic (e.g., diabetes) and ask natural-language questions, with sources shown for each answer

- **Dockerized deployment path**  
  Streamlit app runs inside Docker, using mounted FAISS index and `.env` for secrets, demonstrating container-based deployment

## Tech Stack

- **Language / Core:** Python
- **LLM & Embeddings:** OpenAI (via `openai` + `langchain-openai`)
- **Orchestration / RAG:** LangChain
- **Vector Store:** FAISS
- **Evaluation:** RAGAS + Hugging Face `datasets`
- **Monitoring / Traces:** Langfuse
- **UI:** Streamlit
- **Containerization:** Docker
- **Other:** `pydantic`, `pandas`, `pytest`, `python-dotenv`

## Quickstart

### 1. Clone and set up environment

```bash
git clone https://github.com/<your-username>/clinical-guidelines-ragops.git
cd clinical-guidelines-ragops

# Create and activate virtual environment (Windows/PowerShell)
python -m venv venv
.\venv\Scripts\activate

# For Linux/Mac:
# python -m venv venv
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file in the project root with:

```bash
OPENAI_API_KEY=sk-...
OPENAI_MODEL_NAME=gpt-4o-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
LANGFUSE_PUBLIC_KEY=lf_pk_...
LANGFUSE_SECRET_KEY=lf_sk_...
LANGFUSE_BASE_URL=https://cloud.langfuse.com
TOP_K=3
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

### 3. Prepare data and vector store

```bash
# Download PDFs
python -m scripts.download_pdfs

# Process and chunk documents
python -m src.ingestion
python -m src.chunking

# Build FAISS index
python -m src.vectorstore
```

### 4. Run the RAG CLI

```bash
python -m scripts.run_rag_cli
```

### 5. Launch Streamlit UI

```bash
streamlit run app/clinical_assistant_app.py
```

Open http://localhost:8501 in your browser.

### 6. Optional: Evaluation and Monitoring

```bash
# Run RAGAS evaluation
python -m scripts.run_ragas_eval

# Run monitored CLI (sends traces to Langfuse)
python -m scripts.run_monitored_rag_cli
```

## Architecture

The project follows a modular architecture:

```
clinical-guidelines-ragops/
├── src/
│   ├── ingestion/          # PDF parsing and chunking
│   ├── pipeline/           # RAG pipeline and retriever
│   ├── eval/               # RAGAS evaluation
│   └── monitoring/         # Langfuse integration
├── app/                    # Streamlit UI
├── scripts/                # CLI tools and utilities
├── data/
│   ├── raw/               # Original PDFs
│   ├── processed/         # Chunks and FAISS index
│   └── eval/              # Evaluation datasets
├── config/                # Configuration files
├── tests/                 # Unit tests
├── docs/images/           # Screenshots
└── requirements.txt       # Dependencies
```

## Build Log (Phases)

The sections below document how this project was built phase-by-phase, including commands and screenshots.

## Phase 0 – Environment Setup

### Step 0.1 – Project Structure

I created the base folder structure for the project with separate folders for raw, processed and evaluation data, a `src` package for the ingestion and RAG pipeline code, and folders for tests, configuration, notebooks and helper scripts.

![Folder structure – Phase 0 Step 0.1](docs/images/phase0-step0-1-folder-tree.png)

### Step 0.2 – Git Initialization

I initialized a local Git repository and configured a `.gitignore` file to exclude Python caches, virtual environments, local data files, and other temporary artifacts:

```bash
git init
git add .
git commit -m "chore: initialize project structure (Phase 0 Step 0.1)"
```

![Git status – Phase 0 Step 0.2](docs/images/phase0-step0-2-git-status.png)

### Step 0.3 – Python Virtual Environment

Created a dedicated Python virtual environment:

```bash
# Windows/PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

![Virtual environment active – Phase 0 Step 0.3](docs/images/phase0-step0-3-venv-activated.png)

### Step 0.4 – Dependencies and Requirements

Created `requirements.txt` with core dependencies. See the file for exact versions:

- Core: `python-dotenv`, `pydantic`, `pandas`, `numpy`
- OpenAI & LangChain: `openai>=1.55.3`, `langchain>=0.1.0`, `langchain-openai>=0.0.5`
- Vector Store: `faiss-cpu>=1.7.4`
- Document Processing: `pypdf==3.17.4`, `tiktoken==0.5.2`
- Evaluation: `ragas>=0.1.1`, `datasets>=2.16.1`
- Monitoring: `langfuse>=3.2.2,<4.0.0`
- Web UI: `streamlit>=1.29.0`
- HTTP: `httpx==0.27.2`
- Testing: `pytest>=7.4.3`

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

![Dependencies installed – Phase 0 Step 0.4](docs/images/phase0-step0-4-pip-install.png)
![Dependencies installed – Phase 0 Step 0.4](docs/images/phase0-step0-4-pip-installed.png)

### Step 0.5 – Environment Variables

Created `.env.example` to document required environment variables:

```bash
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL_NAME=gpt-4o-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
LANGFUSE_PUBLIC_KEY=pk-lf-your-key-here
LANGFUSE_SECRET_KEY=sk-lf-your-key-here
LANGFUSE_BASE_URL=https://cloud.langfuse.com
TOP_K=3
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

### Step 0.6 – Base Configuration

Defined central `config/config.yaml` to capture paths, model settings and RAG parameters:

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
  chunk_size_env: CHUNK_SIZE
  chunk_overlap_env: CHUNK_OVERLAP

retrieval:
  top_k_env: TOP_K
  vector_store: faiss
  index_path: data/processed/faiss_index
```

### Step 0.7 – Phase 0 Checkpoint

![Clean git status – Phase 0 Step 0.7](docs/images/phase0-step0-7-phase0-clean-git-status.png)
![Phase 0 complete – project layout](docs/images/phase0-step0-7-phase0-complete.png)

## Phase 1 – PDF Ingestion & Chunking

### Step 1.1 – Download Clinical Guideline PDFs

Created `scripts/download_pdfs.py` to download:
- NICE NG28 (type 2 diabetes)
- NICE NG238 (CVD/lipids)
- NHS NIPCM (infection prevention and control)
- ICH E6(R2) (Good Clinical Practice)

```bash
python -m scripts.download_pdfs
```

![Downloaded PDFs – Phase 1 Step 1.1](docs/images/phase1-step1-1-download-pdfs.png)
![Downloaded PDFs tree – Phase 1 Step 1.1](docs/images/phase1-step1-1-download-pdfs-tree.png)

### Step 1.2 – Extract Text from PDFs

Created `src/pipeline/ingestion.py` to parse PDFs with `pypdf` and save text versions:

```bash
python -m src.pipeline.ingestion
```

![PDF ingestion run – Phase 1 Step 1.2](docs/images/phase1-step1-2-ingestion-run.png)
![Processed text tree – Phase 1 Step 1.2](docs/images/phase1-step1-2-data-processed-tree.png)

### Step 1.3 – Structured Extraction & Chunking

Created structured extraction (`src/ingestion.py`) that saves page-by-page text with metadata to `data/processed/extracted_documents.json`:

```bash
python -m src.ingestion
```

![Structured ingestion run – Phase 1 Step 1.3](docs/images/phase1-step1-3-ingestion-json-run.png)

Then created chunking script (`src/chunking.py`) using `RecursiveCharacterTextSplitter`:

```bash
python -m src.chunking
```

![Chunking run – Phase 1 Step 1.3](docs/images/phase1-step1-3-chunking-run.png)
![Chunks head – Phase 1 Step 1.3](docs/images/phase1-step1-3-chunks-head.png)

### Step 1.4 – Sanity Check

Created `scripts/inspect_chunks.py` to verify extraction and chunking:

```bash
python -m scripts.inspect_chunks
```

![Inspect extracted docs and chunks – Phase 1 Step 1.4](docs/images/phase1-step1-4-inspect-chunks.png)
![Clean git status – Phase 1 Step 1.5](docs/images/phase1-step1-5-phase1-clean-git-status.png)

## Phase 2 – Vector Store & Retrieval

### Step 2.1 – Build FAISS Vector Store

Created `src/vectorstore.py` to build FAISS index using OpenAI embeddings:

```bash
python -m src.vectorstore
```

![Build FAISS index – Phase 2 Step 2.1](docs/images/phase2-step2-1-build-faiss-index.png)
![FAISS index files – Phase 2 Step 2.1](docs/images/phase2-step2-1-faiss-index-tree.png)

### Step 2.2 – Test Retrieval Queries

Created `scripts/test_retrieval.py` to verify retrieval:

```bash
python -m scripts.test_retrieval
```

![Test retrieval against FAISS index – Phase 2 Step 2.2](docs/images/phase2-step2-2-test-retrieval.png)

### Step 2.3 – GuidelineRetriever Helper Class

Created reusable `GuidelineRetriever` class in `src/pipeline/retriever.py`:

```bash
python -m tests.manual_test_retriever
```

![Manual retriever test – Phase 2 Step 2.3](docs/images/phase2-step2-3-manual-test-retriever.png)
![Manual retriever test – Phase 2 Step 2.3](docs/images/phase2-step2-3-manual-test-retriever_a.png)

## Phase 3 – RAG Pipeline

### Step 3.1 – ClinicalRAGPipeline

Created `ClinicalRAGPipeline` class in `src/pipeline/rag_pipeline.py` that:
- Uses `GuidelineRetriever` to fetch top-k relevant chunks
- Builds a chat-style prompt with system message for grounding
- Calls OpenAI chat model
- Returns answer, source metadata, and timing metrics

```bash
python -m scripts.run_rag_cli
```

![RAG CLI run – Phase 3 Step 3.1](docs/images/phase3-step3-1-rag-cli-run.png)
![RAG CLI run – Phase 3 Step 3.1](docs/images/phase3-step3-1-rag-cli-run_a.png)

### Step 3.2 – Basic Guardrails

Added scope checking and disclaimers to prevent out-of-scope responses:

```bash
python -m scripts.run_rag_cli
```

![Guardrails CLI run – Phase 3 Step 3.2](docs/images/phase3-step3-2-guardrails-cli.png)
![Guardrails CLI run – Phase 3 Step 3.2](docs/images/phase3-step3-2-guardrails-cli_a.png)
![Clean git status – Phase 3 Step 3.3](docs/images/phase3-step3-3-phase3-clean-git-status.png)

## Phase 4 – RAG Evaluation

### Step 4.1 – Install RAGAS

Added evaluation dependencies:

```bash
pip install -r requirements.txt
```

![RAGAS + eval dependencies install – Phase 4 Step 4.1](docs/images/phase4-step4-1-ragas-install.png)

### Step 4.2 – Create Evaluation Dataset

Created evaluation dataset at `data/eval/clinical_rag_eval_seed.jsonl`:

```bash
python -m scripts.inspect_eval_dataset
```

![Eval dataset inspect – Phase 4 Step 4.2](docs/images/phase4-step4-2-eval-dataset-inspect.png)

### Step 4.3 – Run RAGAS Evaluation

Connected pipeline to RAGAS metrics (answer_relevancy, faithfulness, context_precision):

```bash
python -m scripts.run_ragas_eval
```

![RAGAS evaluation CLI run – Phase 4 Step 4.3](docs/images/phase4-step4-3-ragas-eval-cli.png)
![Clean git status – Phase 4 Step 4.4](docs/images/phase4-step4-4-phase4-clean-git-status.png)

## Phase 5 – UI Layer (Streamlit App)

### Step 5.1 – Basic Streamlit UI

Created `app/clinical_assistant_app.py` with:
- Topic selection
- Question input
- Answer display with sources
- Timing metrics

```bash
streamlit run app/clinical_assistant_app.py
```

![Streamlit basic UI – Phase 5 Step 5.1](docs/images/phase5-step5-1-streamlit-basic-run.png)
![Streamlit basic UI – Phase 5 Step 5.1](docs/images/phase5-step5-1-streamlit-basic-ui.png)
![Clean git status – Phase 5 Step 5.2](docs/images/phase5-step5-2-phase5-clean-git-status.png)

## Phase 6 – Observability & Monitoring

### Step 6.1 – Langfuse Monitoring

Added Langfuse integration for tracing:

![Phase 6.1 – Langfuse Updated](docs/images/langfuse_installed.png)

Created monitored CLI:

```bash
python -m scripts.run_monitored_rag_cli
```

![Phase 6.1 – Monitored CLI output](docs/images/phase6-step6-1-monitored-cli-output.png)
![Phase 6.1 – Langfuse generation](docs/images/phase6-step6-1-langfuse-generation_1.png)
![Phase 6.1 – Langfuse generation](docs/images/phase6-step6-1-langfuse-generation_2.png)

### Step 6.2 – Langfuse Trace Inspection

![Phase 6.2 – Langfuse trace detail (1)](docs/images/phase6-step6-2-langfuse-trace-detail_1.png)
![Phase 6.2 – Langfuse trace detail (2)](docs/images/phase6-step6-2-langfuse-trace-detail_2.png)
![Phase 6.2 – Git commit for Langfuse monitoring](docs/images/phase6-step6-2-git-commit-langfuse.png)

## How to Run This Project Locally

### Prerequisites

- **OS:** Windows 10/11, macOS, or Linux
- **Python:** 3.11.x
- **API Keys:**
  - OpenAI API key (required)
  - Langfuse project keys (optional for monitoring)

### Full Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/clinical-guidelines-ragops.git
   cd clinical-guidelines-ragops
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   
   # Windows PowerShell
   .\venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment:**
   Create `.env` file:
   ```text
   OPENAI_API_KEY=sk-...
   OPENAI_MODEL_NAME=gpt-4o-mini
   OPENAI_EMBEDDING_MODEL=text-embedding-3-small
   LANGFUSE_PUBLIC_KEY=pk-lf-...
   LANGFUSE_SECRET_KEY=sk-lf-...
   LANGFUSE_BASE_URL=https://cloud.langfuse.com
   ```

5. **Prepare data:**
   ```bash
   # Download PDFs
   python -m scripts.download_pdfs
   
   # Process documents
   python -m src.ingestion
   python -m src.chunking
   
   # Build FAISS index
   python -m src.vectorstore
   
   # Verify retrieval
   python -m scripts.test_retrieval
   ```

6. **Run the system:**
   ```bash
   # CLI interface
   python -m scripts.run_rag_cli
   
   # Web UI
   streamlit run app/clinical_assistant_app.py
   
   # Evaluation
   python -m scripts.run_ragas_eval
   
   # Monitored version
   python -m scripts.run_monitored_rag_cli
   ```

## System Architecture & Components

### Data Flow

1. **Document Ingestion & Chunking**
   - PDFs → Parsed text → Structured chunks with metadata
   - Output: `data/processed/chunks.parquet`

2. **Vector Store & Retrieval**
   - Chunks → OpenAI embeddings → FAISS index
   - Output: `data/processed/faiss_index`

3. **RAG Pipeline**
   - Question → FAISS retrieval → OpenAI completion → Grounded answer
   - Components: `ClinicalRAGPipeline`, `GuidelineRetriever`

4. **Monitoring & Observability**
   - All interactions logged to Langfuse
   - Traces include: questions, contexts, answers, latency

## Evaluation

The system uses RAGAS metrics to evaluate quality:

- **Answer Relevancy:** How relevant is the answer to the question?
- **Faithfulness:** Is the answer grounded in retrieved context?
- **Context Precision:** Are retrieved chunks relevant?

Run evaluation:
```bash
python -m scripts.run_ragas_eval
```

## Monitoring (Langfuse)

Langfuse provides production-grade observability:
- Tracks queries through retrieval and generation
- Logs latency metrics
- Stores questions, contexts, and answers

Configure in `.env`, then traces are automatically sent during RAG operations.

## Docker

### Build and Run

Build the Docker image:
```bash
docker build -t clinical-guidelines-ragops-ui .
```

![Docker build – Phase 8 Step 8.3](docs/images/phase8-step8-3-docker-build.png)

Run the container:
```bash
# Linux/Mac
docker run \
  --name clinical-rag-ui \
  -p 8501:8501 \
  --env-file .env \
  -v $(pwd)/data/processed:/app/data/processed \
  clinical-guidelines-ragops-ui

# Windows PowerShell
docker run `
  --name clinical-rag-ui `
  -p 8501:8501 `
  --env-file .env `
  -v "${PWD}\data\processed:/app/data/processed" `
  clinical-guidelines-ragops-ui
```

Access at http://localhost:8501

### Docker Screenshots

![Docker Streamlit UI – out-of-scope question](docs/images/phase8-step8-4-docker-streamlit-ui_2.png)
![Docker Streamlit UI – diabetes question](docs/images/phase8-step8-4-docker-streamlit-ui_3.png)
![Docker Streamlit UI – HbA1c question](docs/images/phase8-step8-4-docker-streamlit-ui_1.png)
![Docker ps](docs/images/phase8-step8-4-docker-ps.png)

### Cleanup

```bash
docker stop clinical-rag-ui
docker rm clinical-rag-ui
```

## Limitations & Future Work

### Current Limitations

1. **Limited guideline coverage** - Only 4 clinical documents
2. **Single embedding/model provider** - OpenAI only
3. **Basic chunking strategy** - Fixed-size chunks
4. **Small evaluation dataset** - Insufficient for comprehensive validation
5. **Single-machine setup** - No cloud deployment or scaling

### Future Work

1. **Broader coverage** - Add more guidelines, support versioning
2. **Advanced retrieval** - Hybrid search, optimized chunking, reranking
3. **Enhanced UX** - Multiple answer modes, structured citations
4. **Robust evaluation** - Expanded test sets, human validation
5. **Production deployment** - API service, cloud hosting, monitoring
6. **Safety features** - Confidence thresholds, audit logging

## Deployment & Production

### Target Architecture

1. **Backend API** - FastAPI wrapping `ClinicalRAGPipeline`
2. **Frontend** - Streamlit or custom web UI
3. **Monitoring** - Langfuse for traces, standard logging

### Containerization Strategy

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app/clinical_assistant_app.py"]
```

### Cloud Deployment Options

- Container platforms: ECS, AKS, GKE
- Serverless: Cloud Run, App Service
- Traditional: VM with Docker + reverse proxy

---

*This project demonstrates end-to-end RAG system development with production-ready patterns including evaluation, monitoring, and containerization. It serves as both a technical portfolio piece and a foundation for clinical AI applications.*
