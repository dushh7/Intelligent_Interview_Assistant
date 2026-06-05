"""
vector_store.py

Purpose:
---------
Create and manage FAISS vector database.

Used In:
---------
Module 12 - RAG Pipeline
"""

import os

from langchain_community.vectorstores import FAISS

from src.utils.logger import get_logger

logger = get_logger(__name__)


class VectorStoreManager:

    def __init__(
        self,
        db_path="data/vector_db"
    ):

        self.db_path = db_path

        os.makedirs(
            self.db_path,
            exist_ok=True
        )

    def create_vector_store(
        self,
        chunks,
        embeddings
    ):

        try:

            vector_store = FAISS.from_texts(
                texts=chunks,
                embedding=embeddings
            )

            vector_store.save_local(
                self.db_path
            )

            logger.info(
                "Vector store created successfully."
            )

            return vector_store

        except Exception as e:

            logger.error(
                f"Vector store creation failed: {e}"
            )

            raise

    def load_vector_store(
        self,
        embeddings
    ):

        try:

            vector_store = FAISS.load_local(
                self.db_path,
                embeddings,
                allow_dangerous_deserialization=True
            )

            logger.info(
                "Vector store loaded successfully."
            )

            return vector_store

        except Exception as e:

            logger.error(
                f"Vector store loading failed: {e}"
            )

            return None