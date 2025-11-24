# GitHub Publish Checklist – Clinical Guidelines RAGOps

*A safe, repeatable process for publishing this project publicly.*

---

## 1. Pre-Publish Safety Checks

### **1.1 Secrets Audit**

* `.env` must **exist locally only**.
* `.env` must be **listed in `.gitignore`**.
* Confirm no secrets appear in:
  * `README.md`
  * `PORTFOLIO_NOTES.md`
  * `src/`
  * `scripts/`
* If any secret was ever committed, rotate it in OpenAI/Langfuse before publishing.

---

### **1.2 Data Audit**

* `data/processed/faiss_index` — **safe to include**.
* `data/processed/chunks.parquet` — include unless size is huge.
* `data/raw PDFs` — public guidelines, safe, but remove if file size is too large.
* Optional: add `data/raw/` to `.gitignore` if repo becomes too big.

---

### **1.3 Clean Git State**

Run:

```bash
git status
```

Expected:

```
On branch main
nothing to commit, working tree clean
```

If not clean:

* Commit changes or stash them before publishing.

---

## 2. Create the GitHub Repo

1. GitHub → **New repository**
2. Name:

```
clinical-guidelines-ragops
```

3. Description:

> End-to-end clinical Retrieval-Augmented Generation (RAG) system over real NICE and GCP guidelines, with FAISS retrieval, RAGAS evaluation, Langfuse monitoring, Streamlit UI, and Docker deployment.

4. Visibility:
   * **Public** (recommended for portfolio)
   * or **Private**

5. Do **NOT** initialise with:
   * README
   * `.gitignore`
   * License

(You already have these locally.)

---

## 3. Connect Local Repo → GitHub

Replace `<username>`:

```bash
git remote add origin https://github.com/<username>/clinical-guidelines-ragops.git
git branch -M main
git push -u origin main
```

Repo URL will be:

```
https://github.com/<username>/clinical-guidelines-ragops
```

---

## 4. Configure the "About" Panel & Topics

On the GitHub page → **cog icon (About)**:

Set description:

> End-to-end clinical RAG system over real NICE and GCP guidelines, with FAISS retrieval, RAGAS evaluation, Langfuse monitoring, Streamlit UI, and Docker deployment.

Add topics:

```
rag
retrieval-augmented-generation
llm
openai
langchain
faiss
streamlit
docker
langfuse
ragas
mlops
clinical-guidelines
python
```

---

## 5. Pin the Repo to My GitHub Profile

1. GitHub profile → **Customise your pins**
2. Add this repo
3. Suggested pinned description:

> Clinical Guidelines RAGOps — End-to-end RAG system including ingestion, FAISS retrieval, RAGAS evaluation, Langfuse monitoring, Streamlit UI, and Docker deployment.

---

## 6. Final Visual Verification

Check on GitHub:

* README renders correctly
* Screenshot paths work
* Notebook/code blocks display well
* No secrets leaked
* Repo pinned
* Topics + description correct

Once all checks pass → **Published and portfolio-ready.**