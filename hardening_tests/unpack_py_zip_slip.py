import zipfile
import os
import shutil
from pathlib import Path
import sys

# Add the script directory to sys.path
sys.path.append(str(Path(__file__).parent.parent / "skills" / "docx" / "scripts" / "office"))
from unpack import unpack

def test_zip_slip():
    test_dir = Path("test_zip_slip").absolute()
    test_dir.mkdir(exist_ok=True)

    zip_path = test_dir / "evil.docx"
    output_dir = test_dir / "unpacked"

    # Create a malicious zip file using names that zipfile might NOT strip
    with zipfile.ZipFile(zip_path, 'w') as zf:
        # Some systems/versions might strip leading slashes or ..
        # But let's try to see what it does.
        zf.writestr('word/../../evil.txt', 'evil content')
        zf.writestr('word/document.xml', '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Hello</w:t></w:r></w:p></w:body></w:document>')

    print(f"Malicious zip created at {zip_path}")

    # Run unpack
    print(f"Unpacking {zip_path} to {output_dir}...")
    try:
        unpack(str(zip_path), str(output_dir))
    except Exception as e:
        print(f"Unpack failed with error: {e}")

    # Check if evil.txt was created outside output_dir
    # zipfile.extractall usually joins path. If it doesn't strip .., it goes up.
    evil_file = test_dir / "evil.txt"
    if evil_file.exists():
        print(f"VULNERABILITY PROVED: {evil_file} was created outside the output directory!")
    else:
        print("Files in unpacked:")
        for p in output_dir.rglob("*"):
            print(f"  {p.relative_to(output_dir)}")

if __name__ == "__main__":
    test_zip_slip()
    # Cleanup
    shutil.rmtree("test_zip_slip", ignore_errors=True)
