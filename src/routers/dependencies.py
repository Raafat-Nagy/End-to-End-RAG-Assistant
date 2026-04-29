from ..services import RAGChainService, UploadService, get_embeddings
from ..vectorstore.faiss_store import FAISSVectorStore

_vector_store = None


def get_store():
    global _vector_store
    if _vector_store is None:
        _vector_store = FAISSVectorStore(get_embeddings())
    return _vector_store


def get_rag_service():
    vector_store = get_store()
    return RAGChainService(vector_store.get_retriever(2))


def get_upload_service():
    return UploadService()
