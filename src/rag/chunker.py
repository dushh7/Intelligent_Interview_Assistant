"""
chunker.py

Purpose:
---------
Split resume text into smaller chunks for embeddings
and Retrieval-Augmented Generation (RAG).

Features:
---------
1. Text chunking
2. Overlapping chunks
3. LangChain RecursiveCharacterTextSplitter
4. RAG-ready output

Used In:
---------
Module 12 - RAG Knowledge Retrieval
FAISS Vector Store Creation
Embedding Generation
"""

from langchain.text_splitter import (
    RecursiveCharacterTextSplitter
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class TextChunker:

    def __init__(
        self,
        chunk_size=500,
        chunk_overlap=100
    ):
        """
        Initialize chunker.
        """

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.text_splitter = (
            RecursiveCharacterTextSplitter(
                chunk_size=self.chunk_size,
                chunk_overlap=self.chunk_overlap,
                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    ""
                ]
            )
        )

    def create_chunks(
        self,
        text: str
    ):
        """
        Split text into chunks.

        Parameters
        ----------
        text : str
            Resume text

        Returns
        -------
        list
            Text chunks
        """

        try:

            chunks = (
                self.text_splitter.split_text(
                    text
                )
            )

            logger.info(
                f"{len(chunks)} chunks created."
            )

            return chunks

        except Exception as e:

            logger.error(
                f"Chunking failed: {e}"
            )

            return []


if __name__ == "__main__":

    sample_text = """
    Python Developer with experience in
    Machine Learning, NLP, Deep Learning,
    LangChain, Streamlit, RAG, FAISS,
    HuggingFace, Ollama and LLMs.
    """ * 50

    chunker = TextChunker()

    chunks = chunker.create_chunks(
        sample_text
    )

    print("\nTotal Chunks:", len(chunks))

    for i, chunk in enumerate(
        chunks,
        start=1
    ):
        print(
            f"\nChunk {i}\n"
        )
        print(chunk[:200])