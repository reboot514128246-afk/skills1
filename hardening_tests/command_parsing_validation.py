import subprocess
import os
import sys
import time
from pathlib import Path

# Path to the script we're testing
WITH_SERVER_PATH = Path("skills/webapp-testing/scripts/with_server.py").resolve()

def test_command_injection():
    print("Testing command injection in with_server.py...")

    canary_file = Path("/tmp/pwned_cmd_injection")
    if canary_file.exists():
        canary_file.unlink()

    # The vulnerability: subprocess.Popen(server['cmd'], shell=True, ...)
    # If we pass a command that contains shell metacharacters, they will be executed.

    # We need a dummy port that is NOT in use, and we need a dummy command to run after.
    # The script waits for the port to be open.
    # So if we inject a command that starts a "server" on that port, it might work.

    # Actually, we don't even need it to be ready if we just want to see if the injection works.
    # But the script might fail before running the main command.

    # Injection: "echo starting && touch /tmp/pwned_cmd_injection && nc -l -p 9999"
    # We use 9999 as a port.

    cmd = [
        sys.executable, str(WITH_SERVER_PATH),
        "--server", f"echo starting && touch {canary_file} && nc -l -p 9999",
        "--port", "9999",
        "--timeout", "5",
        "--", "echo", "done"
    ]

    print(f"Running command: {' '.join(cmd)}")

    # Run it in the background or with a timeout
    try:
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # Give it a few seconds to execute the injected command
        time.sleep(2)
        proc.terminate()
    except Exception as e:
        print(f"Error running test: {e}")

    if canary_file.exists():
        print("VULNERABILITY CONFIRMED: Command injection successful!")
        canary_file.unlink()
        return True
    else:
        print("Vulnerability not triggered.")
        return False

if __name__ == "__main__":
    vulnerable = test_command_injection()
    if vulnerable:
        sys.exit(1)
    else:
        sys.exit(0)
