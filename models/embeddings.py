"""
embeddings.py

Handles Sentence Transformer embeddings for resumes
and job descriptions.
"""

from functools import lru_cache
import numpy as np
from sentence_transformers import SentenceTransformer

# Embedding model
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def _get_model():
    """
    Load the embedding model only once.
    """
    return SentenceTransformer(EMBEDDING_MODEL_NAME)


def embed_text(text):
    """
    Generate embedding for a single text.
    """
    model = _get_model()
    return model.encode(text if text else "", convert_to_numpy=True)


def embed_batch(texts):
    """
    Generate embeddings for multiple texts.
    """
    model = _get_model()
    return model.encode(texts, convert_to_numpy=True)


# ------------------------------------------------------------------
# Compatibility Wrappers
# ------------------------------------------------------------------

def get_embedding(text):
    """
    Returns embedding for a single text.
    """
    return embed_text(text)


def get_embeddings(texts):
    """
    Returns embeddings for multiple texts.
    """
    return embed_batch(texts)


def cosine_score(vec1, vec2):
    """
    Compute cosine similarity between two embedding vectors.
    """

    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return float(np.dot(vec1, vec2) / (norm1 * norm2))