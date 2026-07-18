"""
Resume Retriever using FAISS and Sentence Transformers.
"""

from typing import List

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class ResumeRetriever:
    """
    Builds a FAISS index from resume chunks and retrieves
    the most relevant chunks for a given query.
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):

        self.model = SentenceTransformer(model_name)
        self.index = None
        self.chunks = []

    def build_index(self, chunks: List[str]) -> None:
        """
        Build the FAISS index.

        Args:
            chunks: List of resume text chunks.
        """

        if not chunks:
            raise ValueError("No chunks provided to build index.")

        self.chunks = chunks

        embeddings = self.model.encode(
            chunks,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        embeddings = embeddings.astype("float32")

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
    ) -> List[str]:
        """
        Retrieve the most relevant resume chunks.

        Args:
            query: User question.
            top_k: Number of chunks to retrieve.

        Returns:
            List of relevant chunks.
        """

        if self.index is None:
            raise RuntimeError(
                "Index has not been built."
            )

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = query_embedding.astype("float32")

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for idx in indices[0]:

            if idx != -1:

                results.append(
                    self.chunks[idx]
                )

        return results

    def get_context(
        self,
        query: str,
        top_k: int = 3
    ) -> str:
        """
        Returns retrieved chunks as a single string.
        """

        chunks = self.retrieve(query, top_k)

        return "\n\n".join(chunks)