
def rag_search(query: str):
    """
    Performs a semantic search and formats the results.
    """
    # Note: semantic_search_detailed is not defined in the provided agent.py
    # I will assume it exists based on previous context.
    # If not, I will need to create it.
    
    # Let's define a dummy semantic_search_detailed for now.
    def semantic_search_detailed(qvec, top_k=5):
        # This is a dummy function. In a real scenario, this would
        # connect to a vector database and perform a search.
        return [
            {
                "chunk_index": i,
                "file": f"file_{i}.txt",
                "similarity": 1.0 - (i * 0.1),
                "text": f"This is a dummy chunk {i} for the query: {qvec}",
            }
            for i in range(top_k)
        ]

    qvec = embed_text(query)
    results = semantic_search_detailed(qvec, top_k=5)

    formatted = [
        {
            "file": r["file"],
            "chunk_id": int(r["chunk_index"]),
            "score": float(r["similarity"]),
            "text": r["text"],
        }
        for r in results
    ]
    return {"results": formatted}

class AgentRequestHandler(BaseHTTPRequestHandler):
    # ... existing code ...
    def do_POST(self):
        data = self._read_json()
        if self.path == '/shell':
            job_id = start_job("shell", data['command'])
            result = run_shell(data['command'])
            finish_job(job_id, "done" if result['exit_code'] == 0 else "error", result)
            self._send_json(result)
        elif self.path == '/alert_resolve':
            resolve_alert_by_id(data['id']); self._send_json({"status":"ok"})
        elif self.path == '/rag_query':
            query = data.get("query", "")
            if not query:
                return self._send_json({"results": []}), 400
            
            results = rag_search(query)
            self._send_json(results)
        # ... other POST handlers
