"""
experiments.py

Purpose:
---------
Standalone testing file for validating individual modules before
integrating them into the Streamlit application.

Tests:
1. Resume PDF Loading
2. Resume Text Extraction
3. Text Chunking
4. Skill Extraction
5. Embedding Generation
6. FAISS Vector Storage
7. Similarity Search

Run:
-----
python experiments.py
"""

import os
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter

from src.pdf_processing.text_extractor import ResumeTextExtractor


# =====================================================
# CONFIGURATION
# =====================================================

PDF_PATH = "data/resumes/sample_resume.pdf"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# =====================================================
# SKILLS DATABASE
# =====================================================

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "mongodb",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "numpy",
    "pandas",
    "matplotlib",
    "tensorflow",
    "pytorch",
    "streamlit",
    "langchain",
    "faiss",
    "ollama",
    "llama",
    "mistral",
    "nlp",
    "rag",
    "power bi",
    "tableau",
    "excel",
    "git",
    "github",
    "docker"
]


# =====================================================
# STEP 1 - EXTRACT TEXT
# =====================================================

print("\n" + "=" * 60)
print("STEP 1 - EXTRACTING RESUME TEXT")
print("=" * 60)

if not os.path.exists(PDF_PATH):
    print(f"\nERROR: PDF not found -> {PDF_PATH}")
    exit()

extractor = ResumeTextExtractor()

resume_text = extractor.extract_text(PDF_PATH)

print("\nResume Text Preview:\n")
print(resume_text[:1000])


# =====================================================
# STEP 2 - CHUNKING
# =====================================================

print("\n" + "=" * 60)
print("STEP 2 - CHUNKING TEXT")
print("=" * 60)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_text(resume_text)

print(f"\nTotal Chunks Created: {len(chunks)}")

if len(chunks) > 0:
    print("\nFirst Chunk Preview:\n")
    print(chunks[0])


# =====================================================
# STEP 3 - SKILL EXTRACTION
# =====================================================

print("\n" + "=" * 60)
print("STEP 3 - SKILL EXTRACTION")
print("=" * 60)

resume_lower = resume_text.lower()

found_skills = []

for skill in SKILLS:

    if skill.lower() in resume_lower:
        found_skills.append(skill)

print("\nDetected Skills:\n")

for skill in found_skills:
    print("✓", skill)


# =====================================================
# STEP 4 - LOAD EMBEDDING MODEL
# =====================================================

print("\n" + "=" * 60)
print("STEP 4 - LOADING EMBEDDING MODEL")
print("=" * 60)

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)

print("\nEmbedding Model Loaded Successfully")


# =====================================================
# STEP 5 - CREATE EMBEDDINGS
# =====================================================

print("\n" + "=" * 60)
print("STEP 5 - GENERATING EMBEDDINGS")
print("=" * 60)

embeddings = embedding_model.encode(chunks)

print("\nEmbedding Shape:")
print(embeddings.shape)


# =====================================================
# STEP 6 - CREATE FAISS INDEX
# =====================================================

print("\n" + "=" * 60)
print("STEP 6 - CREATING FAISS INDEX")
print("=" * 60)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))

print(f"\nVectors Stored: {index.ntotal}")


# =====================================================
# STEP 7 - SIMILARITY SEARCH
# =====================================================

print("\n" + "=" * 60)
print("STEP 7 - TESTING RETRIEVAL")
print("=" * 60)

query = "Tell me about Python projects"

query_embedding = embedding_model.encode([query])

distances, indices = index.search(
    np.array(query_embedding),
    k=3
)

print("\nTop Matching Chunks:\n")

for i in indices[0]:

    print("-" * 80)

    print(chunks[i])

    print("-" * 80)


# =====================================================
# STEP 8 - SUMMARY
# =====================================================

print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)

print(f"Resume Length      : {len(resume_text)} characters")
print(f"Chunks Created     : {len(chunks)}")
print(f"Skills Detected    : {len(found_skills)}")
print(f"Vectors Stored     : {index.ntotal}")

print("\nAll tests completed successfully.")