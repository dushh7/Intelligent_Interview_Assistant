"""
rag_pipeline.py

Purpose:
---------
Complete RAG Pipeline.

Flow:
------
Resume Text
    ↓
Chunking
    ↓
Embeddings
    ↓
FAISS
    ↓
Retriever
    ↓
LLM Response

Used In:
---------
Module 12 - RAG-Based Retrieval
"""

from src.rag.chunker import TextChunker
from src.rag.embeddings import EmbeddingModel
from src.rag.vector_store import VectorStoreManager

from src.utils.logger import get_logger

logger = get_logger(__name__)


class RAGPipeline:

    def __init__(self):

        self.chunker = TextChunker()

        self.embedding_model = (
            EmbeddingModel()
        )

        self.vector_store_manager = (
            VectorStoreManager()
        )

    def build_pipeline(
        self,
        text
    ):

        try:

            chunks = (
                self.chunker.create_chunks(
                    text
                )
            )

            embeddings = (
                self.embedding_model.load_model()
            )

            vector_store = (
                self.vector_store_manager.create_vector_store(
                    chunks,
                    embeddings
                )
            )

            logger.info(
                "RAG pipeline created successfully."
            )

            return vector_store

        except Exception as e:

            logger.error(
                f"RAG pipeline failed: {e}"
            )

            raise

    def retrieve_context(
        self,
        query,
        top_k=3
    ):

        try:

            embeddings = (
                self.embedding_model.load_model()
            )

            vector_store = (
                self.vector_store_manager.load_vector_store(
                    embeddings
                )
            )

            docs = (
                vector_store.similarity_search(
                    query,
                    k=top_k
                )
            )

            context = "\n".join(
                [
                    doc.page_content
                    for doc in docs
                ]
            )

            return context

        except Exception as e:

            logger.error(
                f"Retrieval failed: {e}"
            )

            return ""