import pytest
import os
from pathlib import Path
from merge_runs import merge_runs

def test_merge_runs_basic(tmp_path):
    unpacked_dir = tmp_path / "unpacked"
    unpacked_dir.mkdir()
    (unpacked_dir / "word").mkdir()

    doc_xml = unpacked_dir / "word" / "document.xml"
    # Create XML with adjacent runs that can be merged
    content = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p>
      <w:r>
        <w:rPr><w:b/></w:rPr>
        <w:t>Hello </w:t>
      </w:r>
      <w:r>
        <w:rPr><w:b/></w:rPr>
        <w:t>World</w:t>
      </w:r>
    </w:p>
  </w:body>
</w:document>"""
    doc_xml.write_text(content, encoding="utf-8")

    count, msg = merge_runs(str(unpacked_dir))
    assert count > 0

    # Verify they are merged in the file
    merged_content = doc_xml.read_text()
    assert "Hello World" in merged_content
    # There should only be one <w:r> now in that paragraph
    assert merged_content.count("<w:r>") == 1

def test_merge_runs_different_formatting(tmp_path):
    unpacked_dir = tmp_path / "unpacked"
    unpacked_dir.mkdir()
    (unpacked_dir / "word").mkdir()

    doc_xml = unpacked_dir / "word" / "document.xml"
    content = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p>
      <w:r>
        <w:rPr><w:b/></w:rPr>
        <w:t>Bold</w:t>
      </w:r>
      <w:r>
        <w:t> Not Bold</w:t>
      </w:r>
    </w:p>
  </w:body>
</w:document>"""
    doc_xml.write_text(content, encoding="utf-8")

    count, msg = merge_runs(str(unpacked_dir))
    assert count == 0
    assert "Bold" in doc_xml.read_text()
    assert " Not Bold" in doc_xml.read_text()
