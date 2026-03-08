# Semantic Search System

This project implements a lightweight semantic search system using the 20 Newsgroups dataset.

Features:

- Text embeddings using Sentence Transformers
- Fuzzy clustering of documents
- Semantic cache using cosine similarity
- FastAPI API service

Dataset:
20 Newsgroups dataset (~20,000 news articles)

Embedding Model:
all-MiniLM-L6-v2

Run the project:

pip install -r requirements.txt

uvicorn api:app --reload

Open API:

http://127.0.0.1:8000/docs