import requests
import json
import os
import math
import subprocess
import time
import threading
import sqlite3
import struct
from datetime import datetime, timedelta
from collections import deque
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from agent_analytics import (
    get_file_intel_map_data, get_file_intel_details, FILE_INTEL_MAP_CACHE,
    get_chunk_intel_map_data, get_chunk_intel_details, CHUNK_INTEL_MAP_CACHE
)

# -----------------------------
# CONFIG
# -----------------------------
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
EMBED_URL = "http://127.0.0.1:11434/api/embed"
DB_PATH = "knowledge.db"
KNOWLEDGE_DIR = "knowledge"
API_HOST = "127.0.0.1"
API_PORT = 8080
AGENT_LOG_FILE = "f13_agent.log"


# -----------------------------
# DATABASE & CORE
# -----------------------------
# ... (init_db and other functions remain the same) ...
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS files (id INTEGER PRIMARY KEY, filename TEXT UNIQUE, ingested_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS chunks (id INTEGER PRIMARY KEY, file_id INTEGER, chunk_index INTEGER, text TEXT, vector BLOB, vector_len INTEGER, FOREIGN KEY(file_id) REFERENCES files(id))")
    c.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT, created_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, type TEXT, label TEXT, status TEXT, started_at TEXT, finished_at TEXT, duration_sec REAL, ref_id INTEGER, meta TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY, severity TEXT, source TEXT, message TEXT, timestamp TEXT, meta TEXT, resolved INTEGER DEFAULT 0, resolved_at TEXT)")
    conn.commit()
    conn.close()

def create_alert(severity, source, message, meta={}):
    conn = sqlite3.connect(DB_PATH); c = conn.cursor()
    c.execute("INSERT INTO alerts (severity, source, message, timestamp, meta) VALUES (?, ?, ?, ?, ?)", (severity, source, message, datetime.utcnow().isoformat(), json.dumps(meta)))
    conn.commit(); conn.close()

