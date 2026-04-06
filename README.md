# Local Document Intelligence System

## Overview
A privacy-first, local system to search and ask questions about your documents (PDFs, text files, etc.) using local LLMs and vector search. No cloud APIs, no data leaves your machine.

### Features
- Point to a folder of documents and ask questions in plain English
- Accurate, sourced answers with references to original documents/passages
- Handles large documents and multi-document queries
- Modular: swap out LLM, embedding, or storage layers
- CLI and Streamlit web UI

### Stack
- Python 3.9+
- PyMuPDF/pdfplumber (PDF parsing)
- sentence-transformers (local embeddings)
- ChromaDB or FAISS (vector DB)
- Ollama (local LLMs: llama3, mistral, phi3)
- Streamlit (web UI)
- LangChain or LlamaIndex (optional, for orchestration)

### Quickstart
1. Clone the repo
2. `pip install -r requirements.txt`
3. Start Ollama and download a model (e.g., `ollama run llama3`)
4. Ingest your documents: `python ingest/main.py --folder /path/to/docs`
5. Ask questions via CLI or run the web UI: `streamlit run ui/app.py`

### Folder Structure
- ingest/: Document loading and chunking
- embed/: Embedding logic
- index/: Vector DB and storage
- query/: Query and retrieval logic
- llm/: Local LLM interface
- ui/: Streamlit app
- config/: Config files

### License
MIT
