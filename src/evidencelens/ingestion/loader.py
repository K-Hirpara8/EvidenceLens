from pathlib import Path
from langchain_core.documents import Document

def load_documents(path: Path) -> list[Document]:

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exist {path}")

    if not path.is_dir():
        raise NotADirectoryError(f"Path is not directory. {path}")

    loaded_documents = []
    for file in sorted(path.glob("*.txt")):
        content = file.read_text(encoding="utf-8")

        document = Document(
            page_content = content,
            metadata = {
                "filename": file.name,
                "source": file.as_posix()
            }
        )

        loaded_documents.append(document)

    return loaded_documents

if __name__ == "__main__":

    path = Path("data/raw")
    print("Path exist: ",path.exists())

    try:   
        load = load_documents(path)

        for doc in load:
            print("Filename: ", doc.metadata["filename"])
            print("Source: ", doc.metadata["source"])
            print("Content: ")
            print(doc.page_content)
            print("-" * 60)

    except FileNotFoundError as ex:
        print(ex)
    except NotADirectoryError as ex:
        print(ex)
        

