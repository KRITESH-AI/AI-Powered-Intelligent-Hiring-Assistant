"""
Utility for splitting resume text into overlapping chunks.
"""

from typing import List


def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100,
) -> List[str]:
    """
    Split text into overlapping chunks.

    Args:
        text: Input resume text.
        chunk_size: Maximum characters in each chunk.
        overlap: Number of overlapping characters.

    Returns:
        List[str]: List of text chunks.
    """

    if not text or not text.strip():
        return []

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    sample_text = """
    Python Machine Learning TensorFlow Docker SQL
    Projects
    AI Hiring System
    RAG Chatbot
    Tesla Forecasting
    AWS Kubernetes Git
    """ * 15

    result = chunk_text(sample_text)

    print("=" * 60)
    print(f"Total Chunks: {len(result)}")
    print("=" * 60)

    for i, chunk in enumerate(result, start=1):
        print(f"\nChunk {i}")
        print("-" * 60)
        print(chunk[:200])