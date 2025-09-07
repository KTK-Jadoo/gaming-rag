# src/query.py
import json, faiss, numpy as np
from sentence_transformers import SentenceTransformer

INDEX_PATH = "data/index.faiss"
META_PATH = "data/meta.json"

def l2_normalize(x):
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-12)

def search(query, k=3):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    q = model.encode([query], convert_to_numpy=True).astype("float32")
    q = l2_normalize(q)
    index = faiss.read_index(INDEX_PATH)
    D, I = index.search(q, k)
    with open(META_PATH, "r", encoding="utf-8") as f:
        meta = json.load(f)["records"]
    hits = []
    for rank, (idx, score) in enumerate(zip(I[0], D[0]), start=1):
        r = meta[idx]
        hits.append({
            "rank": rank,
            "score": float(score),
            "id": r["id"],
            "title": r["title"],
            "entity": r["entity"],
            "version": r["version"],
            "date": r["date"],
            "url": r["url"],
            "text": r["text"]
        })
    return hits

if __name__ == "__main__":
    q = input("Ask a question (e.g., What changed for Ahri?): ")
    results = search(q, k=3)
    for h in results:
        print(f"\n[{h['rank']}] score={h['score']:.3f} | {h['title']} ({h['version']} {h['date']})")
        print(f"entities={h['entity']} | url={h['url']}")
        print(f"text: {h['text']}")
