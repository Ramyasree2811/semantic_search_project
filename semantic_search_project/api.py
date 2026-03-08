from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from cache import SemanticCache

app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")

cache = SemanticCache()

class Query(BaseModel):
    query:str


@app.post("/query")
def ask(q:Query):

    embedding = model.encode(q.query)

    hit,data,score = cache.search(embedding)

    if hit:

        return {
            "query":q.query,
            "cache_hit":True,
            "matched_query":data["query"],
            "similarity_score":float(score),
            "result":data["result"],
            "dominant_cluster":1
        }

    result = "Example search result"

    cache.add(q.query,embedding,result)

    return {
        "query":q.query,
        "cache_hit":False,
        "similarity_score":0,
        "result":result,
        "dominant_cluster":1
    }


@app.get("/cache/stats")
def stats():

    return cache.stats()


@app.delete("/cache")
def clear():

    cache.clear()

    return {"message":"cache cleared"}
# model = SentenceTransformer("all-MiniLM-L6-v2")
