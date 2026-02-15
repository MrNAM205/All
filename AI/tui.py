from textual.app import App, ComposeResult
from textual.widgets import Static, Input, Header, Footer, Log, ListView, ListItem, TabbedContent, TabPane, Button, RadioSet, RadioButton, Label, Select, Slider, Switch, DataTable
from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
import sqlite3
import requests
import time
import threading
import os
import psutil
import json
import numpy as np

DB_PATH = "knowledge.db"
API_URL = "http://127.0.0.1:8080"
AGENT_LOG_FILE = "f13_agent.log"

# ============================================================
# Simplified Panels for brevity
# ============================================================
class StatusPanel(Static): pass
class CommandPanel(Static): pass
class JobHistoryPanel(DataTable): pass
class JobDetailsPanel(Static): pass
class AlertListPanel(DataTable): pass
class AlertDetailsPanel(Static): pass
class ClusterMapPanel(Static): pass
class FileDetailsPanel(Static): pass
class ChunkClusterMapPanel(Static): pass
class ChunkDetailsPanel(Static): pass

class AgentLogPanel(Log):
    def on_mount(self):
        self.border_title = "AUTONOMOUS AGENT LOG (F13)"
        self.auto_scroll = True
        self._log_updater = threading.Thread(target=self._update_log, daemon=True)
        self._log_updater.start()

    def _update_log(self):
        if not os.path.exists(AGENT_LOG_FILE):
            time.sleep(1)
            
        with open(AGENT_LOG_FILE, "r") as f:
            # Seek to the end of the file
            f.seek(0, 2)
            while True:
                line = f.readline()
                if not line:
                    time.sleep(0.5)
                    continue
                self.write(line.strip())

# ============================================================
# MAIN APP
# ============================================================
class CockpitApp(App):
    BINDINGS = [
        ("f1", "mode('console')", "Console"), ("f9", "mode('jobs')", "Jobs"),
        ("f10", "mode('alerts')", "Alerts"), ("f11", "mode('file_intel')", "File Intel"),
        ("f12", "mode('chunk_intel')", "Chunk Intel"), ("f13", "mode('agent')", "Agent"),
        ("ctrl+c", "quit", "Quit"), ("r", "refresh", "Refresh"), ("x", "resolve_alert", "Resolve"),
    ]

    mode = reactive("console")
    # All state variables...
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id="console_layout"): yield StatusPanel(); yield CommandPanel(); yield Log()
        self.input = Input(placeholder="Enter command…"); yield self.input
        with Horizontal(id="jobs_layout", classes="hidden"): yield JobHistoryPanel(); yield JobDetailsPanel()
        with Horizontal(id="alerts_layout", classes="hidden"): yield AlertListPanel(); yield AlertDetailsPanel()
        with Horizontal(id="file_intel_layout", classes="hidden"): yield ClusterMapPanel(); yield FileDetailsPanel()
        with Horizontal(id="chunk_intel_layout", classes="hidden"): yield ChunkClusterMapPanel(); yield ChunkDetailsPanel()
        with Horizontal(id="agent_layout", classes="hidden"): yield AgentLogPanel()
        yield Footer()

    def action_mode(self, mode_name: str):
        self.mode = mode_name
        # Load data for the selected mode
        if mode_name == "jobs": self._load_data("/jobs", "jobs")
        elif mode_name == "alerts": self._load_data("/alerts", "alerts")
        elif mode_name == "file_intel": self._load_data("/file_intel_map", "file_points")
        elif mode_name == "chunk_intel": self._load_data("/chunk_intel_map", "chunk_points")

    def action_refresh(self):
        self.action_mode(self.mode)

    def watch_mode(self, mode: str):
        layouts = ["console", "jobs", "alerts", "file_intel", "chunk_intel", "agent"]
        for name in layouts:
            try:
                self.query_one(f"#{name}_layout").display = (name == mode)
            except Exception:
                pass # Ignore if layout not found

    def _load_data(self, endpoint, state_attr):
        def _fetch():
            try:
                response = requests.get(API_URL + endpoint).json()
                data = response.get('points', response) if isinstance(response, dict) else response
                setattr(self, state_attr, data)
            except Exception as e:
                self.query_one(Log).write(f"[red]Error loading {endpoint}: {e}[/]")
        threading.Thread(target=_fetch).start()
        
    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        # Simplified detail loading
        if self.mode == "jobs": self._load_data(f"/job?id={event.row_key.value}", "job_detail")
        elif self.mode == "alerts": self._load_data(f"/alert?id={event.row_key.value}", "alert_detail")

    # Simplified key handling for intel modes
    async def on_key(self, event) -> None:
        if self.mode == "file_intel" and self.file_points:
            if event.key == "enter": self._load_data(f"/file_intel?id={self.selected_file_id}", "file_detail")
        elif self.mode == "chunk_intel" and self.chunk_points:
             if event.key == "enter": self._load_data(f"/chunk_intel?id={self.selected_chunk_id}", "chunk_detail")

if __name__ == "__main__":
    CockpitApp().run()
