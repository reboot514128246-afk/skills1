import sys
import os
from pathlib import Path
from unittest.mock import MagicMock, patch

# Target the pdf skill
PDF_SCRIPT_PATH = Path("skills/pdf/scripts").resolve()
sys.path.append(str(PDF_SCRIPT_PATH))

import convert_pdf_to_images

def test_resource_exhaustion():
    print("Testing resource exhaustion in convert_pdf_to_images.py (MOCKED)...")

    test_dir = Path("hardening_tests/pdf_exhaustion_workspace").resolve()
    if test_dir.exists():
        import shutil
        shutil.rmtree(test_dir)
    test_dir.mkdir(parents=True)

    large_pdf_path = test_dir / "large.pdf"
    large_pdf_path.write_text("dummy")

    output_dir = test_dir / "output"
    output_dir.mkdir()

    # Mock pdf2image.convert_from_path to return based on last_page
    def side_effect(pdf_path, dpi=200, last_page=None, **kwargs):
        count = last_page if last_page else 100
        mock_images = []
        for _ in range(count):
            img = MagicMock()
            img.size = (100, 100)
            mock_images.append(img)
        return mock_images

    with patch("convert_pdf_to_images.convert_from_path", side_effect=side_effect) as mock_convert:
        print(f"Converting {large_pdf_path} to images...")
        convert_pdf_to_images.convert(str(large_pdf_path), str(output_dir))

        # Check if last_page was passed correctly
        args, kwargs = mock_convert.call_args
        actual_last_page = kwargs.get('last_page')
        print(f"convert_from_path called with last_page={actual_last_page}")

        if actual_last_page is None or actual_last_page > 50:
            print("VULNERABILITY CONFIRMED: No limit or too high limit on number of pages processed!")
            return True
        else:
            print(f"Resource limit enforced: {actual_last_page}")
            return False

if __name__ == "__main__":
    vulnerable = test_resource_exhaustion()
    if vulnerable:
        sys.exit(1)
    else:
        sys.exit(0)
