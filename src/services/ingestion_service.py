from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class IngestionService:
    """
    Handles document ingestion pipeline:
    1. Load PDFs from directory
    2. Split into chunks
    3. Prepare documents for embedding
    """

    def load_pdfs(self, path: str) -> list[Document]:
        """
        Load all PDF files from a directory.

        Resources: https://docs.langchain.com/oss/python/integrations/document_loaders/pypdfdirectory

        Args:
            path (str): Path to folder containing PDFs

        Returns:
            list[Document]: Loaded documents from all PDF files

        NextStep:
            Passes loaded documents to `chunk_documents()` for text splitting.
        """
        loader = PyPDFDirectoryLoader(path)
        return loader.load()

    def chunk_documents(
        self, docs: list[Document], chunk_size: int, chunk_overlap: int
    ) -> list[Document]:
        """
        Split documents into smaller chunks for embedding.

        Resources: https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter

        Args:
            docs (list[Document]): Loaded documents
            chunk_size (int): Size of each text chunk
            chunk_overlap (int): Overlap between chunks

        Returns:
            list[Document]: Chunked documents ready for embedding

        NextStep:
            Sends chunked documents to `process_folder()` for final pipeline completion
            or directly to embedding generation in the vector store.
        """
        if not docs:
            return []

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        return splitter.split_documents(docs)

    def process_folder(
        self, path: str, chunk_size: int, chunk_overlap: int
    ) -> list[Document]:
        """
        Full ingestion pipeline:
        Load PDFs + split into chunks

        Args:
            path (str): Folder path containing PDFs
            chunk_size (int): Chunk size for splitting text
            chunk_overlap (int): Overlap between chunks

        Returns:
            list[Document]: Final processed document chunks

        NextStep:
            Sends processed chunks to embedding service → then to vector store (FAISS)
            for indexing and retrieval during RAG queries.
        """
        docs = self.load_pdfs(path)
        return self.chunk_documents(docs, chunk_size, chunk_overlap)