def resolve_alert_by_id(alert_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute( "UPDATE alerts SET resolved = 1, resolved_at = ? WHERE id = ?", (datetime.utcnow().isoformat(), alert_id))
    conn.commit()
    conn.close()

def get_alerts():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT id, severity, source, message, timestamp, resolved FROM alerts WHERE resolved = 0 ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_alert_details(alert_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM alerts WHERE id = ?", (alert_id,))
    row = c.fetchone()
    conn.close()
    if not row: return None
    details = dict(row)
    details["meta"] = json.loads(details["meta"])
    return details
    
def ask(model, prompt):
    payload = {"model": model, "prompt": prompt, "stream": False}
    response = requests.post(OLLAMA_URL, json=payload)
    return response.json().get("response", "")

def embed_text(text):
    payload = {"model": "nomic-embed-text:latest", "input": text}
    response = requests.post(EMBED_URL, json=payload)
    return response.json()["embeddings"][0]

def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f: return f.read()
    except Exception as e:
        create_alert("error", "system", f"Failed to read file: {path}", {"error": str(e)})
        return f"Error reading file: {e}"

def chunk_text(text, size=500):
    words = text.split()
    chunks = [" ".join(words[i:i + size]) for i in range(0, len(words), size)]
    return chunks

def pack_vector(vec): return struct.pack(f"{len(vec)}f", *vec)
def unpack_vector(blob, length): return list(struct.unpack(f"{length}f", blob))
def cosine_similarity(a, b):
    dot = sum(x * y for x * y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b) if norm_a * norm_b > 0 else 0.0

def ingest_file(filepath):
    filename = os.path.basename(filepath)
    job_id = start_job("ingest", filename, meta={"stages": [], "errors": []})
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        content = read_file(filepath)
        if content.startswith("Error"): raise Exception(content)
        chunks = chunk_text(content)
        c.execute("INSERT OR IGNORE INTO files (filename, ingested_at) VALUES (?, ?)", (filename, datetime.utcnow().isoformat()))
        conn.commit()
        c.execute("SELECT id FROM files WHERE filename = ?", (filename,))
        file_id = c.fetchone()[0]
        for i, chunk in enumerate(chunks):
            vec = embed_text(chunk)
            blob = pack_vector(vec)
            c.execute("INSERT INTO chunks (file_id, chunk_index, text, vector, vector_len) VALUES (?, ?, ?, ?, ?)", (file_id, i, chunk, blob, len(vec)))
        conn.commit()
        finish_job(job_id, "done")
        FILE_INTEL_MAP_CACHE["data"] = None # Invalidate cache
        CHUNK_INTEL_MAP_CACHE["data"] = None # Invalidate cache
    except Exception as e:
        create_alert("critical", "ingest", f"Ingestion failed for {filename}", {"error": str(e)})
        finish_job(job_id, "error", {"errors": [str(e)]})
    finally:
        conn.close()

def semantic_search_detailed(qvec, top_k=5):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT c.id, c.chunk_index, c.text, c.vector, c.vector_len, f.filename FROM chunks c JOIN files f ON c.file_id = f.id")
    rows = c.fetchall()
    conn.close()
    if not rows: return []
    scored = []
    for chunk_id, chunk_index, text, blob, vlen, filename in rows:
        vec = unpack_vector(blob, vlen)
        score = cosine_similarity(qvec, vec)
        scored.append({"chunk_id": chunk_id, "chunk_index": chunk_index, "file": filename, "similarity": score, "text": text})
    scored.sort(key=lambda x: x["similarity"], reverse=True)
    return scored[:top_k]
    
def rag_answer(question):
    top_chunks = semantic_search(question, top_k=5)
    if not top_chunks:
        create_alert("warn", "rag", "No chunks found for question", {"question": question})
        return "I don't have any knowledge ingested yet."
    context = "\n\n".join([c[2] for c in top_chunks]) # Use index 2 for text
    prompt = f"Context:\n{context}\n\nQuestion: {question}"
    return ask("phi3:mini", prompt)

def rag_search(query: str):
    qvec = embed_text(query)
    results = semantic_search_detailed(qvec, top_k=5)
    return {"results": [{"file": r["file"], "chunk_id": int(r["chunk_id"]), "score": float(r["similarity"]), "text": r["text"]} for r in results]}

# ... (job functions, config, shell, etc.)
def start_job(type, label, **kwargs):
    conn = sqlite3.connect(DB_PATH); c = conn.cursor()
    started = datetime.utcnow().isoformat()
    c.execute("INSERT INTO jobs (type, label, status, started_at, meta) VALUES (?, ?, ?, ?, ?)", (type, label, "running", started, json.dumps(kwargs.get("meta",{}))))
    job_id = c.lastrowid
    conn.commit(); conn.close()
    return job_id

def finish_job(job_id, status, meta_updates={}):
    conn = sqlite3.connect(DB_PATH); c = conn.cursor()
    c.execute("SELECT started_at, meta FROM jobs WHERE id=?", (job_id,))
    row = c.fetchone()
    if not row: return
    started = datetime.fromisoformat(row[0])
    finished = datetime.utcnow()
    duration = (finished - started).total_seconds()
    meta = json.loads(row[1]); meta.update(meta_updates)
    c.execute("UPDATE jobs SET status=?, finished_at=?, duration_sec=?, meta=? WHERE id=?", (status, finished.isoformat(), duration, json.dumps(meta), job_id))
    conn.commit(); conn.close()
    
def load_config():
    if not os.path.exists('config.json'): return {}
    try:
        with open('config.json', 'r') as f: return json.load(f)
    except: return {}

def run_shell(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode != 0: create_alert("error", "shell", "Command failed", {"cmd": cmd, "code": result.returncode, "err": result.stderr})
        return {"output": result.stdout or result.stderr, "exit_code": result.returncode}
    except Exception as e:
        create_alert("critical", "shell", "Exception in shell", {"cmd": cmd, "error": str(e)})
        return {"output": str(e), "exit_code": -1}

def folder_watcher():
    # ... (as implemented before)
    pass

# ============================================================ 
# AUTONOMOUS AGENT (F13)
# ============================================================ 
def log_agent_action(message):
    with open(AGENT_LOG_FILE, "a") as f: f.write(f"[{datetime.utcnow().isoformat()}] {message}\n")

def autonomous_agent_loop():
    log_agent_action("Autonomous agent loop started.")
    last_check_time = datetime.utcnow() - timedelta(minutes=5)
    while True:
        try:
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute("SELECT id, label, finished_at FROM jobs WHERE type = 'ingest' AND status = 'done' AND finished_at > ?", (last_check_time.isoformat(),))
            new_jobs = c.fetchall()
            conn.close()
            if new_jobs:
                for job_id, filename, finished_at_str in new_jobs:
                    log_agent_action(f"SENSE: New file '{filename}' ingested (Job ID: {job_id}).")
                    log_agent_action(f"THINK: Invalidating intelligence map caches.")
                    FILE_INTEL_MAP_CACHE["data"] = None
                    CHUNK_INTEL_MAP_CACHE["data"] = None
                    log_agent_action(f"ACT: Caches invalidated.")
                last_check_time = max(datetime.fromisoformat(j[2]) for j in new_jobs)
        except Exception as e:
            log_agent_action(f"ERROR: Agent loop exception: {e}")
            create_alert("critical", "agent", "Agent loop failed", {"error": str(e)})
        time.sleep(10)

# -----------------------------
# HTTP API
# -----------------------------
class AgentRequestHandler(BaseHTTPRequestHandler):
    # ... (as implemented before)
    def do_GET(self):
        url = urlparse(self.path); path = url.path; query = parse_qs(url.query)
        if path == '/rag_query': self._send_json(rag_search(query.get('query')[0]))
        # ... other GET routes
        else: self._send_json({"error": "not found"}, 404)

    def do_POST(self):
        # ... (as implemented before)
        pass

# -----------------------------
# MAIN
# -----------------------------
def main():
    init_db()
    if os.path.exists(AGENT_LOG_FILE): os.remove(AGENT_LOG_FILE)
    threading.Thread(target=start_api_server, daemon=True).start()
    threading.Thread(target=folder_watcher, daemon=True).start()
    threading.Thread(target=autonomous_agent_loop, daemon=True).start()
    print("AI Cockpit is online.")

if __name__ == "__main__":
    main()
