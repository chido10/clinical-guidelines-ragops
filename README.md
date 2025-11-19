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
