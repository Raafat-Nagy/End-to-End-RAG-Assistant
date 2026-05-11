# End To End RAG Assistant

## Overview

This project is an **End-to-End Retrieval-Augmented Generation (RAG) system** built using **FastAPI, LangChain, and FAISS**.

It allows users to upload PDF documents, process and embed their content, store vector representations in a FAISS database, and query the knowledge base using a Large Language Model (Groq).

A lightweight frontend interface is included for interacting with the system.

---

## Demo Video

Watch the full demonstration on YouTube:

[![Watch the video](https://img.youtube.com/vi/BU5qdgPPQN0/hqdefault.jpg)](https://youtu.be/BU5qdgPPQN0)

---

## Key Features

- PDF document upload and management
- Configurable document chunking (size + overlap)
- Embedding generation using HuggingFace Sentence Transformers
- Vector storage using FAISS
- RAG-based question answering pipeline
- Groq LLM integration for fast inference
- Modular FastAPI backend architecture
- Simple frontend interface (HTML + JavaScript)
- Resettable indexing for new projects

---

## System Architecture

The system follows a standard RAG pipeline:

1. User uploads PDF documents
2. Files are stored in the upload directory
3. User triggers processing
4. Documents are:
   - Loaded from disk
   - Split into chunks
   - Converted into embeddings

5. Embeddings are stored in FAISS vector database
6. User submits a question
7. Retriever fetches most relevant chunks
8. LLM generates final response using retrieved context

---

## Project Structure

```txt
.
├── .env
├── .gitignore
├── Makefile
├── requirements.txt
└── src/
    ├── main.py
    ├── config/
    │   └── settings.py
    ├── llm/
    │   └── groq.py
    ├── routers/
    │   ├── chat.py
    │   ├── upload.py
    │   ├── ingestion.py
    │   ├── health.py
    │   └── dependencies.py
    ├── services/
    │   ├── upload.py
    │   ├── ingestion_service.py
    │   ├── embedding_service.py
    │   └── rag_chain_service.py
    ├── vectorstore/
    │   └── faiss_store.py
    ├── schemas/
    │   └── rag.py
    ├── static/
    │   ├── app.js
    │   └── logo.png
    ├── templates/
    │   └── index.html
    ├── data/
    │   ├── uploads/
    │   └── vectorstore/
    │       └── faiss_index/
    └── assets/
        └── models/
            └── MiniLM_Embedding_Model/
```

---

## Frontend

A minimal but functional UI is included to interact with the backend.

### Features

- Upload PDF files
- Configure:
  - Chunk size
  - Chunk overlap
  - Reset project option

- Trigger document processing
- Chat interface for querying the knowledge base
- Real-time responses from the RAG pipeline

### Tech Stack

- HTML
- Vanilla JavaScript
- Fetch API

---

## Installation

### 1. Clone repository

```bash
git clone <repo-url>
cd <project-folder>
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Environment setup

Create `.env` file from example:

```bash
cp env.example .env
```

Configure required values:

- GROQ_API_KEY
- GROQ_MODEL

---

### 4. Run the application

Using Makefile:

```bash
make run
```

Or directly:

```bash
python -m src.main
```

---

## API Endpoints

### Upload PDF

```http
POST /upload
```

Uploads a PDF file to the system.

---

### Process Documents

```http
POST /process
```

Processes uploaded PDFs:

- chunking
- embedding
- storing in FAISS

---

### Chat with RAG System

```http
POST /chat
```

Query the system using natural language.

---

## Design Decisions

### Vector Store

- FAISS is used for fast local similarity search
- Persistent index stored on disk

### Embeddings

- HuggingFace Sentence Transformers
- Cached locally to avoid repeated downloads

### LLM

- Groq API used for fast inference
- Integrated via LangChain abstraction layer

### Architecture

- Fully modular service-based design
- Separation between ingestion, embedding, retrieval, and generation

---

## Performance Considerations

- Embeddings are cached to improve startup time
- FAISS index is persisted for reuse
- Retriever limits top-k results for faster inference
- Lazy initialization of vector store

---

## Extensibility

The system is designed to be easily extended:

- Swap FAISS with Pinecone or Weaviate
- Replace Groq with OpenAI or local LLMs
- Add metadata filtering for retrieval
- Extend frontend into React or Next.js
- Add streaming responses

---

## Future Improvements

- Streaming chat responses
- Authentication layer
- Multi-user support
- Document preview UI
- Advanced reranking models
- Hybrid search (BM25 + embeddings)

---

## Final Note

This project demonstrates a complete **production-style RAG pipeline**, including ingestion, embedding, vector storage, retrieval, and LLM-based generation, with a simple interactive frontend.

---
