# Basic PDF RAG Application

A simple Retrieval-Augmented Generation (RAG) application that answers questions using information from a PDF.

## How it works

1. Load PDF documents using PyMuPDF.
2. Split text into smaller chunks.
3. Generate embeddings using Gemini.
4. Store embeddings in PostgreSQL with pgvector.
5. Retrieve relevant chunks using vector search.
6. Generate answers using Gemini.

## Tech Stack

- Python
- LangChain
- Gemini API
- PostgreSQL
- pgvector
- Psycopg

## Project Files

- `ingest.py` – Loads, chunks, embeds and stores PDF content.
- `pdf_reader.py` – Retrieves relevant content and generates answers.
- `pdfs/` – Contains the source PDF.

## Setup

1. Install the required Python packages.
2. Configure your `.env` file with `GEMINI_API_KEY` and `SQL_PASSWORD`.
3. Create the PostgreSQL database and `pdf_chunks` table.
4. Run `python ingest.py` to store the PDF content.
5. Run `python pdf_reader.py` to ask questions.

## Learning Outcome

Built a basic end-to-end RAG pipeline using vector embeddings, PostgreSQL retrieval and LLM-based answer generation.