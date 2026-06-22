import os
import sys
import threading
import time
from pathlib import Path
import shutil

# Add the script directory to sys.path
sys.path.append(str(Path(__file__).parent.parent / "skills" / "docx" / "scripts" / "office"))
import soffice

def race_condition_shim():
    # Attempt to trigger race condition in _ensure_shim
    # We need to clear the shim first
    shim_path = Path(soffice._SHIM_SO)
    if shim_path.exists():
        shim_path.unlink()

    def call_ensure():
        try:
            soffice._ensure_shim()
        except Exception as e:
            print(f"Error in thread: {e}")

    threads = []
    for i in range(10):
        t = threading.Thread(target=call_ensure)
        threads.append(t)

    print("Starting multiple threads to call _ensure_shim concurrently...")
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    if shim_path.exists():
        print(f"Shim exists at {shim_path}")
    else:
        print("Shim NOT created.")

if __name__ == "__main__":
    race_condition_shim()
