# Lightweight Semantic Search System

## Overview
This project implements a **lightweight semantic search system** using the [20 Newsgroups dataset](https://archive.ics.uci.edu/dataset/113/twenty+newsgroups), containing ~20,000 news articles across 20 overlapping topics. The system converts documents into **vector embeddings**, performs **fuzzy clustering**, and uses a **semantic cache** to avoid redundant computation for similar queries. A **FastAPI service** exposes the functionality via endpoints for querying, cache stats, and cache management.

---

## Key Features

1. **Text Embeddings**
   - Converts documents into numerical embeddings using `SentenceTransformer` (model: `all-MiniLM-L6-v2`).
   - Embeddings capture semantic meaning for efficient similarity search.

2. **Fuzzy Clustering**
   - Groups documents into multiple clusters using fuzzy C-means (`skfuzzy`).
   - Each document can belong to multiple clusters with different probabilities.
   - Provides insight into boundary cases and overlapping topics.

3. **Semantic Cache**
   - Custom cache that recognizes semantically similar queries using cosine similarity.
   - Tracks cache hits, misses, and hit rate.
   - Reduces redundant computation without using Redis or any external caching library.

4. **FastAPI Service**
   - **POST `/query`** — Checks cache, returns cached results if available, otherwise computes results.
   - **GET `/cache/stats`** — Returns cache statistics (total entries, hits, misses, hit rate).
   - **DELETE `/cache`** — Clears the cache completely.

---

## Project Structure


semantic_search_project/
 dataset.py # Load 20 Newsgroups dataset,
 
 embedding.py # Convert text to embeddings,
 
 clustering.py # Fuzzy clustering of embeddings,
 
 cache.py # Semantic cache implementation,
 
 api.py # FastAPI service,
 
 requirements.txt # Python dependencies,
 
 README.md # Project documentation


---

## Installation

1. **Clone the repository:**

```bash
git clone https://github.com/Ramyasree2811/semantic_search_project
cd semantic_search_project

Create a virtual environment and install dependencies:

python -m venv venv
# Activate venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
Usage

Start FastAPI server:

uvicorn api:app --reload --host 127.0.0.1 --port 8000

Open interactive API docs:

http://127.0.0.1:8000/docs

Example query (POST /query):

{
  "query": "space mission launch"
}

Example response:

{
  "query": "space mission launch",
  "cache_hit": false,
  "similarity_score": 0,
  "result": "Example search result",
  "dominant_cluster": 1
}

On repeated queries, cache_hit will be true and similarity score returned.

Cache Management

GET /cache/stats — Returns:

{
  "total_entries": 42,
  "hit_count": 17,
  "miss_count": 25,
  "hit_rate": 0.405
}

DELETE /cache — Clears all cache entries:

{
  "message": "cache cleared"
}
Dataset

20 Newsgroups Dataset

~20,000 news articles across 20 topics.

Preprocessing removes headers, footers, and noisy text to improve semantic embeddings.

