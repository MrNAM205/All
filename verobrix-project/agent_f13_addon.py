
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

# ... (rest of the imports and config)

# ============================================================ 
# AUTONOMOUS AGENT (F13)
# ============================================================ 
AGENT_LOG_FILE = "f13_agent.log"

def log_agent_action(message):
    """Writes a message to the agent's log file."""
    with open(AGENT_LOG_FILE, "a") as f:
        f.write(f"[{datetime.utcnow().isoformat()}] {message}\n")

def autonomous_agent_loop():
    """The main loop for the F13 autonomous agent."""
    log_agent_action("Autonomous agent loop started.")
    last_check_time = datetime.utcnow() - timedelta(minutes=5) # Check last 5 mins on startup

    while True:
        try:
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()

            # SENSE: Look for new, successfully ingested files
            c.execute(
                "SELECT id, label, finished_at FROM jobs WHERE type = 'ingest' AND status = 'done' AND finished_at > ?",
                (last_check_time.isoformat(),)
            )
            newly_ingested_jobs = c.fetchall()
            conn.close()

            if newly_ingested_jobs:
                # THINK / ACT
                for job_id, filename, finished_at_str in newly_ingested_jobs:
                    log_agent_action(f"SENSE: New file '{filename}' ingested (Job ID: {job_id}).")
                    
                    # Invalidate caches to trigger recalculation
                    log_agent_action(f"THINK: Intelligence maps are stale. Triggering invalidation.")
                    if FILE_INTEL_MAP_CACHE.get("data") is not None:
                        FILE_INTEL_MAP_CACHE["data"] = None
                        log_agent_action(f"ACT: File intel map cache invalidated.")
                    
                    if CHUNK_INTEL_MAP_CACHE.get("data") is not None:
                        CHUNK_INTEL_MAP_CACHE["data"] = None
                        log_agent_action(f"ACT: Chunk intel map cache invalidated.")
                
                # Update last check time to the most recent event
                last_check_time = max(datetime.fromisoformat(j[2]) for j in newly_ingested_jobs)
            
            else:
                # No new events, just log a heartbeat
                # log_agent_action("Heartbeat: No new ingestion events detected.")
                pass


        except Exception as e:
            log_agent_action(f"ERROR: Autonomous agent loop failed: {e}")
            create_alert("critical", "agent", "Autonomous agent loop exception", {"error": str(e)})
        
        time.sleep(10) # Agent thinks every 10 seconds


# ... (rest of agent.py)

def main():
    init_db()
    # Clear agent log on startup
    if os.path.exists(AGENT_LOG_FILE):
        os.remove(AGENT_LOG_FILE)

    threading.Thread(target=start_api_server, daemon=True).start()
    threading.Thread(target=folder_watcher, daemon=True).start()
    threading.Thread(target=autonomous_agent_loop, daemon=True).start() # Start F13 agent
    
    print("AI Cockpit is online.")
    # CLI loop can be added here if needed

if __name__ == "__main__":
    main()
