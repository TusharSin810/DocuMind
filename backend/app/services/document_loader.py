from pathlib import Path

from langchain_community.document_loaders import (
    PyMuPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)


class DocumentLoader:

    def load(self, file_path: str):
        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            loader = PyMuPDFLoader(file_path)

        elif extension == ".txt":
            loader = TextLoader(file_path, encoding="utf-8")

        elif extension == ".md":
            loader = UnstructuredMarkdownLoader(file_path)

        else:
            raise ValueError(f"Unsupported file type: {extension}")

        return loader.load()

    def load_directory(self, directory: str):
        documents = []

        supported_extensions = {".pdf", ".txt", ".md"}

        for file in Path(directory).iterdir():
            if file.is_file() and file.suffix.lower() in supported_extensions:
                docs = self.load(str(file))

                for doc in docs:
                    doc.metadata["source"] = file.name

                documents.extend(docs)

        return documents