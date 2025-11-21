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
        # Note: our langchain version does NOT support `allow_dangerous_deserialization`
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
