# src/build_index.py
import json, os, faiss, numpy as np
from tqdm import tqdm
from sentence_transformers import SentenceTransformer

DATA_PATH = "data/sample_gaming_corpus.jsonl"
INDEX_PATH = "data/index.faiss"
META_PATH = "data/meta.json"

def load_records(path):
    recs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            recs.append(json.loads(line))
    return recs

def l2_normalize(x):
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-12)

def main():
    recs = load_records(DATA_PATH)
    texts = [r["text"] for r in recs]

    print("Loading embedding model (CPU)…")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")  # small, fast, CPU-friendly
    embeddings = model.encode(texts, batch_size=32, convert_to_numpy=True, show_progress_bar=True)
    embeddings = l2_normalize(embeddings).astype("float32")

    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)  # cosine similarity via dot-product on normalized vectors
    index.add(embeddings)
    faiss.write_index(index, INDEX_PATH)

    # Save metadata parallel to vectors:
    meta = {"records": recs}
    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(meta, f)

    print(f"Indexed {len(recs)} chunks → {INDEX_PATH}")
    print(f"Metadata saved → {META_PATH}")

if __name__ == "__main__":
    main()
