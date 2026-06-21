import pytest
import zipfile
import shutil
from pathlib import Path
from pack import pack
from unpack import unpack

def test_pack_unpack_cycle(tmp_path):
    # Create a dummy unpacked directory
    unpacked_dir = tmp_path / "unpacked"
    unpacked_dir.mkdir()
    (unpacked_dir / "word").mkdir()

    doc_xml = unpacked_dir / "word" / "document.xml"
    doc_xml.write_text("<w:document xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\"><w:body><w:p><w:r><w:t>Hello World</w:t></w:r></w:p></w:body></w:document>", encoding="utf-8")

    # Relationships file (required for some logic)
    (unpacked_dir / "word" / "_rels").mkdir()
    rels_file = unpacked_dir / "word" / "_rels" / "document.xml.rels"
    rels_file.write_text("<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?><Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\"></Relationships>", encoding="utf-8")

    # [Content_Types].xml
    ct_file = unpacked_dir / "[Content_Types].xml"
    ct_file.write_text("<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?><Types xmlns=\"http://schemas.openxmlformats.org/package/2006/content-types\"></Types>", encoding="utf-8")

    output_docx = tmp_path / "test.docx"

    # Test Pack (disable validation for simple dummy)
    _, msg = pack(str(unpacked_dir), str(output_docx), validate=False)
    assert "Successfully packed" in msg
    assert output_docx.exists()
    assert zipfile.is_zipfile(output_docx)

    # Test Unpack
    re_unpacked_dir = tmp_path / "re_unpacked"
    _, msg = unpack(str(output_docx), str(re_unpacked_dir), merge_runs=False, simplify_redlines=False)
    assert "Unpacked" in msg
    assert (re_unpacked_dir / "word" / "document.xml").exists()

    # Check if content survived (pretty printing might change whitespace but the tag should be there)
    content = (re_unpacked_dir / "word" / "document.xml").read_text()
    assert "Hello World" in content

def test_unpack_invalid_file(tmp_path):
    invalid_file = tmp_path / "not_a_zip.docx"
    invalid_file.write_text("not a zip content")
    _, msg = unpack(str(invalid_file), str(tmp_path / "out"))
    assert "Error" in msg

def test_pack_non_directory(tmp_path):
    _, msg = pack(str(tmp_path / "missing"), str(tmp_path / "out.docx"))
    assert "Error" in msg
