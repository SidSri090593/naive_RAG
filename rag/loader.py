from llama_index.core import SimpleDirectoryReader
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import CONFIG

def load_documents():
    """
    Load documents from the specified folder in the configuration.

    Returns:
        list: A list of loaded documents.
    """
    folder = CONFIG["paper"]["folder"]
    documents = SimpleDirectoryReader(
        input_dir=folder,
        required_exts=[".pdf"],
        recursive=False
    ).load_data()
    print(f"Loaded {len(documents)} pages from {_count_unique_files(documents)} PDFs")
    return documents

def _count_unique_files(documents):
    """
    Count the number of unique files in the loaded documents.

    Args:
        documents (list): A list of loaded documents.

    Returns:
        int: The number of unique files in the loaded documents.
    """
    files = set()
    for doc in documents:
        file_name = doc.metadata.get("file_name", "unknown")
        files.add(file_name)
    return len(files)


# Testing Purpose Function 
# if __name__ == "__main__":
#     docs = load_documents()
#     print(docs[0].metadata)
#     print(len(docs))