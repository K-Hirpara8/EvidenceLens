from pathlib import Path

def load_documents(path: Path) -> list[dict[str, str]]:

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exist {path}")

    if not path.is_dir():
        raise NotADirectoryError(f"Path is not directory. {path}")

    documents = []
    for file in sorted(path.glob("*.txt")):
        file_name = file.name
        content = file.read_text(encoding="utf-8")

        document = {
            "filename": file_name,
            "source": file.as_posix(),
            "content": content,
        }

        documents.append(document)

    return documents

if __name__ == "__main__":

    path = Path("data/raw")
    print("Path exist: ",path.exists())

    try:   
        load = load_documents(path)
        print(len(load))
    except FileNotFoundError as ex:
        print(ex)
    except NotADirectoryError as ex:
        print(ex)
        

