from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
from evidencelens.ingestion.loader import load_documents

def chunk_documents(
        documents: list[Document],
        chunk_size: int, 
        chunk_overlap: int
) -> list[Document]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")
    if chunk_overlap < 0:
            raise ValueError("Chunk overlap cannot be negative.")
    if chunk_overlap >= chunk_size:
            raise ValueError("Chunk overlap must be smaller than chunk size.")

    splitter = RecursiveCharacterTextSplitter(
          chunk_size = chunk_size,
          chunk_overlap = chunk_overlap,
          length_function = len,
          add_start_index = True
    )

    chunks = splitter.split_documents(documents)

    return chunks   


if __name__ == "__main__":
      path = Path("data/raw")
      loaded_documents = load_documents(path)
      chunks = chunk_documents(loaded_documents, 50, 20)
      print("Loaded documents : ", len(loaded_documents))
      print("Chunks : ", len(chunks))

      for index, data in enumerate(chunks, start = 1):
            print(f"\nChunks: {index}")
            print(f"File name: {data.metadata['filename']}")
            print(f"Start index: {data.metadata['start_index']}")
            print(f"Page content: {data.page_content}")
            print(f"Length of page content: {len(data.page_content)}")
            print("-" * 60)
           
