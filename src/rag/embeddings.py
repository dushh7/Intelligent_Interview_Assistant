"""
embeddings.py

Purpose:
---------
Load HuggingFace embedding model.

Used In:
---------
Module 12 - RAG Pipeline
FAISS Vector Store
"""

from langchain_huggingface import HuggingFaceEmbeddings

from src.utils.logger import get_logger

logger = get_logger(__name__)


class EmbeddingModel:

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):

        self.model_name = model_name

    def load_model(self):

        try:

            embeddings = HuggingFaceEmbeddings(
                model_name=self.model_name
            )

            logger.info(
                "Embedding model loaded successfully."
            )

            return embeddings

        except Exception as e:

            logger.error(
                f"Embedding loading failed: {e}"
            )

            raise