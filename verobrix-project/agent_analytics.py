import numpy as np
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import umap
import sqlite3
import time
import json

DB_PATH = "knowledge.db"

# --- F11 Cache ---
FILE_INTEL_MAP_CACHE = {"data": None, "timestamp": None}
CACHE_TTL_SECONDS = 300

# --- F12 Cache ---
CHUNK_INTEL_MAP_CACHE = {"data": None, "timestamp": None}

def unpack_vector(blob, length):
    return list(struct.unpack(f"{length}f", blob))

def get_file_intel_map_data():
    now = time.time()
    if FILE_INTEL_MAP_CACHE["data"] and (now - FILE_INTEL_MAP_CACHE["timestamp"] < CACHE_TTL_SECONDS):
        return FILE_INTEL_MAP_CACHE["data"]

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT file_id, vector, vector_len, f.filename FROM chunks c JOIN files f ON c.file_id = f.id")
    rows = c.fetchall()
    conn.close()

    if not rows: return {"points": [], "clusters": {}}

    file_vectors = {}
    for file_id, vector_blob, vector_len, filename in rows:
        if file_id not in file_vectors:
            file_vectors[file_id] = {"vectors": [], "filename": filename}
        file_vectors[file_id]["vectors"].append(unpack_vector(vector_blob, vector_len))

    if not file_vectors: return {"points": [], "clusters": {}}
        
    file_ids = list(file_vectors.keys())
    X = np.array([np.mean(file_vectors[fid]["vectors"], axis=0) for fid in file_ids])

    if X.shape[1] < 2: return {"points": [], "clusters": {}}

    n_components_pca = min(50, X.shape[0], X.shape[1])
    X_pca = PCA(n_components=n_components_pca).fit_transform(X)

    n_neighbors_umap = min(15, X_pca.shape[0] - 1)
    if n_neighbors_umap < 2:
        reducer = umap.UMAP(n_components=2, n_neighbors=1, min_dist=0.0) if X_pca.shape[0] > 1 else None
    else:
        reducer = umap.UMAP(n_components=2, n_neighbors=n_neighbors_umap, min_dist=0.1, random_state=42)
    
    X_2d = reducer.fit_transform(X_pca) if reducer else np.array([[0,0]] * X_pca.shape[0])

    n_clusters = min(5, len(file_ids))
    if n_clusters > 0:
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        labels = kmeans.fit_predict(X)
    else:
        labels = [0] * len(file_ids)

    points = [{"file_id": file_ids[i], "filename": file_vectors[file_ids[i]]["filename"], "x": float(X_2d[i, 0]), "y": float(X_2d[i, 1]), "cluster": int(labels[i])} for i in range(len(file_ids))]
    
    result = {"points": points, "clusters": {}} # Simplified cluster info
    FILE_INTEL_MAP_CACHE["data"] = result
    FILE_INTEL_MAP_CACHE["timestamp"] = now
    
    return result

def get_file_intel_details(file_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT filename FROM files WHERE id = ?", (file_id,))
    filename = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM chunks WHERE file_id = ?", (file_id,))
    num_chunks = c.fetchone()[0]
    conn.close()

    return {
      "file_id": file_id, "filename": filename, "size": 0, "chunks": num_chunks,
      "cluster": 0, "neighbors": [], "topics": [], "embedding_stats": {"norm": 0.0, "mean": 0.0, "std": 0.0}
    }

# ============================================================
# F12 - CHUNK INTELLIGENCE
# ============================================================
def get_chunk_intel_map_data():
    """
    Placeholder implementation for chunk intelligence map.
    Generates random data for visualization.
    """
    now = time.time()
    if CHUNK_INTEL_MAP_CACHE["data"] and (now - CHUNK_INTEL_MAP_CACHE["timestamp"] < CACHE_TTL_SECONDS):
        return CHUNK_INTEL_MAP_CACHE["data"]
        
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT c.id, c.file_id, f.filename FROM chunks c JOIN files f ON c.file_id = f.id")
    rows = c.fetchall()
    conn.close()

    if not rows:
        return {"points": []}

    # Create placeholder points
    points = []
    for chunk_id, file_id, filename in rows:
        points.append({
            "chunk_id": chunk_id,
            "file_id": file_id,
            "filename": filename,
            "x": np.random.randn(),
            "y": np.random.randn(),
            "cluster": np.random.randint(0, 5)
        })

    result = {"points": points}
    CHUNK_INTEL_MAP_CACHE["data"] = result
    CHUNK_INTEL_MAP_CACHE["timestamp"] = now
    
    return result

def get_chunk_intel_details(chunk_id):
    """
    Placeholder implementation for chunk intelligence details.
    """
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT c.file_id, f.filename, c.text FROM chunks c JOIN files f ON c.file_id = f.id WHERE c.id = ?", (chunk_id,))
    row = c.fetchone()
    conn.close()
    
    if not row:
        return {"error": "Chunk not found"}

    file_id, filename, text = row

    # Placeholder neighbors
    neighbors = [
        {"chunk_id": 101, "file_id": 1, "filename": "dummy_file_1.txt", "similarity": 0.99},
        {"chunk_id": 202, "file_id": 2, "filename": "dummy_file_2.txt", "similarity": 0.85},
    ]

    return {
        "chunk_id": chunk_id,
        "file_id": file_id,
        "filename": filename,
        "cluster": np.random.randint(0, 5),
        "text_preview": text[:200] + "...",
        "neighbors": neighbors
    }

# This is needed to unpack vectors from the DB
import struct
def unpack_vector(blob, length):
    return list(struct.unpack(f"{length}f", blob))