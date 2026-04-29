from langchain_community.embeddings import HuggingFaceEmbeddings

from ..config import settings

_embeddings = None


def get_embeddings() -> HuggingFaceEmbeddings:
    """
    Initialize and return a singleton HuggingFace embedding model instance.

    This function ensures the model is loaded only once to optimize memory
    and performance across the application.

    Resources:
        https://docs.langchain.com/oss/python/integrations/embeddings/huggingfacehub

    Returns:
        HuggingFaceEmbeddings: Loaded embedding model instance

    NextStep:
        The generated embeddings are used by the Vector Store (FAISS)
        to convert document chunks into vector representations for:
        - Storage in the database
        - Similarity search during retrieval phase
        - Feeding context into the RAG pipeline
    """
    global _embeddings

    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL,
            cache_folder=str(settings.EMBEDDING_DIR),
        )

    return _embeddings
