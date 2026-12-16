from evidencelens.ingestion.loader import load_documents
from langchain_core.documents import Document
import pytest

def test_load(tmp_path):
    file_path = tmp_path/"sample.txt"
    file_path.write_text("This is test file for loader function.", encoding="utf-8")

    documents = load_documents(tmp_path)
    assert len(documents) == 1
    assert documents[0].metadata["filename"] == "sample.txt"
    assert documents[0].metadata["source"] == file_path.as_posix()
    assert documents[0].page_content == "This is test file for loader function."
    assert isinstance(documents[0], Document)


def test_empty_directory(tmp_path):
    documents = load_documents(tmp_path)
    assert len(documents) == 0

def test_missing_directory(tmp_path):
    missing_path = tmp_path/"missing"
    with pytest.raises(FileNotFoundError):
        load_documents(missing_path)

def test_invalid_directory(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("This is test file to test invalid directory.", encoding="utf-8")

    with pytest.raises(NotADirectoryError):
        load_documents(file_path)

def test_unsupported_files(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("This is sample.txt file.", encoding="utf-8")

    file_path = tmp_path / "sample.json"
    file_path.write_text("This is sample.json file.", encoding="utf-8")

    file_path = tmp_path / "sample.csv"
    file_path.write_text("This is sample.csv file.", encoding="utf-8")

    documents = load_documents(tmp_path)
    assert len(documents) == 1
    assert documents[0].metadata["filename"] == "sample.txt"

def test_documents_sorting(tmp_path):
    file_path = tmp_path / "c.txt"
    file_path.write_text("This is sample.txt file.", encoding="utf-8")
    
    file_path = tmp_path / "a.txt"
    file_path.write_text("This is sample.txt file.", encoding="utf-8")

    file_path = tmp_path / "b.txt"
    file_path.write_text("This is sample.txt file.", encoding="utf-8")

    documents = load_documents(tmp_path)
    assert len(documents) == 3
    assert documents[0].metadata["filename"] == "a.txt"
    assert documents[1].metadata["filename"] == "b.txt"
    assert documents[2].metadata["filename"] == "c.txt"

