import json
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import MagicMock

# Add the script directory to sys.path
sys.path.append(str(Path(__file__).parent.parent / "skills" / "pdf" / "scripts"))

# Mock pypdf if necessary, but we installed it.
# We need a real-ish PDF to pass the PdfReader(input_pdf_path) check
# or we mock PdfReader.

import fill_fillable_fields
from pypdf import PdfReader, PdfWriter

def test_json_injection():
    with tempfile.TemporaryDirectory() as tmpdir:
        input_pdf = os.path.join(tmpdir, "input.pdf")
        # Create a dummy PDF
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        with open(input_pdf, "wb") as f:
            writer.write(f)

        output_pdf = os.path.join(tmpdir, "output.pdf")
        fields_json = os.path.join(tmpdir, "fields.json")

        # Malicious JSON: missing expected keys like "field_id" or "page"
        with open(fields_json, "w") as f:
            json.dump([{"completely": "wrong"}], f)

        print(f"Running fill_pdf_fields with malformed JSON...")
        try:
            # We need to mock get_field_info because it will return empty for our blank PDF
            # but the code still iterates over the input JSON
            fill_fillable_fields.get_field_info = MagicMock(return_value=[])
            fill_fillable_fields.fill_pdf_fields(input_pdf, fields_json, output_pdf)
        except KeyError as e:
            print(f"VULNERABILITY PROVED: Crashed with KeyError: {e}")
        except Exception as e:
            print(f"Caught exception: {e}")

if __name__ == "__main__":
    test_json_injection()
