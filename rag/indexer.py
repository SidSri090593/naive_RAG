import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage, Settings
from llama_index.core.node_parser import SentenceSplitter
from config import CONFIG
from rag.llm import load_llm
from rag.embeddings import load_embeddings

def build_index(documents):
    """
        Build a vector store index from the given documents.
        Args:
            documents (list): A list of documents to be indexed.
        Returns:
            VectorStoreIndex: The built vector store index. 
    """

    storage_path = CONFIG['index']['storage_path']

    # Configure the Global llmaindex Settings
    Settings.llm = load_llm()
    Settings.embed_model = load_embeddings()
    Settings.node_parser = SentenceSplitter(
        chunk_size=CONFIG['embeddings']['chunk_size'],
        chunk_overlap=CONFIG['embeddings']['chunk_overlap']
    )

    #if index already exists, on disk then load it (Faster)
    if os.path.exists(storage_path) and os.listdir(storage_path):
        print("Loading index from disk...")
        storage_context = StorageContext.from_defaults(persist_dir=storage_path)
        index = load_index_from_storage(storage_context)
        print("Index loaded successfully!")
        return index
    
    #Otherwise, build the index from scratch (slower)
    print("Building index from scratch...")
    print(f"Number of documents to index: {len(documents)}")
    index = VectorStoreIndex.from_documents(
        documents,
        show_progress=True
    )
    # Persist the index to disk for future use
    index.storage_context.persist(persist_dir=storage_path)
    print(f"Index built and saved to disk {storage_path} successfully!")
    return index

# if __name__ == "__main__":
#     from rag.loader import load_documents
#     documents = load_documents()
#     index = build_index(documents)
#     print(f"Index ready with {len(index.docstore.docs)} chunks")