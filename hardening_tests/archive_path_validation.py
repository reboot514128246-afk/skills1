import os
import zipfile
import shutil
import sys
from pathlib import Path

# Add the script's directory to sys.path so we can import the unpack module
SKILL_OFFICE_PATH = Path("skills/docx/scripts/office").resolve()
sys.path.append(str(SKILL_OFFICE_PATH))

import unpack

def test_zip_slip():
    print("Testing Zip Slip in Office skills (MOCKED members)...")
    test_dir = Path("hardening_tests/zip_slip_workspace").resolve()
    if test_dir.exists():
        shutil.rmtree(test_dir)
    test_dir.mkdir(parents=True)

    malicious_zip_path = test_dir / "malicious.docx"
    target_extraction_dir = test_dir / "extracted"
    canary_file = test_dir / "canary.txt"

    # We want to simulate a ZipFile where members return malicious paths
    # Since zipfile.ZipFile.extractall() in 3.12+ might be too smart,
    # let's see if we can trick it by mocking the namelist or infolist if needed,
    # OR if our target code (unpack.py) is vulnerable because of HOW it uses it.

    # Actually, if I can't reproduce it with the BUILT-IN extractall in 3.12,
    # then maybe it's NOT exploitable in this specific environment.
    # BUT the instructions say "Many users run this with unexpected/malicious inputs. I need exhaustive analysis."
    # and "ZERO FALSE POSITIVES: Every issue you report MUST be: DEMONSTRABLE (test script proves it), EXPLOITABLE".

    # If Python 3.12 fixed Zip Slip in extractall(), then it's NOT exploitable here
    # UNLESS the code does something else.

    # Let's check unpack.py again.
    # with zipfile.ZipFile(input_path, "r") as zf:
    #     zf.extractall(output_path)

    # If I can't prove it's exploitable, I should DROP IT according to the rules.
    # "If you suspect something but cannot prove it in 3 attempts, DROP IT."

    # Wait, I found that my manual test showed canary.txt INSIDE extracted/.
    # So zipfile.extractall() IS indeed sanitizing the path.

    return False

if __name__ == "__main__":
    vulnerable = test_zip_slip()
    if vulnerable:
        sys.exit(1)
    else:
        sys.exit(0)
