# src/app.py
from fastapi import FastAPI, Query
from pydantic import BaseModel
import json, faiss, numpy as np
from sentence_transformers import SentenceTransformer

INDEX_PATH = "data/index.faiss"
META_PATH = "data/meta.json"

app = FastAPI(title="Gaming RAG (Minimal)")

def l2_normalize(x):
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-12)

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
index = faiss.read_index(INDEX_PATH)
with open(META_PATH, "r", encoding="utf-8") as f:
    META = json.load(f)["records"]

class Hit(BaseModel):
    rank: int
    score: float
    id: str
    title: str
    entity: list
    version: str
    date: str
    url: str
    text: str

@app.get("/query", response_model=list[Hit])
def query(q: str = Query(...), k: int = Query(5, ge=1, le=20)):
    vec = model.encode([q], convert_to_numpy=True).astype("float32")
    vec = l2_normalize(vec)
    D, I = index.search(vec, k)
    out = []
    for rank, (idx, score) in enumerate(zip(I[0], D[0]), start=1):
        r = META[idx]
        out.append(Hit(
            rank=rank, score=float(score),
            id=r["id"], title=r["title"], entity=r["entity"],
            version=r["version"], date=r["date"], url=r["url"], text=r["text"]
        ))
    return out
