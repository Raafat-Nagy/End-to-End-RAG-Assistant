from pathlib import Path
from uuid import uuid4

import faiss
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from ..config import settings


class FAISSVectorStore:
    """
    FAISS-based vector database wrapper for storing and retrieving document embeddings.

    Responsibilities:
    - Initialize or load existing FAISS index
    - Store embedded document chunks
    - Perform similarity search
    - Provide retriever interface for RAG pipeline
    """

    def __init__(self, embeddings: HuggingFaceEmbeddings):
        """
        Initialize vector store with embedding model.

        Args:
            embeddings (HuggingFaceEmbeddings): Embedding model used for vectorization
        """
        self.embeddings = embeddings
        self.path = Path(settings.FAISS_DIR)
        self.vector_store = self._init_vector_store()

    def _init_vector_store(self):
        """
        Initialize FAISS index.

        Logic:
        1. Try loading existing index from disk
        2. If not available → create a new FAISS index

        Returns:
            FAISS: Vector store instance
        """
        if (self.path / "index.faiss").exists():
            try:
                return self.load()
            except Exception as e:
                print(f"[WARNING] Failed to load FAISS index: {e}")

        print("[INFO] Creating a new FAISS index.")

        dim = len(self.embeddings.embed_query("init"))
        index = faiss.IndexFlatL2(dim)

        return FAISS(
            embedding_function=self.embeddings,
            index=index,
            docstore=InMemoryDocstore(),
            index_to_docstore_id={},
        )

    def add_documents(self, documents: list):
        """
        Add document chunks to vector store.

        Args:
            documents (list): List of LangChain Document chunks

        NextStep:
            Stores embeddings in FAISS index → makes them available for:
            - similarity search
            - RAG retrieval pipeline
        """
        if not documents:
            return

        uuids = [str(uuid4()) for _ in range(len(documents))]

        self.vector_store.add_documents(
            documents=documents,
            ids=uuids,
        )

        self.save()

    def search(self, query: str, k: int = 3):
        """
        Perform similarity search on vector database.

        Args:
            query (str): User question
            k (int): Number of top results

        Returns:
            list: Most relevant document chunks
        """
        return self.vector_store.similarity_search(query, k=k)

    def get_retriever(self, k: int = 3):
        """
        Convert vector store into retriever interface.

        Returns:
            Retriever: LangChain retriever object
        """
        return self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k},
        )

    def save(self):
        """
        Persist FAISS index to disk.
        """
        self.vector_store.save_local(self.path)

    def load(self):
        """
        Load FAISS index from disk.

        Returns:
            FAISS: Restored vector store instance
        """
        return FAISS.load_local(
            self.path,
            self.embeddings,
            allow_dangerous_deserialization=True,
        )
