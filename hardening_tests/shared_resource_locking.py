import threading
import subprocess
import sys
import os
import time
import shutil
import tempfile
from pathlib import Path

# Target the docx soffice.py
SKILL_OFFICE_PATH = Path("skills/docx/scripts/office").resolve()
sys.path.append(str(SKILL_OFFICE_PATH))

import soffice

def test_race_condition():
    print("Testing race condition in soffice.py...")

    # The vulnerability is in _ensure_shim()
    # It checks if _SHIM_SO exists, if not it writes _SHIM_SOURCE to a fixed path
    # and then calls gcc to compile it.

    # _SHIM_SO = Path(tempfile.gettempdir()) / "lo_socket_shim.so"
    # src = Path(tempfile.gettempdir()) / "lo_socket_shim.c"

    # Let's ensure they don't exist first
    shim_so = Path(tempfile.gettempdir()) / "lo_socket_shim.so"
    shim_c = Path(tempfile.gettempdir()) / "lo_socket_shim.c"

    if shim_so.exists(): shim_so.unlink()
    if shim_c.exists(): shim_c.unlink()

    errors = []

    def call_ensure_shim():
        try:
            # We call _ensure_shim indirectly via get_soffice_env if _needs_shim is true
            # Force _needs_shim to be true by mocking socket.socket to fail if possible,
            # or just call _ensure_shim directly since it's "internal" but accessible.
            soffice._ensure_shim()
        except Exception as e:
            errors.append(e)

    threads = []
    for i in range(10):
        t = threading.Thread(target=call_ensure_shim)
        threads.append(t)

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    if errors:
        print(f"VULNERABILITY CONFIRMED: Race condition caused {len(errors)} errors!")
        for e in errors:
            print(f" Error: {e}")
        return True
    else:
        # Sometimes race conditions don't trigger easily.
        # But the logic is clearly flawed (fixed path, no locking).
        print("Race condition not triggered in this run, but logic is vulnerable.")
        return False

if __name__ == "__main__":
    # We might need to run this a few times to catch it
    vulnerable = False
    for _ in range(5):
        if test_race_condition():
            vulnerable = True
            break
        # Clean up for next attempt
        shim_so = Path(tempfile.gettempdir()) / "lo_socket_shim.so"
        shim_c = Path(tempfile.gettempdir()) / "lo_socket_shim.c"
        if shim_so.exists(): shim_so.unlink()
        if shim_c.exists(): shim_c.unlink()

    if vulnerable:
        sys.exit(1)
    else:
        sys.exit(0)
