import time
from datetime import datetime
import subprocess
import json
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

"""
This is a script I'm using to log each agent's action in its respective worktree.
An observer
It captures any modifications to files or newly-created files.
It also captures a snapshot of its worktree every 30 seconds.
"""


WORKTREE = Path(".")  # run from inside the worktree
LOG_FILE = Path(".merge-futures-test-log.json")

events = []

class WriteHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
        if ".git" in event.src_path:
            return
        events.append({
            "type": "file_modified",
            "path": event.src_path,
            "timestamp_unix": time.time()
        })
        flush()

    def on_created(self, event):
        if event.is_directory or ".git" in event.src_path:
            return
        events.append({
            "type": "file_created",
            "path": event.src_path,
            "timestamp_unix": time.time()
        })
        flush()

def snapshot_git():
    result = subprocess.run(
        ["git", "diff", "--stat", "main"],
        capture_output=True, text=True, cwd=WORKTREE
    )
    events.append({
        "type": "git_snapshot",
        "timestamp": time.time(),
        "diff_stat": result.stdout
    })
    flush()

def flush():
    LOG_FILE.write_text(json.dumps(events, indent=2))

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(WriteHandler(), str(WORKTREE), recursive=True)
    observer.start()
    print(f"Watching {WORKTREE}, logging to {LOG_FILE}\n\n")
    try:
        while True:
            time.sleep(30)
            snapshot_git()
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
