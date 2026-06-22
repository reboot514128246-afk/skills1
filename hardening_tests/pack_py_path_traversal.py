import os
import shutil
from pathlib import Path
import sys
import tempfile

# Add the script directory to sys.path
sys.path.append(str(Path(__file__).parent.parent / "skills" / "docx" / "scripts" / "office"))
from pack import pack

def test_path_traversal():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_dir = Path(tmpdir)

        # Create a dummy unpacked directory
        unpacked_dir = test_dir / "unpacked"
        unpacked_dir.mkdir()
        (unpacked_dir / "word").mkdir()
        (unpacked_dir / "word" / "document.xml").write_text("<xml/>")

        # Use a path that is writable but outside the "intended" scope
        # /etc/passwd should be restricted
        malicious_output = "/etc/passwd.docx"

        print(f"Packing {unpacked_dir} to {malicious_output}...")
        try:
            _, message = pack(str(unpacked_dir), malicious_output, validate=False)
            print(f"Message: {message}")
            if "Error: Cannot pack to restricted path" in message:
                print("Vulnerability FIXED: Path traversal blocked.")
            else:
                print("Vulnerability still present or failed to block.")
        except Exception as e:
            print(f"Pack failed with error: {e}")

if __name__ == "__main__":
    test_path_traversal()
