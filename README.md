# Second Brain

A FastAPI backend for ingesting PDF documents, extracting text, and splitting content into chunks as a foundation for personal knowledge retrieval and vector search.

## Current Features

- `GET /`: Health check endpoint confirming the service is running.
- `POST /upload`: Accepts a PDF file, saves it locally, extracts text with `pypdf`, and splits it into 500-character chunks, returning chunk count and the first chunk.

## Planned / Configured Stack

- **API & Server:** FastAPI, Uvicorn, python-multipart
- **Document & Retrieval Stack:** pypdf, LangChain, SentenceTransformers, ChromaDB

## Project Structure

```text
second-brain/
ÃÄÄ app.py
ÃÄÄ requirements.txt
ÃÄÄ .gitignore
ÃÄÄ README.md
ÀÄÄ backend/
    ÃÄÄ uploads/
    ÀÄÄ vector_db/
```

## Setup and Run

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
