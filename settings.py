import os
from dotenv import load_dotenv

load_dotenv()

# Basic tunables
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 8

# Embedding model (HuggingFace)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
