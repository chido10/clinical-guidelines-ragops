# Clinical Guidelines RAGOps

This is my end-to-end Retrieval-Augmented Generation (RAG) project for clinical
guidelines (for example diabetes, cardiovascular disease, infection control and
Good Clinical Practice). I am building it in phases with a strict one-step-at-a-time
rule to ensure each component is well-understood, testable and maintainable.


---

## Phase 0 – Environment Setup

### Step 0.1 – Project Structure

On 18th November 2025, I created the base folder structure for the project inside:

`C:\Users\chido\Desktop\0_clinical-guidelines-ragops_build_guide_v1\clinical-guidelines-ragops`

So far I have:

- Set up separate folders for raw, processed and evaluation data.
- Created a `src` package for the ingestion and RAG pipeline code.
- Added folders for tests, configuration, notebooks and helper scripts.
- Started a `docs/images` folder for documentation screenshots.

**Current project tree:**

![Folder structure – Phase 0 Step 0.1](docs/images/phase0-step0-1-folder-tree.png)