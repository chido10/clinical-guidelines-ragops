# Clinical Guidelines RAGOps – Portfolio Notes

*How I present this project in interviews, on GitHub, and on my CV.*

---

## 1. Short Project Summary

### **Version 1 — Concise (2–3 lines)**

I built an end-to-end clinical Retrieval-Augmented Generation (RAG) system using real NICE guidelines, infection-control manuals, and ICH GCP documentation. It includes PDF ingestion, chunking, FAISS retrieval, OpenAI generation, RAGAS evaluation, Langfuse monitoring, a Streamlit UI, and a Dockerised deployment path.

### **Version 2 — Slightly Longer (Portfolio / GitHub Text)**

Clinical Guidelines RAGOps is a complete RAG pipeline built around real clinical documents (NICE NG28, NICE NG238, NHS NIPCM, ICH GCP). Starting from raw PDFs, I implemented document ingestion, intelligent chunking, a FAISS vector store with OpenAI embeddings, and a modular RAG pipeline powering both a CLI and a Streamlit web app. The system includes RAGAS evaluation for quantitative quality metrics, Langfuse monitoring for full trace observability, and a Docker deployment path. The end result feels closer to a small production service than a typical notebook experiment.

---

## 2. CV / Application Bullet Points

### **Technical Highlights**

* Designed and implemented an end-to-end clinical RAG system over real NICE and GCP guidelines, including ingestion, chunking, and a FAISS-based vector store using OpenAI embeddings.
* Built a reusable LangChain-based `ClinicalRAGPipeline` powering both a CLI and Streamlit UI with consistent retrieval and generation logic.
* Integrated **RAGAS** to quantitatively measure faithfulness, answer relevancy, and context precision, validating retrieval and chunking strategies.
* Added **Langfuse observability**, capturing traces, metadata, latency breakdowns, and context usage for every query.
* Containerised the Streamlit UI with **Docker**, passing secrets securely via `.env` and mounting the FAISS index for fast startup.
* Followed a structured, phase-based build guide with detailed documentation, screenshots, and reproducible steps.

### **Optional "Value / Impact" Bullet**

* Used the project as a practical exploration of guideline-driven clinical decision support, focusing on retrieval transparency, traceability, RAG evaluation, and early safety considerations.

---

## 3. Screenshot Index (Portfolio Reference)

A quick map of what my screenshots (stored in `docs/images/`) represent:

### **Phase 0 — Setup**

* `phase0-step0-1-folder-tree.png` — initial project structure.
* `phase0-step0-2-git-status.png` — clean Git status after initial setup.

### **Phase 1 — Ingestion**

* `phase1-step1-?-download-pdfs.png` — successful download of clinical PDFs.
* `phase1-step1-?-chunks-parquet.png` — generated chunk dataset.

### **Phase 2 — Vector Store**

* `phase2-step2-?-build-faiss.png` — FAISS index creation and save.

### **Phase 3 — RAG Pipeline**

* `phase3-step3-?-rag-cli.png` — CLI demo with answers + context.

### **Phase 4 — RAGAS Evaluation**

* `phase4-step4-?-ragas-run.png` — RAGAS metrics output.

### **Phase 5 — Streamlit UI**

* `phase5-step5-?-streamlit-ui.png` — UI showing question, answer, context.

### **Phase 6 — Langfuse Monitoring**

* `phase6-step6-1-langfuse-traces.png` — list of traces.
* `phase6-step6-2-langfuse-trace-detail_1.png`
* `phase6-step6-2-langfuse-trace-detail_2.png`

### **Phase 8 — Docker**

* `phase8-step8-3-docker-build.png` — Docker build success.
* `phase8-step8-4-docker-streamlit-ui.png` — app running in Docker.
* `phase8-step8-4-docker-ps.png` — container list view.

---

## 4. How I Reference This Project on My CV

> **Clinical Guidelines RAGOps (personal project):** Built an end-to-end clinical RAG system over real NICE and GCP documents, including ingestion, FAISS retrieval, OpenAI generation, RAGAS evaluation, Langfuse monitoring, a Streamlit interface, and a Dockerised deployment workflow.

---

## 5. Interview Talking Points & Sample Answers

### **5.1 High-Level Project Explanation**

> I built a project called *Clinical Guidelines RAGOps*, an end-to-end Retrieval-Augmented Generation system using real NICE and GCP PDFs. I implemented ingestion, chunking, a FAISS vector store with OpenAI embeddings, and a reusable RAG pipeline. I added RAGAS evaluation, full Langfuse monitoring, and a Dockerised Streamlit UI. The goal was to build a structured, realistic RAG service rather than a simple notebook demo.

Key anchors:

* "end-to-end RAG over real clinical PDFs"
* "ingestion → FAISS → RAG → evaluation → monitoring → Docker"
* "feels like a service, not a notebook experiment"

---

### **5.2 Why This Stack?**

* **OpenAI embeddings + LLMs:** strong quality, simple integration.
* **FAISS:** reliable, high-performance similarity search.
* **LangChain:** modular prompt + pipeline construction.
* **RAGAS:** quantitative evaluation, not guesswork.
* **Langfuse:** service-level monitoring for traces, latency, context usage.
* **Streamlit + Docker:** fast to prototype, easy to deploy.

---

### **5.3 How I Evaluated Quality**

> I used RAGAS with a curated Q&A dataset. For each question, I logged the retrieved contexts, model answer, and ground truth. I computed metrics such as faithfulness, answer relevancy, and context precision. These scores informed decisions about chunking, overlap, and retrieval configuration.

---

### **5.4 Challenges + How I Addressed Them**

* Balancing chunk size with precision.
* Ensuring provenance by returning guideline IDs + pages.
* Structuring the repo to be reproducible and readable.
* Ensuring secure handling of secrets and environment variables.

---

### **5.5 How I Would Productionise It**

* Replace Streamlit with a **FastAPI** service.
* Deploy Docker image to ECS/Kubernetes.
* Add automated evaluation runs on benchmark Q&A.
* Add guardrails + safety-aware refusals.
* Use Langfuse for continuous monitoring, drift detection, and latency tracking.

---

### **5.6 Future Improvements**

* Expand guideline library.
* Add feedback loop in UI.
* Experiment with hybrid search (BM25 + embeddings).
* Add stronger clinical safety guardrails.