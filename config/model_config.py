"""
Model configuration file for LLM + Embeddings
Centralized configuration for AI models
"""

# ----------------------------
# LLM CONFIG (Ollama)
# ----------------------------

LLM_MODEL_NAME = "llama3"   # options: llama3, mistral, phi3
LLM_TEMPERATURE = 0.7
LLM_MAX_TOKENS = 1024

OLLAMA_BASE_URL = "http://localhost:11434/api/generate"


# ----------------------------
# EMBEDDING MODEL CONFIG
# ----------------------------

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384


# ----------------------------
# VECTOR STORE CONFIG
# ----------------------------

FAISS_INDEX_TYPE = "IndexFlatL2"


# ----------------------------
# INTERVIEW CONFIG
# ----------------------------

DEFAULT_NUM_QUESTIONS = 5
MAX_ANSWER_SCORE = 10


# ----------------------------
# SYSTEM PROMPT (LLM BEHAVIOR)
# ----------------------------

INTERVIEW_SYSTEM_PROMPT = """
You are an expert technical interviewer.

Your job is to:
- Ask relevant technical questions
- Focus on resume skills and projects
- Evaluate candidate understanding
- Be strict but fair
"""


# ----------------------------
# LOGGING CONFIG
# ----------------------------

LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"