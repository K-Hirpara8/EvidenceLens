import pytest
from langchain_core.documents import Document
from evidencelens.chunking.chunker import chunk_documents

def test_chunk_documents():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    documents = [doc]
    chunks = chunk_documents(documents, 50, 20)

    assert len(chunks) > 1
    assert isinstance(chunks[0], Document)

def test_chunk_size():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    document = [doc]
    chunks = chunk_documents(document, 50, 20)

    for chunk in chunks:
        assert len(chunk.page_content) <= 50


def test_chunk_overlap():
    doc = Document("Pythonisaprogramminglanguageused")
    document = [doc]
    chunks = chunk_documents(document, 10, 3)

    assert chunks[0].page_content[-3:] == chunks[1].page_content[:3]


def test_metadata_preservation():
    doc = Document(
        page_content= "Python is a programming language used for software development and artificial intelligence.",
        metadata = {
            "filename": "sample.txt",
            "source": "data/raw/sample.txt"
        }
    )

    document = [doc]
    chunks = chunk_documents(document, 50, 20)

    for chunk in chunks:
        assert chunk.metadata["filename"] == "sample.txt"
        assert chunk.metadata["source"] == "data/raw/sample.txt"

def test_start_index():
    doc = Document("Pythonisaprogramminglanguageused")
    document = [doc]
    chunks = chunk_documents(document, 10, 3)

    assert chunks[0].metadata["start_index"] == 0
    assert chunks[1].metadata["start_index"] == 7
    assert chunks[2].metadata["start_index"] == 14
    assert chunks[3].metadata["start_index"] == 21


def test_empty_input():
    document = []
    chunks = chunk_documents(document, 50, 20)
    assert len(chunks) == 0

def test_invalid_chunk_size():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    documents = [doc]

    with pytest.raises(ValueError):
        chunk_documents(documents, 0, 0)

def test_invalid_chunk_size():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    documents = [doc]

    with pytest.raises(ValueError):
            chunk_documents(documents, -10, 0)

def test_negative_overlap():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    documents = [doc]

    with pytest.raises(ValueError):
        chunk_documents(documents, 50, -10)

def test_invalid_overlap_size():
    doc = Document("Python is a programming language used for software development and artificial intelligence.")
    documents = [doc]

    with pytest.raises(ValueError):
        chunk_documents(documents, 30, 40)

    with pytest.raises(ValueError):
        chunk_documents(documents, 30, 30)