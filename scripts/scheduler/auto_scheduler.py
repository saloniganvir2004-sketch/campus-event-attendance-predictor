import schedule
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("logs/pipeline.log")
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

def run_pipeline():
    print("\nStarting pipeline...\n")
    with LOG_FILE.open("a") as log:
        log.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Pipeline started\n")

    result = subprocess.run(
        [sys.executable, "scripts/scheduler/run_pipeline.py"],
        check=False,
    )

    with LOG_FILE.open("a") as log:
        status = "finished" if result.returncode == 0 else f"failed (exit code {result.returncode})"
        log.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Pipeline {status}\n")

    print("\nPipeline execution finished.\n")


schedule.every(10).seconds.do(run_pipeline)

print("Scheduler started...")
print("Waiting for scheduled execution...")

while True:
    schedule.run_pending()
    time.sleep(1)