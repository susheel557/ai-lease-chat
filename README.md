# AI-Powered Lease Chat with Source Citation

## Overview
This project implements a document-aware chat system for legal documents using the
Nelly’s Italian Café Lease as the source.

The system ingests the lease, extracts structured lease data, and supports
contextual Q&A with explicit page-level source citations.

The design prioritizes accuracy, traceability, and auditability over free-form generation.

---

## Key Design Decisions
- Page-aware document ingestion for accurate citations
- Open-source semantic embeddings (SentenceTransformers)
- FAISS vector index for efficient retrieval
- Extractive question answering to prevent hallucinations
- Decoupled ingestion and chat layers

---

## Project Structure
- `ingest.py` – Loads the lease, chunks text, builds FAISS index
- `chat.py` – Contextual Q&A with source attribution
- `lease_summary.py` – Structured lease field extraction
- `lease_index/` – Prebuilt FAISS index (generated during ingestion)

---

## How to Run

### 1. Install dependencies

pip install -r requirements.txt
pip install langchain-huggingface sentence-transformers torch

### 2. Run ingestion 
python ingest.py

### 3. Run chat
python chat.py

Example Query
When does rent begin?

Example Response
RENT COMMENCEMENT DATE: April 1, 2014
Source: Nelly’s Italian Café Lease, Page 2

Notes on AI Usage-

AI is used strictly for semantic retrieval.
Answer generation is extractive to ensure legal accuracy and traceability.
